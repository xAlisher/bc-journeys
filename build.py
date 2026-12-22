#!/usr/bin/env python3
"""Render journeys.yaml into the classic list pages (classic/index.html + one page per journey).

    python3 build.py              # render with cached issue states (issues.json)
    python3 build.py --refresh    # also refresh issue/PR states via `gh` first
    python3 build.py --state PATH # add RECHECK flags from a watcher's state.json

The site's front page is the whiteboard, built by board.py after this; the classic pages stay for
anyone who prefers a list, linked from the board's Views panel. Every step has a stable link,
<journey>.html#<step-id>: board.py makes those pages send the browser to the step on the board.

A step can differ per operating system: its optional `os:` map (linux, macos, windows) holds
per-OS checks, notes, evidence, asks, reasons, checked and version, each falling back to the step's
own field when absent. A journey with such steps is rolled up per OS and gets an OS switcher.

`checked_on:` (a journey, or a step overriding it) names the systems a step's own checks were run on;
on the other desktop systems the step is Not checked unless it has its own os block. `apps:` (a
journey) names the catalog apps it needs; where platforms.json says one has no build or misses
modules, the journey is Not available on that system ("na"), not Blocked. history.json keeps one
record per step (per OS only for steps with os blocks): the runs that happened, nothing synthesized.

Every friction or block check is explained by an ask mapped to it (`checks: [...]` on the ask), a
`reasons:` sentence for it, or both. --status lists those with neither; the build warns about them.
"""
import re
import html
import json
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
CLASSIC = HERE / "classic"  # the list pages; evidence/, platforms.html and the board are one level up
CHECKS = ["findable", "installs", "works", "understandable", "documented", "leads-on"]
RANK = {"red": 0, "yellow": 1, "partial": 2, "unknown": 3, "green": 4, "na": 5}  # na: no build there, not a failure
LABEL = {"red": "Blocked", "yellow": "Friction", "partial": "Partly checked",
         "unknown": "Not checked", "green": "Works", "na": "Not available"}
CHECK_HELP = {
    "findable": "A new user reaches it from a fresh Basecamp, without pasting a URL",
    "installs": "Installs from the default catalog, dependencies resolve, in reasonable time",
    "works": "The outcome actually happens",
    "understandable": "States and errors say what happened and what to do, in user terms",
    "documented": "The docs match what shipped",
    "leads-on": "The next step of the journey is reachable from here",
}
JOURNEYS_SITE = "https://github.com/logos-co/journeys.logos.co/issues/"
OSES = {"linux": "Linux", "macos": "macOS", "windows": "Windows"}
OS_FIELDS = {"checks", "notes", "evidence", "asks", "reasons", "checked", "version"}
REASON_MAX = 140  # characters in one reason: a short plain sentence
# Platforms on the board's platform switcher: the three desktop systems a step can be checked on (OSES),
# plus systems with no Basecamp build yet, from `platforms:` in journeys.yaml (basecamp: false).
PLATFORM_DEFAULT = [{"id": o, "name": n, "basecamp": True} for o, n in OSES.items()]
# Journeys come in two groups. `group: today` (the default) is checked step by step. `group: future` is
# a card below the line on the board: not built yet, with a stage instead of a status.
GROUPS = ("today", "future", "retired")
FUTURE_STAGES = {"idea": "Idea", "prototype": "Prototype", "proposed": "Proposed upstream", "shipped": "Shipped"}
LINK_KINDS = {"prototype": "Prototype", "film": "Film", "issue": "Issue", "pr": "PR", "decision": "Decision"}
# Today journeys sit on a track, each hanging off its root journey (`tracks:` in journeys.yaml).
TRACKS = ("user", "builder")
DOCS = "https://docs.logos.co/"
DOCS_INDEX = DOCS + "llms.txt"  # every page's title; docs.logos.co answers 200 even for pages that don't exist


def docs_of(s):
    """A step's docs pages: `docs:` is one URL or a list of them."""
    d = s.get("docs")
    return [d] if isinstance(d, str) else list(d or [])


def doc_key(url):
    """A docs URL without its #anchor: the key its title is cached under (issues.json)."""
    return url.split("#")[0].rstrip("/")


def refresh_docs(cfg, cache):
    """Titles of the docs pages steps link to, from the docs index. A page missing from it is reported by the lint."""
    try:
        out = subprocess.run(["curl", "-fsS", "--max-time", "30", "-A", "bc-journeys", DOCS_INDEX],
                             capture_output=True, text=True, check=True).stdout
    except Exception as ex:
        print("docs index fetch failed:", ex, file=sys.stderr)
        return cache
    titles = {doc_key(u[:-3] if u.endswith(".md") else u): t
              for t, u in re.findall(r"\[([^\]]+)\]\((https://docs\.logos\.co/[^)\s]+)\)", out)}
    for k in [k for k, v in cache.items() if isinstance(v, dict) and v.get("kind") == "docs"]:
        del cache[k]  # only pages a step still links to
    for j in today(cfg):
        for s in j["steps"]:
            for u in docs_of(s):
                k = doc_key(u)
                cache[k] = {"kind": "docs", "title": titles.get(k), "listed": k in titles}
    return cache


def today(cfg):
    """The journeys checked today (group: today, the default)."""
    return [j for j in cfg["journeys"] if j.get("group", "today") == "today"]


def future(cfg):
    """The cards below the line: not built yet (group: future)."""
    return [j for j in cfg["journeys"] if j.get("group") == "future"]


def retired(cfg):
    """Journeys taken off the board (group: retired): the path no longer exists to check.
    Their records stay; they count nowhere."""
    return [j for j in cfg["journeys"] if j.get("group") == "retired"]


def retired_note(j):
    """One line: since when, why, and the links behind it."""
    r = j.get("retired") or {}
    links = ", ".join(f'<a href="{e(x["url"])}">{e(x.get("label") or short(x["url"]))}</a>' for x in r.get("links") or [])
    return (f'<b>Retired {e(r.get("date", ""))}.</b> {e(r.get("reason", ""))}'
            + (f" ({links})" if links else ""))


def platforms(cfg):
    """Every platform on the switcher, desktop systems first: [{id, name, basecamp, note}]."""
    extra = [p for p in cfg.get("platforms") or [] if p.get("id") not in OSES]
    return PLATFORM_DEFAULT + extra


# ---- platforms: where a step's checks were run, and where a journey's apps exist -------------------
# platforms.json (platforms.py, from the official catalog) says per app and system: yes, none (no build)
# or needs (its package has a build, a module it depends on doesn't). A desktop system maps to the
# catalog platform its checks run on.
PKG_PLATFORM = {"linux": "linux-amd64", "macos": "darwin-arm64", "windows": "windows-x86_64"}
_PF = HERE / "platforms.json"
PACKAGES = {p["name"]: p for p in (json.loads(_PF.read_text()).get("packages") or [])} if _PF.exists() else {}
NOT_RUN = {"checks": {c: "unchecked" for c in CHECKS}, "checked": None, "version": None, "evidence": [],
           "asks": [], "reasons": {}}  # a step as seen where nobody ran its checks


def checked_on(j, s):
    """The systems a step's own checks were run on: its `checked_on`, else its journey's, else all three."""
    on = s.get("checked_on") or j.get("checked_on") or list(OSES)
    return [o for o in OSES if o in on]


def os_named(j):
    """The OSes a journey's steps have their own os blocks for. history.json keys carry the OS only for these."""
    named = {o for s in j["steps"] for o in (s.get("os") or {})}
    return [o for o in OSES if o in named]


def unavailable(j, o):
    """The journey's apps that can't be installed on o: [{app, name, status: none|needs, missing}]."""
    out = []
    for a in j.get("apps") or []:
        p = PACKAGES.get(a) or {}
        c = (p.get("platforms") or {}).get(PKG_PLATFORM.get(o, ""))
        if c and c.get("status") != "yes":
            out.append({"app": a, "name": p.get("display") or a, "status": c["status"], "missing": c.get("missing") or []})
    return out


def na_note(j, o):
    """Not available on Windows: Chat needs modules that have no Windows build there: delivery_module, ..."""
    parts = []
    for x in unavailable(j, o):
        if x["status"] == "needs":
            parts.append(f"{x['name']} ({x['app']}) has a {OSES[o]} build, but these modules it needs don't: "
                         + ", ".join(x["missing"]))
        else:
            parts.append(f"{x['name']} ({x['app']}) has no {OSES[o]} build")
    return f"Not available on {OSES[o]}: " + "; ".join(parts) + ". From the official catalog (Apps by system)." if parts else ""


def journey_oses(j):
    """The desktop systems a journey is shown per: all three when a step has its own os block, a step's checks
    were run on only some systems, or an app has no build on one. Empty when one record stands for all three."""
    if os_named(j) or any(len(checked_on(j, s)) < len(OSES) for s in j["steps"]) or any(unavailable(j, o) for o in OSES):
        return list(OSES)
    return []


def on_os(s, o, j=None):
    """The step as seen on one OS: the OS's own fields, falling back to the step's own. Given its journey,
    also Not available where an app has no build (na) and Not checked where its checks weren't run."""
    if not o: return s
    v = {k: x for k, x in s.items() if k != "os"}
    blk = (s.get("os") or {}).get(o)
    if j is not None:
        if unavailable(j, o):
            return dict(v, **NOT_RUN, notes=na_note(j, o), na=unavailable(j, o))
        if blk is None and o not in checked_on(j, s):
            ran = ", ".join(OSES[x] for x in checked_on(j, s))
            return dict(v, **NOT_RUN, not_run=True,
                        notes=f"Not checked on {OSES[o]} yet. This step's checks were run on {ran}.")
    v.update(blk or {})
    return v


def views(j):
    """(os, step, step-as-seen-on-that-os, history key) for every step on every system the journey is shown
    per (os is None for a journey that doesn't vary). Includes Not checked and Not available views: use
    records() for the runs themselves."""
    named = os_named(j)
    for o in journey_oses(j) or [None]:
        for s in j["steps"]:
            yield o, s, on_os(s, o, j), f'{j["id"]}/{s["id"]}' + (f"/{o}" if o in named else "")


def records(j):
    """(os, step, its record, history key): the check runs that happened, one per step, or one per OS for a
    step's journey with os blocks. history.json, the lint and the log read these."""
    named = os_named(j)
    for o in named or [None]:
        for s in j["steps"]:
            if o and o not in (s.get("os") or {}) and o not in checked_on(j, s):
                continue  # this step has no result of its own for o
            yield o, s, on_os(s, o), f'{j["id"]}/{s["id"]}' + (f"/{o}" if o else "")
    if named:  # a step's own checks, run on systems it names explicitly that have no os blocks, keep the plain key
        for s in j["steps"]:
            if (s.get("checked_on") or j.get("checked_on")) and any(x not in named for x in checked_on(j, s)) \
                    and any(v != "unchecked" for v in (s.get("checks") or {}).values()):
                yield None, s, s, f'{j["id"]}/{s["id"]}'


def view_status(v):
    """A step's status as seen on one system: na where its journey's app isn't available, else from its checks."""
    return "na" if v.get("na") else step_status(v["checks"])


def step_status(checks):
    vals = [checks.get(c, "unchecked") for c in CHECKS]
    if "block" in vals: return "red"
    if "friction" in vals: return "yellow"
    if all(v == "pass" for v in vals): return "green"
    if "pass" in vals: return "partial"
    return "unknown"


# ---- release candidates: the RC view (index.html?v=<version>, coverage.html?v=<version>) ----------------
# A release-candidate pass writes run records runs/<date>/rc-<journey>-<os>.yaml whose build.basecamp.version
# is the candidate (0.4.2-rc.2). They never change journeys.yaml: the RC view lays them over the released
# grades, step by step and system by system. A step is graded on the candidate only by its explicit
# `rc_checks:` (the six checks, as in journeys.yaml); its words (result_rc<n>, actual, note) are shown, never read
# for a grade (rc_read):
#   status: not_run    -> not run; its note says why (held-out modules, no hardware, out of scope)
#   rc_checks: {...}   -> graded on the candidate
#   neither            -> ran, no grade recorded: the record's words, the released colour
# A graded step is marked regressed when any check is worse than on the release, fixed when its status is
# better and no check is worse (rc_mark).
RC_GLOB = "runs/*/rc-*.yaml"
RC_ORDER = {"red": 0, "yellow": 1, "partial": 2, "green": 3}  # the step grades a fixed mark compares
CHECK_ORDER = {"block": 0, "friction": 1, "pass": 2}           # unchecked compares with nothing


def rc_label(v):
    """0.4.2-rc.2 -> rc.2, apps-0.4.2 -> app RCs: the short name in the summary line and the version switch."""
    if v.startswith("apps-"):
        return "app RCs"
    return v.split("-", 1)[1] if "-" in v else v


RC_OTHER = ("round", "cand", "k", "st", "checks", "result", "note", "record")  # a cell's other rounds, newest first


def rc_round(path, rec):
    """(run date, round on that date, candidate): a record's place among the candidate rounds. Rounds on one day
    are told apart by the file's suffix after the system (rc-j4-mine-bridge-linux-b.yaml is round 2), so the
    newest round wins by date and round, never by filename sort."""
    day = Path(path).parent.name
    tail = Path(path).stem.split(f'-{rec["environment"]["os"]}', 1)[-1].lstrip("-")
    n = 1 + (ord(tail[0]) - ord("a") if len(tail) == 1 and tail.isalpha() else 0)
    cand = (rec.get("build") or {}).get("candidate")
    if isinstance(cand, dict):
        cand = ", ".join(f"{k} {str(x).split()[0].rstrip(',')}" for k, x in cand.items() if k != "catalog")
    return day, n, str(cand or "")


def rc_records():
    """{view key: [(path, record)]}: the release-candidate run records, oldest round first. A Basecamp candidate
    (build.basecamp.version 0.4.2-rc.2) is keyed by its version; app and module candidates tried on a Basecamp
    build (build.candidate) by apps-<that Basecamp version>, one view over all their rounds."""
    out = []
    for p in sorted(HERE.glob(RC_GLOB)):
        r = yaml.safe_load(p.read_text()) or {}
        v = str(((r.get("build") or {}).get("basecamp") or {}).get("version") or "")
        if v and r.get("journey") and (r.get("environment") or {}).get("os") in OSES:
            rel = p.relative_to(HERE).as_posix()
            key = f"apps-{v}" if isinstance((r.get("build") or {}).get("candidate"), dict) else v
            out.append((rc_round(rel, r)[:2], key, rel, r))
    res = {}
    for _, key, rel, r in sorted(out, key=lambda x: (x[0], x[2])):
        res.setdefault(key, []).append((rel, r))
    return res


def _field(st, prefix):
    """The step's result_rc<n> text, whatever the candidate's number."""
    for k, x in st.items():
        if k.startswith(prefix) and isinstance(x, str):
            return x.strip()
    return ""


def rc_read(st):
    """One run-record step: (kind, checks or None). kind: ran | ungraded | not_run."""
    if str(st.get("status") or "") == "not_run":
        return "not_run", None
    rc = st.get("rc_checks")
    if isinstance(rc, dict):
        return "ran", {c: str(rc.get(c, "unchecked")) for c in CHECKS}
    return "ungraded", None


def rc_mark(rel_checks, rel, checks):
    """down: a check is worse than on the release; up: the status is better and no check is worse."""
    worse = any(CHECK_ORDER.get(checks[c], 9) < CHECK_ORDER.get(rel_checks.get(c), -1) for c in CHECKS)
    if worse:
        return "down"
    a, b = RC_ORDER.get(rel), RC_ORDER.get(step_status(checks))
    return "up" if a is not None and b is not None and b > a else None


def rc_views(cfg):
    """Per release candidate: every recorded step on every system, read by rc_read, with the released grade
    beside it, the journeys' RC status per system, and the summary line's counts (per step x system)."""
    released = str(cfg.get("target") or "")
    out = []
    for v, recs in sorted(rc_records().items()):
        jm = {j["id"]: j for j in today(cfg)}
        cells, files, rounds = {}, {}, {}
        for path, rec in recs:
            j, o = jm.get(rec["journey"]), rec["environment"]["os"]
            if not j:
                continue
            day, rn, cand = rc_round(path, rec)
            rlabel = f"{day} round {rn}" if v.startswith("apps-") else ""   # a Basecamp candidate is named by its version
            if rlabel:
                rd = rounds.setdefault(rlabel, {"round": rlabel, "date": day, "n": rn, "cands": [], "records": []})
                rd["records"].append(path)
                if cand and cand not in rd["cands"]:
                    rd["cands"].append(cand)
            else:
                cand = ""
            for sid, st in (rec.get("steps") or {}).items():
                s = next((x for x in j["steps"] if x["id"] == sid), None)
                if s is None or not isinstance(st, dict):
                    continue  # notes on something that isn't one of the journey's steps
                rv = on_os(s, o, j) if journey_oses(j) else s
                rel = view_status(rv)
                kind, checks = rc_read(st)
                c = {"k": kind, "rel": rel, "result": _field(st, "result_"), "note": str(st.get("note") or ""),
                     "actual": str(st.get("actual") or ""), "checked": str(st.get("checked") or ""),
                     "evidence": st.get("evidence") or [], "record": path, "round": rlabel, "cand": cand}
                if kind == "ran":
                    c["checks"], c["st"] = checks, step_status(checks)
                    m = rc_mark(rv.get("checks") or {}, rel, checks)
                    if m:
                        c["mark"] = m
                key = f'{j["id"]}/{sid}/{o}'
                prev = cells.get(key)  # records come oldest round first
                if prev and (c["k"] != "not_run" or prev["k"] == "not_run"):
                    # the newer round takes the cell; the one it replaces joins the other rounds
                    c["others"] = [{x: prev.get(x) for x in RC_OTHER}] + prev.get("others", [])
                    cells[key] = c
                elif prev:
                    # a newer round that didn't run the step doesn't hide an older round that did
                    prev["others"] = [{x: c.get(x) for x in RC_OTHER}] + prev.get("others", [])
                else:
                    cells[key] = c
                files[f'{j["id"]}/{o}'] = path
        n = {"fixed": 0, "regressed": 0, "not_run": 0, "same": 0, "ungraded": 0, "steps": 0}
        jst, jran = {}, {}
        for j in today(cfg):
            for o in OSES:
                worst_ = None
                for s in j["steps"]:
                    rv = on_os(s, o, j) if journey_oses(j) else s
                    c = cells.get(f'{j["id"]}/{s["id"]}/{o}')
                    st = c["st"] if c and c["k"] == "ran" else view_status(rv)
                    if not s.get("branch") and (worst_ is None or RANK[st] < RANK[worst_]):
                        worst_ = st
                    if st == "na" and not c:
                        continue  # no build there, and nothing ran: not a step the candidate could miss
                    n["steps"] += 1
                    if not c or c["k"] == "not_run":
                        n["not_run"] += 1
                    elif c["k"] == "ungraded":
                        n["ungraded"] += 1
                    elif c.get("mark") == "up":
                        n["fixed"] += 1
                    elif c.get("mark") == "down":
                        n["regressed"] += 1
                    else:
                        n["same"] += 1
                    if c and c["k"] == "ran":
                        jran.setdefault(j["id"], [])
                        if o not in jran[j["id"]]:
                            jran[j["id"]].append(o)
                jst.setdefault(j["id"], {})[o] = worst_ or "unknown"
        out.append({"v": v, "label": rc_label(v), "released": released, "cells": cells, "records": files,
                    "jstatus": jst, "jran": jran, "count": n,
                    "rounds": sorted(rounds.values(), key=lambda r: (r["date"], r["n"]), reverse=True)})
    return out


def load_history():
    f = HERE / "history.json"
    return json.loads(f.read_text()) if f.exists() else {}


def update_history(cfg, hist, day):
    """Appends a dated entry whenever a step's status differs from its last recorded one.
    The date is the step's own check date when it has one, so the record says when it was
    observed, not when the page was rebuilt."""
    changed = False
    for j in today(cfg):  # future cards have no status, so no history
        for _, _, s, key in records(j):
            st = step_status(s["checks"])
            rows = hist.setdefault(key, [])
            if not rows or rows[-1]["status"] != st:
                rows.append({"date": str(s.get("checked") or day)[:10], "status": st,
                             "version": s.get("version") or ""})
                changed = True
    return changed


def since(hist, key):
    rows = hist.get(key) or []
    return rows[-1]["date"] if rows else ""


def e(s): return html.escape(str(s if s is not None else ""))


# ---- issue / PR states (cached so a build works offline) -------------------------------------

def issue_key(url):
    p = url.replace("https://github.com/", "").split("/")
    return f"{p[0]}/{p[1]}#{p[3]}" if len(p) >= 4 and p[2] in ("issues", "pull") else None


def decision_urls():
    """Every link in decisions.yaml (log.py turns them into posts)."""
    f = HERE / "decisions.yaml"
    entries = (yaml.safe_load(f.read_text()) or []) if f.exists() else []
    return {l["url"].split("#")[0] for d in entries for l in d.get("links") or []}


def refresh_states(cfg, cache):
    urls = set()
    for j in today(cfg):
        for n in j.get("upstream", []):
            urls.add(f"{JOURNEYS_SITE}{n}")
        for s in j["steps"]:  # the step's own asks and each system's, Not checked panes included
            for v in [s, *(s.get("os") or {}).values()]:
                urls.update(a["url"] for a in (v or {}).get("asks") or [])
    for j in future(cfg):  # a future card's issue and PR links show their state too
        urls.update(x["url"] for x in (j.get("links") or []) + (j.get("help") or []))
    urls.update(c["url"] for c in cfg.get("crosscutting", []))
    linked = {issue_key(u) for u in urls | decision_urls()}
    for k in [k for k, v in cache.items() if isinstance(v, dict) and v.get("kind") in ("issue", "pr") and k not in linked]:
        del cache[k]  # only what a step, card or decision still links to, so no stale title lingers
    for url in sorted(urls):
        k = issue_key(url)
        if not k: continue
        repo, num = k.split("#")
        kind = "pr" if "/pull/" in url else "issue"
        try:
            out = subprocess.run(["gh", kind, "view", num, "--repo", repo, "--json", "state,title,labels"],
                                 capture_output=True, text=True, timeout=30, check=True).stdout
            d = json.loads(out)
            cache[k] = {"state": d["state"].lower(), "title": d["title"], "kind": kind,
                        "labels": [l["name"] for l in d.get("labels", [])]}
        except Exception as ex:  # keep the last known state
            print("state fetch failed:", k, ex, file=sys.stderr)
    return cache


def state_chip(url, cache):
    k = issue_key(url)
    st = (cache.get(k) or {}).get("state")
    if not st: return ""
    cls = {"open": "s-open", "closed": "s-closed", "merged": "s-merged"}.get(st, "")
    return f'<span class="st {cls}">{e(st)}</span>'


def short(url):
    k = issue_key(url)
    if not k and "://" not in url and url.endswith(".html"):
        return url[:-5]  # another journey on this site
    return k if k else url.replace("https://", "")


# ---- recheck flags from a watcher state.json (optional) --------------------------------------

def recheck(step, cfg, wstate):
    if not wstate: return []
    since = str(step.get("checked") or "")[:10]
    hits = []
    for cid in step["components"]:
        comp = cfg["components"][cid]
        for pkg in comp.get("catalog", []):
            c = wstate.get("catalog", {}).get(pkg)
            if c and c.get("at") and since and c["at"][:10] > since:
                hits.append(f"{pkg} {c['version']}")
        for repo in comp.get("repos", []):
            r = (wstate.get("repos", {}).get(repo) or {}).get("release")
            if r and r.get("at") and since and r["at"][:10] > since:
                hits.append(f"{repo.split('/')[1]} {r['tag']}")
    return hits


# ---- rendering --------------------------------------------------------------------------------

CSS = """
:root{--bg:#f7f7f5;--card:#fff;--fg:#1d1d1b;--muted:#6b6b66;--line:#e3e2dd;--accent:#e8622c;
--red:#c93b31;--red-bg:#fbe9e7;--yel:#a86b00;--yel-bg:#fdf3dc;--grn:#2c7a3f;--grn-bg:#e5f3e8;
--gry:#77756f;--gry-bg:#eeede9}
ul.notes{margin:4px 0 10px;padding-left:20px}ul.notes li{margin:4px 0;line-height:1.45}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#141413;--card:#1e1e1c;--fg:#ecebe6;
--muted:#9c9a93;--line:#33322f;--accent:#f08050;--red:#f2867c;--red-bg:#3a1f1c;--yel:#f0c060;--yel-bg:#352c16;
--grn:#7fcf92;--grn-bg:#1b3222;--gry:#a9a79f;--gry-bg:#2a2a27}}
:root[data-theme="dark"]{--bg:#141413;--card:#1e1e1c;--fg:#ecebe6;--muted:#9c9a93;--line:#33322f;--accent:#f08050;
--red:#f2867c;--red-bg:#3a1f1c;--yel:#f0c060;--yel-bg:#352c16;--grn:#7fcf92;--grn-bg:#1b3222;--gry:#a9a79f;--gry-bg:#2a2a27}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:980px;margin:0 auto;padding:24px 16px 64px}
a{color:var(--accent)} h1{font-size:28px;margin:8px 0 4px} h2{font-size:20px;margin:32px 0 10px}
h3{font-size:17px;margin:0}
.muted{color:var(--muted)} .small{font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin:12px 0}
.chip{display:inline-block;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:600;white-space:nowrap}
.red{background:var(--red-bg);color:var(--red)} .yellow{background:var(--yel-bg);color:var(--yel)}
.green{background:var(--grn-bg);color:var(--grn)} .unknown{background:var(--gry-bg);color:var(--gry)}
.partial{background:transparent;color:var(--grn);box-shadow:inset 0 0 0 1.5px var(--grn)}
.na{background:repeating-linear-gradient(135deg,var(--gry-bg) 0 6px,transparent 6px 12px);color:var(--gry);box-shadow:inset 0 0 0 1px var(--line)}
.strip{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.branch{margin:-4px 0 10px 18px;padding-left:10px;border-left:2px solid var(--line)}
.branch .strip{margin:6px 0}
.branch-tag{font-size:13px;font-weight:700;color:var(--muted);margin-right:6px}
.branch-h{margin:28px 0 4px;padding-top:10px;border-top:1px solid var(--line)}
.flow{display:flex;flex-direction:column;align-items:stretch;margin:16px 0 8px;max-width:760px}
.flow .node{display:block;text-decoration:none;font-size:14px;font-weight:600;border-radius:10px;padding:10px 12px;line-height:1.3}
.flow .node small{display:block;font-weight:500;font-size:12px;opacity:.85;margin-top:2px}
.flow .arrow{align-self:center;color:var(--muted);font-size:14px;line-height:1;padding:3px 0}
.flow .fork{display:flex;flex-direction:column;align-items:stretch}
.flow .diamond{align-self:center;width:230px;min-height:96px;display:flex;align-items:center;justify-content:center;
text-align:center;padding:18px 44px;font-size:13px;font-weight:700;background:var(--gry-bg);color:var(--fg);
clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}
.flow .paths{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}
.flow .path{display:flex;flex-direction:column;align-items:stretch}
.flow .path.no{border-left:2px dashed var(--line);padding-left:14px}
.flow .lbl{align-self:center;font-size:12px;font-weight:700;color:var(--muted);padding:2px 0}
.flow .endbox{border:1.5px dashed var(--red);color:var(--red);background:transparent}
.flow .rejoin{border:1.5px dashed var(--line);color:var(--muted);background:transparent}
@media (max-width:600px){.flow .paths{grid-template-columns:1fr}.flow .path.no{order:-1;margin-left:10px}}
.strip a{text-decoration:none;font-size:13px;border-radius:8px;padding:6px 10px;font-weight:500}
.checks{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:6px;margin:10px 0}
.check{border-radius:8px;padding:6px 8px;font-size:13px}
.check b{display:block;font-weight:600}
.c-pass{background:var(--grn-bg);color:var(--grn)} .c-friction{background:var(--yel-bg);color:var(--yel)}
.c-block{background:var(--red-bg);color:var(--red)} .c-unchecked{background:var(--gry-bg);color:var(--gry)}
.asks{margin:8px 0 0;padding-left:18px} .asks li{margin:4px 0}
.st{font-size:11px;border-radius:4px;padding:1px 6px;margin-left:6px;font-weight:600;text-transform:uppercase}
.s-open{background:var(--yel-bg);color:var(--yel)} .s-closed,.s-merged{background:var(--grn-bg);color:var(--grn)}
.none{color:var(--red);font-weight:600}
.meta{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:var(--muted);margin:6px 0}
.team{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:0 6px;font-size:12px;margin-right:4px}
.ev{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px} .ev img{height:96px;border-radius:6px;border:1px solid var(--line)}
.step:target,.future:target{outline:2px solid var(--accent)}
.card.future{border-style:dashed;border-width:2px}
.recheck{color:var(--yel);font-weight:600}
.note{border-left:3px solid var(--accent);padding:8px 12px;background:var(--card);border-radius:0 8px 8px 0;margin:12px 0}
table{border-collapse:collapse;width:100%;font-size:14px} td,th{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}
@media (max-width:600px){h1{font-size:23px}.ev img{height:72px}}
"""

# OS switcher, only on pages with a journey that varies by OS. No script: radio buttons pick the OS,
# and :has() hides the other OSes' panes. Without :has() (or without CSS) every OS shows, stacked
# under its name, and the switcher stays hidden.
OS_CSS = """
.osj .os-seg{display:none;border:0;padding:0;margin:14px 0 6px;min-width:0;position:relative}
.osj:has(.os-seg input) .os-seg{display:block}
.os-seg legend{padding:0;margin-bottom:6px;font-size:13px;color:var(--muted)}
.seg{display:inline-flex;flex-wrap:wrap;gap:2px;padding:3px;border:1px solid var(--line);border-radius:10px;background:var(--card)}
.seg input{position:absolute;width:1px;height:1px;margin:-1px;padding:0;border:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.seg label{display:inline-flex;align-items:center;min-height:40px;padding:0 18px;border-radius:8px;font-size:14px;font-weight:600;color:var(--muted);cursor:pointer}
.seg label:hover{color:var(--fg)}
.seg input:checked+label{background:var(--fg);color:var(--bg)}
.seg input:focus-visible+label{outline:2px solid var(--accent);outline-offset:2px}
""" + "".join(
    f'.osj:has(.os-seg input[value="{o}"]:checked) .osp:not(.os-{o}){{display:none}}\n' for o in OSES) + """
.osj:has(.os-seg input:checked) .os-tag{display:none}
.os-tag{font-size:13px;font-weight:700;color:var(--muted);margin-right:4px}
div.os-tag{margin:12px 0 0;padding-top:8px;border-top:1px solid var(--line)}
.oss{display:inline-flex;flex-wrap:wrap;gap:4px 12px;align-items:center}
.osc{white-space:nowrap;font-size:13px}
.osj a,.osj p{overflow-wrap:anywhere}
"""


def page(title, body, desc="", css=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22%3E%3Ctext y=%22.9em%22 font-size=%2290%22%3E%E2%9B%BA%3C/text%3E%3C/svg%3E">
<meta name="description" content="{e(desc)}"><style>{CSS}{css}</style></head><body><main>{body}</main></body></html>
"""


def chip(st): return f'<span class="chip {st}">{LABEL[st]}</span>'


def branches(j):
    """Side paths a person takes only when something goes wrong: {name: [steps]} in file order.
    A step joins one with `branch: <name>`; the journey's `branches:` map can say when it applies."""
    out = {}
    for s in j["steps"]:
        if s.get("branch"):
            out.setdefault(s["branch"], []).append(s)
    return out


def branch_meta(j, name):
    """`branches:` entries are {why, question, from, rejoin | end | done, answers}; a bare string is just the why.
    `rejoin` names the main-path step the branch comes back to; `end` says where a person gets stuck;
    `done` is a different, good ending (the branch reaches its own goal).
    `answers: [main, side]` names the two answers to the question (default Yes, No): the first continues the
    main path, the second takes the branch, so a fork can read as a choice ("Keystore key" / "Keycard").
    (Not `yes:` / `no:` keys: YAML reads those as true and false.)"""
    m = (j.get("branches") or {}).get(name) or {}
    return {"why": m} if isinstance(m, str) else m


def answers(m):
    a = m.get("answers") or []
    return (a[0] if len(a) > 0 else "Yes", a[1] if len(a) > 1 else "No")


def flow(j, href=""):
    """The journey as a flowchart: status-coloured step boxes, a decision diamond where a branch leaves
    the main path (Yes continues, No takes the branch), and the branch's end: back to a step, or a stop."""
    main = [s for s in j["steps"] if not s.get("branch")]
    forks = {branch_meta(j, n).get("from"): n for n in branches(j)}
    names = {s["id"]: s["name"] for s in j["steps"]}

    def node(s):
        st = step_status(s["checks"])
        return (f'<a class="node {st}" href="{href}#{e(s["id"])}">{e(s["name"])}'
                f'<small>{LABEL[st]}</small></a>')

    def run(steps):
        out = []
        for i, s in enumerate(steps):
            if i:
                out.append('<div class="arrow">↓</div>')
            out.append(node(s))
            name = forks.get(s["id"])
            if name:
                m = branch_meta(j, name)
                b = branches(j)[name]
                side = [node(x) if k == 0 else '<div class="arrow">↓</div>' + node(x) for k, x in enumerate(b)]
                if m.get("rejoin"):
                    end = (f'<a class="node rejoin" href="{href}#{e(m["rejoin"])}">↩ Back to: '
                           f'{e(names.get(m["rejoin"], m["rejoin"]))}</a>')
                elif m.get("done"):
                    end = f'<div class="node rejoin">✓ {e(m["done"])}</div>'
                else:
                    end = f'<div class="node endbox">✕ {e(m.get("end") or "Stops here")}</div>'
                rest = run(steps[i + 1:])
                out.append(f'<div class="arrow">↓</div><div class="fork">'
                           f'<div class="diamond">{e(m.get("question") or name)}</div>'
                           f'<div class="paths"><div class="path yes"><div class="lbl">{e(answers(m)[0])} ↓</div>{rest}</div>'
                           f'<div class="path no"><div class="lbl">{e(answers(m)[1])} ↓ {e(name)}</div>{"".join(side)}'
                           f'<div class="arrow">↓</div>{end}</div></div></div>')
                return "".join(out)
        return "".join(out)

    return f'<div class="flow">{run(main)}</div>'


def worst(j, o=None, branch=None):
    """A journey is as good as its worst step on the main path: on one OS, or across all of them when
    o is None. A branch is judged on its own (branch=<name>) and shown next to the main path."""
    return min((view_status(v) for x, s, v, _ in views(j)
                if (not o or x == o) and s.get("branch") == branch), key=RANK.get)


def strip(j, href="", o=None):
    """The main path, then each branch as its own indented strip with its own status."""
    out = [_strip(j, [s for s in j["steps"] if not s.get("branch")], href, o)]
    for name, steps in branches(j).items():
        out.append(f'<div class="branch"><span class="branch-tag">↳ {e(name)}</span>{chip(worst(j, o, name))}'
                   f'{_strip(j, steps, href, o)}</div>')
    return "".join(out)


def _strip(j, steps, href="", o=None):
    out = []
    for s in steps:
        st = view_status(on_os(s, o, j))
        out.append(f'<a class="{st}" href="{href}#{e(s["id"])}" title="{LABEL[st]}">{e(s["name"])}</a>')
    return f'<div class="strip">{"".join(out)}</div>'


def os_chips(j, oses):
    return '<span class="oss">' + "".join(
        f'<span class="osc">{OSES[o]} {chip(worst(j, o))}</span>' for o in oses) + "</span>"


def os_switcher(jid, oses):
    """Radio buttons styled as a segmented control: Tab reaches it, arrow keys switch OS."""
    items = "".join(
        f'<input type="radio" name="os-{e(jid)}" id="os-{e(jid)}-{o}" value="{o}"{" checked" if i == 0 else ""}>'
        f'<label for="os-{e(jid)}-{o}">{OSES[o]}</label>' for i, o in enumerate(oses))
    return f'<fieldset class="os-seg"><legend>Show the steps on</legend><div class="seg">{items}</div></fieldset>'


def os_strips(j, oses, href=""):
    return "".join(f'<div class="osp os-{o}"><span class="os-tag">{OSES[o]}</span>{strip(j, href, o)}</div>'
                   for o in oses)


INTRO = """<p><b>Can a person do this in Basecamp today?</b> Each journey is a goal a real user has, split
into steps, and each step gets six user-experience checks. A journey is as good as its worst step.</p>
<div class="note small"><b>Red means a person can't get past this step today</b>, not that a team did
something wrong: many parts move at once, and most reds sit where two teams' work meets. Every step
names the issue or PR that would turn it green.</div>"""

LEGEND = """<table class="small"><tr><th>Status</th><th>Meaning</th></tr>
<tr><td><span class="chip red">Blocked</span></td><td>A check fails: a person can't continue</td></tr>
<tr><td><span class="chip yellow">Friction</span></td><td>Works, but costs the user: a wait, a workaround, a confusing state</td></tr>
<tr><td><span class="chip green">Works</span></td><td>All six checks pass</td></tr>
<tr><td><span class="chip partial">Partly checked</span></td><td>What was checked passes; the rest isn't checked yet</td></tr>
<tr><td><span class="chip unknown">Not checked</span></td><td>Nothing checked yet (on that system)</td></tr>
<tr><td><span class="chip na">Not available</span></td><td>An app it needs has no build for that system in the official catalog</td></tr></table>
<table class="small" style="margin-top:10px"><tr><th>Check</th><th>Passes when</th></tr>""" + "".join(
    f"<tr><td><b>{c}</b></td><td>{e(h)}</td></tr>" for c, h in CHECK_HELP.items()) + "</table>"


def render_step(s, cfg, cache, wstate, hist=None, j=None, oses=()):
    hist = hist or {}
    key = f"{j['id']}/{s['id']}"
    named = os_named(j)

    def rows(o, v):  # the history of the record this pane shows: none where nothing was run
        if v.get("na") or v.get("not_run"):
            return None
        return hist.get(f"{key}/{o}" if o in named else key)
    if oses:  # one pane per OS under the shared title; the switcher shows one at a time
        vs = [(o, on_os(s, o, j)) for o in oses]
        badge = '<span class="oss">' + "".join(f'<span class="osp os-{o}"><span class="os-tag">{OSES[o]}</span>'
                                               f'{chip(view_status(v))}</span>' for o, v in vs) + "</span>"
        detail = "".join(f'<div class="osp os-{o}"><div class="os-tag">{OSES[o]}</div>'
                         f'{step_detail(v, cfg, cache, wstate, rows(o, v))}</div>' for o, v in vs)
    else:
        badge = chip(step_status(s["checks"]))
        detail = step_detail(s, cfg, cache, wstate, hist.get(key))
    return f"""<section class="card step" id="{e(s['id'])}">
<div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:baseline">
<h3><a href="#{e(s['id'])}" style="color:inherit;text-decoration:none">{e(s['name'])}</a></h3>{badge}</div>
{detail}
</section>"""


def notes_html(notes):
    """A step's notes: a string is one paragraph; a list is a lead line, then bullets.
    **text** becomes bold, so each bullet can start with its label."""
    import re
    def fmt(t):
        return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(str(t)))
    if isinstance(notes, list):
        if not notes:
            return ""
        lead, rest = notes[0], notes[1:]
        items = "".join(f"<li>{fmt(x)}</li>" for x in rest)
        return f'<p>{fmt(lead)}</p>' + (f'<ul class="notes">{items}</ul>' if items else "")
    return f"<p>{fmt(notes)}</p>"


def step_detail(s, cfg, cache, wstate, rows):
    """Everything under a step's title: meta, checks, notes, asks, evidence, history."""
    st = view_status(s)
    rows = rows or []
    stage = {x["id"]: x["name"] for x in cfg["stages"]}.get(s.get("stage"), s.get("stage"))
    checks = "".join(
        f'<div class="check c-{e(s["checks"].get(c, "unchecked"))}" title="{e(CHECK_HELP[c])}"><b>{c}</b>{e(s["checks"].get(c, "unchecked"))}</div>'
        for c in CHECKS)
    checked =f'checked {e(s["checked"])}' + (f' on {e(s["version"])}' if s.get("version") else "") if s.get("checked") else "not checked yet"
    since_html = f'<span>{LABEL[st]} since {e(rows[-1]["date"])}</span>' if rows else ""
    hist_html = ""
    if len(rows) > 1:
        hist_html = '<div class="small muted" style="margin-top:6px">History: ' + " → ".join(
            f'{e(r["date"])} {e(LABEL[r["status"]])}' for r in rows) + "</div>"
    rc = recheck(s, cfg, wstate)
    rc_html = f'<span class="recheck">⟳ recheck: {e(", ".join(rc[:3]))} shipped since</span>' if rc else ""
    asks = s.get("asks")
    if asks:
        ask_html = "<ul class='asks'>" + "".join(
            f'<li><a href="{e(a["url"])}">{e(short(a["url"]))}</a> {e(a.get("label", ""))}{state_chip(a["url"], cache)}</li>'
            for a in asks) + "</ul>"
    elif st in ("red", "yellow"):
        ask_html = '<div class="small none">No issue filed yet.</div>'
    elif st == "na" or s.get("not_run"):
        ask_html = '<div class="small muted">Nothing checked here.</div>'
    else:
        ask_html = '<div class="small muted">Nothing open.</div>'
    ev = s.get("evidence") or []
    up = lambda x: x if "://" in str(x) else f"../{x}"
    imgs = "".join(f'<a href="{e(up(x))}"><img src="{e(up(x))}" alt="evidence screenshot" loading="lazy"></a>'
                   for x in ev if str(x).endswith(".png"))
    links = " · ".join(f'<a href="{e(x)}">{e(short(x))}</a>' for x in ev if str(x).startswith("http"))
    docs = " · ".join(f'<a href="{e(u)}">{e(doc_title(u))}</a>' for u in docs_of(s))
    nxt = s.get("continues_in")
    return f"""<div class="meta"><span>{e(stage)}</span><span>{checked}</span>{since_html}{rc_html}</div>
{f'<div class="small">Docs: {docs}</div>' if docs else ''}
{f'<div class="small"><b>Continues in:</b> <a href="{e(nxt)}.html">{e(JOURNEY_NAMES.get(nxt, nxt))}</a></div>' if nxt else ''}
<div class="checks">{checks}</div>
{notes_html(s.get('notes', ''))}
<div class="small"><b>What turns it green</b></div>{ask_html}
{f'<div class="small muted" style="margin-top:6px">Evidence: {links}</div>' if links else ''}
{f'<div class="ev">{imgs}</div>' if imgs else ''}
{hist_html}"""


JOURNEY_NAMES = {}  # id -> name, filled in by main() for "Continues in" links


def doc_title(url):
    """A docs page's title from the cache (build.py --refresh), else its last path segment."""
    t = (ISSUE_CACHE.get(doc_key(url)) or {}).get("title")
    return t or doc_key(url).rsplit("/", 1)[-1].replace("-", " ").capitalize()


def persona_names(cfg, j):
    """The journey's personas by name, primary first (journeys.yaml personas:)."""
    names = {p["id"]: p["name"] for p in cfg.get("personas") or []}
    return ", ".join(names.get(x, x) for x in j.get("personas") or [])


def render_journey(j, cfg, cache, wstate, built, hist=None):
    w = worst(j)
    up = j.get("upstream") or []
    up_html = ""
    if up:
        rows = "".join(
            f'<li><a href="{JOURNEYS_SITE}{n}">#{n}</a> {e((cache.get(f"logos-co/journeys.logos.co#{n}") or {}).get("title", ""))}'
            f'{state_chip(f"{JOURNEYS_SITE}{n}", cache)}</li>' for n in up)
        up_html = f"""<h2>On journeys.logos.co</h2><p class="small muted">The R&amp;D and docs tracker for the
capabilities this path uses. "Closed" there means built and documented; this page checks whether a person
can do it end to end.</p><ul class="asks small">{rows}</ul>"""
    oses = journey_oses(j)
    notes_b = j.get("branches") or {}
    parts, cur = [], None
    for s in j["steps"]:
        b = s.get("branch")
        if b and b != cur:
            parts.append(f'<h3 class="branch-h">↳ Branch: {e(b)} {chip(worst(j, None, b))}</h3>'
                         + (f'<p class="small">{e(branch_meta(j, b)["why"])}</p>' if branch_meta(j, b).get("why") else ""))
        if cur and not b:
            parts.append('<h3 class="branch-h">Main path continues</h3>')
        cur = b
        parts.append(render_step(s, cfg, cache, wstate, hist, j, oses))
    steps = "".join(parts)
    crit = '<span class="chip red" style="margin-left:6px">launch-critical (proposed)</span>' if j.get("launch_critical") else ""
    if oses:  # per-OS status up top; the switcher drives the strip and every step below it
        status_html, strip_html, open_, close_ = os_chips(j, oses), os_strips(j, oses), \
            f'<div class="osj">{os_switcher(j["id"], oses)}', "</div>"
    else:
        # A flowchart nests each fork inside the last one's Yes path, so past two forks it gets too narrow
        # to read: then the main path and each branch are strips.
        status_html, strip_html, open_, close_ = chip(w), (flow(j) if 0 < len(branches(j)) <= 2 else strip(j)), "", ""
    body = f"""<div class="small"><a href="index.html">← All journeys</a> · <a href="../index.html#{e(j['id'])}">This journey on the board</a></div>
<h1>{e(j['name'])}</h1>
{f'<p class="card" style="border-left:4px solid #888">{retired_note(j)} Kept as a record; it no longer counts on the board.</p>' if j.get("group") == "retired" else ""}
<div class="meta"><span>For: {e(persona_names(cfg, j))}</span>{status_html}{crit}</div>
<p><b>Value:</b> {e(j.get('value', ''))}</p>
<p>{e(j.get('why', ''))}</p>
{open_}{strip_html}
<p class="small muted">Click a step to jump to it. Each step has its own link to share: this page + #step-id.</p>
<h2>Steps</h2>{steps}{close_}{up_html}
<p class="small muted" style="margin-top:40px">Built {built}. Source: <a href="https://github.com/xAlisher/bc-journeys">xAlisher/bc-journeys</a>.</p>"""
    return page(j["name"], body, j.get("why", ""), OS_CSS if oses else "")


FUTURE_INTRO = """<p><b>Experiments and directions we're exploring. Not promises:</b> what's committed is on the
<a href="https://roadmap.logos.co" target="_blank" rel="noopener">public roadmap</a>. None of these is built yet.
Each card shows how far it got: Idea, Prototype, Proposed upstream, Shipped. A shipped card moves to the
journeys above, with real checks.</p>"""


def link_html(x, cache):
    return f'<a href="{e(x["url"])}">{e(x.get("label") or short(x["url"]))}</a>{state_chip(x["url"], cache)}'


def render_future(cfg, cache):
    """The future cards, on the classic index: stage, goal, why, sketched steps, links and how to help."""
    out = ""
    for j in future(cfg):
        links = "".join(f'<li><span class="team">{e(LINK_KINDS.get(x.get("kind"), x.get("kind") or "Link"))}</span> '
                        f'{link_html(x, cache)}</li>' for x in j.get("links") or [])
        helps = "".join(f"<li>{link_html(x, cache)}</li>" for x in j.get("help") or [])
        steps = " → ".join(e(s["name"]) for s in j.get("steps") or [])
        out += f"""<section class="card future" id="{e(j['id'])}"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">
<h3>{e(j['name'])}</h3><span class="chip unknown">Not built yet · {e(FUTURE_STAGES.get(j.get('stage'), j.get('stage')))}</span></div>
<p class="small"><b>Goal:</b> {e(j.get('value', ''))}</p>
<p class="small"><b>Why Basecamp needs it:</b> {e(j.get('why', ''))}</p>
{f'<p class="small muted">Sketched steps: {steps}</p>' if steps else ''}
{f'<div class="small"><b>Links</b></div><ul class="asks small">{links}</ul>' if links else ''}
{f'<div class="small"><b>How to help</b></div><ul class="asks small">{helps}</ul>' if helps else ''}</section>"""
    return out


def render_index(cfg, cache, built):
    rows = ""
    any_os = False
    for j in today(cfg):
        w = worst(j)
        oses = journey_oses(j)
        any_os = any_os or bool(oses)
        reds = len({s["id"] for _, s, v, _ in views(j) if view_status(v) == "red"})  # on any OS
        crit = ' <span class="chip red">launch-critical (proposed)</span>' if j.get("launch_critical") else ""
        href = e(j['id']) + '.html'
        if oses:
            status_html = os_chips(j, oses)
            strip_html = f'<div class="osj">{os_switcher(j["id"], oses)}{os_strips(j, oses, href)}</div>'
        else:
            status_html, strip_html = chip(w), strip(j, href)
        rows += f"""<section class="card"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">
<h3><a href="{e(j['id'])}.html">{e(j['name'])}</a>{crit}</h3>{status_html}</div>
<p class="small"><b>Value:</b> {e(j.get('value', ''))}</p>
<p class="small">{e(j.get('why', ''))}</p>{strip_html}
<div class="small muted">{len(j['steps'])} steps · {reds} blocked</div></section>"""
    cc = cfg.get("crosscutting") or []
    cc_html = ""
    if cc:
        cc_html = "<h2>Across journeys</h2><ul class='asks'>" + "".join(
            f'<li><a href="{e(c["url"])}">{e(short(c["url"]))}</a> {e(c["label"])}{state_chip(c["url"], cache)}</li>'
            for c in cc) + "</ul>"
    fut = render_future(cfg, cache)
    fut_html = f'<h2 id="future">Future: not built yet</h2>{FUTURE_INTRO}{fut}' if fut else ""
    ret = "".join(f'<li><a href="{e(j["id"])}.html">{e(j["name"])}</a>: {retired_note(j)}</li>' for j in retired(cfg))
    fut_html += (f'<h2 id="retired">Retired</h2><p class="small muted">Paths that no longer exist to check. '
                 f'Their records stay; they count nowhere.</p><ul class="asks small">{ret}</ul>') if ret else ""
    body = f"""<div class="small"><a href="../index.html">← The journeys board</a> · Classic list view</div>
<h1>Basecamp journeys</h1>{INTRO}<p class="small"><a href="../platforms.html">Which official apps run on Linux, macOS and Windows</a></p><h2>Journeys</h2>{rows}{cc_html}{fut_html}
<h2>How to read it</h2>{LEGEND}
<h2>How this relates to journeys.logos.co</h2>
<p><a href="https://journeys.logos.co">journeys.logos.co</a> tracks whether R&amp;D shipped and documented a
capability. This site checks whether a person can actually get through a whole path in Basecamp today,
step by step, and links each step to the journeys.logos.co issues it builds on.</p>
<p class="small muted" style="margin-top:40px">Built {built}. Source and data: <a href="https://github.com/xAlisher/bc-journeys">xAlisher/bc-journeys</a>.</p>"""
    return page("Basecamp journeys: classic list", body, "Can a person do this in Basecamp today?", OS_CSS if any_os else "")


# ---- grounding lint + status summary -----------------------------------------------------------

STALE_DAYS = 21


def unexplained(s):
    """Friction and block checks of a step (as seen on one OS) with no ask mapped to them and no reason."""
    mapped = {c for a in s.get("asks") or [] for c in a.get("checks") or []}
    reasons = s.get("reasons") or {}
    return [(c, s["checks"].get(c)) for c in CHECKS
            if s["checks"].get(c) in ("friction", "block") and c not in mapped and not reasons.get(c)]


def ask_fit(s, cache):
    """Asks that don't fit their step (as seen on one OS): an open issue/PR that maps to no failing check
    there (it fixes nothing on this step: drop it or map it), and a closed/merged one whose checks still fail
    (re-check the step, or the fix didn't cover it). Links that aren't issues/PRs (docs pages) are skipped."""
    out = []
    for a in s.get("asks") or []:
        k = issue_key(a["url"])
        if not k:
            continue
        cs = a.get("checks")
        if cs is None:
            continue  # not mapped yet: reported elsewhere
        failing = [c for c in cs if s["checks"].get(c) in ("friction", "block")]
        st = (cache.get(k) or {}).get("state", "open")
        passed = [c for c in cs if s["checks"].get(c) == "pass"]
        if st == "open" and (not cs or len(passed) == len(cs)):
            out.append(f"{short(a['url'])} is open but fixes no failing check here"
                       + (f" ({', '.join(cs)} pass)" if cs else " (checks: [])"))
        elif st == "merged" and failing:
            out.append(f"{short(a['url'])} is merged; {', '.join(failing)} still fail: re-check once it's released")
        elif st == "closed" and failing:
            out.append(f"{short(a['url'])} is closed but {', '.join(failing)} still fail: re-check, or reopen/file anew")
    return out


def lint_explained(where, blk, errors, warns):
    """`reasons:` and an ask's `checks:` may name only the six checks; a reason is one short plain sentence."""
    r = blk.get("reasons")
    if r is not None and not isinstance(r, dict):
        errors.append(f"{where}: reasons must map a check to a sentence")
        r = None
    for c, t in (r or {}).items():
        if c not in CHECKS:
            errors.append(f"{where}: reason for unknown check {c!r} (use {', '.join(CHECKS)})")
        if not isinstance(t, str) or not t.strip():
            errors.append(f"{where}: reason for {c} is empty or not text")
        elif len(t) > REASON_MAX:
            warns.append(f"{where}: reason for {c} is {len(t)} characters (at most {REASON_MAX})")
        elif "—" in t:
            warns.append(f"{where}: reason for {c} has an em dash")
    for a in blk.get("asks") or []:
        cs = a.get("checks")
        if cs is not None and not isinstance(cs, list):
            errors.append(f"{where}: ask {short(a['url'])}: checks must be a list")
            continue
        for c in cs or []:
            if c not in CHECKS:
                errors.append(f"{where}: ask {short(a['url'])} names unknown check {c!r} (use {', '.join(CHECKS)})")


# A check's time: a date, or (from 2026-12-09) a date and local time with its offset, quoted in the yaml:
# checked: "2026-12-09T12:00+01:00". The board shows "today 12:00" in the viewer's own time zone.
CHECKED_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([ T]\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:?\d{2})?)?$")
ISSUE_CACHE = json.loads((HERE / "issues.json").read_text()) if (HERE / "issues.json").exists() else {}


def lint_future(j, errors, warns):
    """A future card: a stage, a goal (value), why Basecamp needs it, links and how to help. It is never
    checked: sketched steps may carry only unchecked checks and no check date or version."""
    jid = j["id"]
    if j.get("stage") not in FUTURE_STAGES:
        errors.append(f"{jid}: future journeys need a stage: {', '.join(FUTURE_STAGES)} (got {j.get('stage')!r})")
    elif j["stage"] == "shipped":
        warns.append(f"{jid}: shipped: move it to the journeys checked today (group: today) with real checks")
    if not str(j.get("why", "")).strip():
        errors.append(f"{jid}: no why (why Basecamp needs it)")
    for k in ("launch_critical", "upstream", "branches"):
        if j.get(k):
            errors.append(f"{jid}: {k} is for journeys checked today, not future cards")
    for field, kinds in (("links", LINK_KINDS), ("help", None)):
        xs = j.get(field) or []
        if not isinstance(xs, list):
            errors.append(f"{jid}: {field} must be a list of {{url, label{', kind' if kinds else ''}}}")
            continue
        for x in xs:
            if not isinstance(x, dict) or not str(x.get("url", "")).startswith("https://") or not x.get("label"):
                errors.append(f"{jid}: {field}: each needs an https url and a label (got {x!r})")
            elif kinds and x.get("kind") not in kinds:
                errors.append(f"{jid}: link {x['url']}: kind must be one of {', '.join(kinds)} (got {x.get('kind')!r})")
    if not j.get("help"):
        warns.append(f"{jid}: no 'how to help' links")
    for s in j.get("steps") or []:
        where = f"{jid}#{s.get('id')}"
        if not s.get("id") or not s.get("name"):
            errors.append(f"{where}: a sketched step needs an id and a name")
        bad = [c for c, v in (s.get("checks") or {}).items() if v != "unchecked"]
        if bad:
            errors.append(f"{where}: future journeys aren't checked: {', '.join(bad)} must be unchecked")
        for k in ("checked", "version", "evidence", "reasons", "os", "branch"):
            if s.get(k):
                errors.append(f"{where}: {k} is for journeys checked today, not a sketched step")


SEMVER = re.compile(r"\d+\.\d+\.\d+")
BASECAMP_REPO = "logos-co/logos-basecamp"


def lint_target(cfg, wstate, errors, warns):
    """`target:` is the Basecamp release the board is checked against, switched by hand at each release. It must
    be a release version; with a watcher state, warn when Basecamp has released something newer."""
    t = cfg.get("target")
    if t is None:
        warns.append("no target: (the Basecamp release the board is checked against), so the board shows no coverage")
        return
    if not SEMVER.fullmatch(str(t)):
        errors.append(f"target {t!r} isn't a release version like 0.4.1")
        return
    tag = (((wstate or {}).get("repos", {}).get(BASECAMP_REPO) or {}).get("release") or {}).get("tag")
    tag = str(tag or "").lstrip("v")
    if SEMVER.fullmatch(tag) and tuple(map(int, tag.split("."))) > tuple(map(int, str(t).split("."))):
        warns.append(f"Basecamp {tag} is out, newer than target {t}: recheck the journeys on it, then switch target")


def lint(cfg):
    """Errors break grounding (a status nobody can trace); warnings are things to act on."""
    errors, warns = [], []
    today_ = date.today()
    journeys = {f"{x['id']}.html" for x in today(cfg)}
    ids = [j["id"] for j in cfg["journeys"]]
    for x in {i for i in ids if ids.count(i) > 1}:
        errors.append(f"{x}: two journeys share this id")
    pids = [p.get("id") for p in platforms(cfg)]
    for p in cfg.get("platforms") or []:
        if not p.get("id") or not p.get("name") or not isinstance(p.get("basecamp", True), bool):
            errors.append(f"platforms: each needs an id, a name and basecamp: true|false (got {p!r})")
        if pids.count(p.get("id")) > 1:
            errors.append(f"platforms: {p.get('id')} is listed twice")
    for j in cfg["journeys"]:
        if j.get("group", "today") not in GROUPS:
            errors.append(f"{j['id']}: group must be today, future or retired (got {j.get('group')!r})")
        if j.get("group") == "retired" and not ((j.get("retired") or {}).get("date") and (j.get("retired") or {}).get("reason")):
            errors.append(f"{j['id']}: a retired journey needs retired: {{date, reason}}")
        # Every journey ends in something a person values; a path to nowhere isn't a journey.
        if not str(j.get("value", "")).strip():
            errors.append(f"{j['id']}: no value (what the person gets at the end)")
        # Who it is for and where they are (personas:, lifecycle: at the top of journeys.yaml).
        known = {p.get("id") for p in cfg.get("personas") or []}
        stages = {x.get("id") for x in cfg.get("lifecycle") or []}
        if not j.get("personas"):
            errors.append(f"{j['id']}: no personas (who it is for, primary first)")
        for x in j.get("personas") or []:
            if x not in known:
                errors.append(f"{j['id']}: unknown persona {x!r}")
        for where, lc in [(j["id"], j.get("lifecycle"))] + [(f"{j['id']}#{s_.get('id')}", s_.get("lifecycle")) for s_ in j.get("steps") or [] if "lifecycle" in s_]:
            if lc not in stages:
                errors.append(f"{where}: lifecycle must be one of {', '.join(sorted(stages))} (got {lc!r})")
    for j in future(cfg):
        lint_future(j, errors, warns)
    tracks = cfg.get("tracks") or {}
    tids = {j["id"]: j for j in today(cfg)}
    for name, tr in tracks.items():
        if name not in TRACKS:
            errors.append(f"tracks: unknown track {name!r} (use {', '.join(TRACKS)})")
        root = (tr or {}).get("root")
        if root not in tids:
            errors.append(f"tracks: {name}: root {root!r} is not a journey checked today")
        elif tids[root].get("track", "user") != name:
            errors.append(f"tracks: {name}: its root {root} sits on track {tids[root].get('track', 'user')!r}")
    for j in cfg["journeys"]:
        if j.get("track", "user") not in TRACKS:
            errors.append(f"{j['id']}: track must be one of {', '.join(TRACKS)} (got {j.get('track')!r})")
        elif tracks and j.get("track", "user") not in tracks:
            errors.append(f"{j['id']}: track {j.get('track')!r} has no root in tracks:")
    for j in today(cfg):
        for s in j["steps"]:
            where = f"{j['id']}#{s['id']}"
            for u in docs_of(s):
                if not isinstance(u, str) or not u.startswith(DOCS):
                    errors.append(f"{where}: docs must be a {DOCS} page (got {u!r})")
                elif (ISSUE_CACHE.get(doc_key(u)) or {}).get("listed") is False:
                    warns.append(f"{where}: docs page not in {DOCS_INDEX}: check it exists ({u})")
            nxt = s.get("continues_in")
            if nxt is not None and (nxt not in tids or nxt == j["id"]):
                errors.append(f"{where}: continues_in must name another journey checked today (got {nxt!r})")
        ids_ = {s["id"] for s in j["steps"]}
        for name, m in (j.get("branches") or {}).items():
            if not isinstance(m, dict):
                continue
            ends = [k for k in ("rejoin", "end", "done") if m.get(k)]
            if len(ends) > 1:
                errors.append(f"{j['id']}: branch {name!r} has {' and '.join(ends)}: pick one way it ends")
            if m.get("from") not in ids_:
                errors.append(f"{j['id']}: branch {name!r} leaves from no step: {m.get('from')!r}")
            if m.get("rejoin") and m["rejoin"] not in ids_:
                errors.append(f"{j['id']}: branch {name!r} rejoins no step: {m['rejoin']!r}")
            if not any(s.get("branch") == name for s in j["steps"]):
                errors.append(f"{j['id']}: branch {name!r} has no steps")
    for j in today(cfg):
        for k in ("stage", "links", "help"):
            if j.get(k):
                errors.append(f"{j['id']}: {k} is for future cards; a journey checked today has steps with checks")
        for name, m in (j.get("branches") or {}).items():
            m = m if isinstance(m, dict) else {}
            a = m.get("answers")
            if a is not None and not (isinstance(a, list) and len(a) == 2 and all(isinstance(x, str) and x.strip() for x in a)):
                errors.append(f"{j['id']}: branch {name!r}: answers must be two short answers: [main path, branch]")
            for k in (True, False, "yes", "no"):
                if k in m:
                    errors.append(f"{j['id']}: branch {name!r}: use answers: [main, side], not yes:/no: (YAML reads them as true/false)")
        for s in j["steps"]:
            lint_explained(f"{j['id']}#{s['id']}", s, errors, warns)
            for o, v in (s.get("os") or {}).items():
                if o not in OSES:
                    errors.append(f"{j['id']}#{s['id']}: unknown OS {o!r} (use {', '.join(OSES)})")
                for k in set(v or {}) - OS_FIELDS:
                    errors.append(f"{j['id']}#{s['id']}: {o}.{k} can't vary by OS (only {', '.join(sorted(OS_FIELDS))})")
                lint_explained(f"{j['id']}#{s['id']} on {o}", v or {}, errors, warns)
        for k, on in [("journey", j.get("checked_on"))] + [(s["id"], s.get("checked_on")) for s in j["steps"]]:
            if on is not None and not (isinstance(on, list) and on and all(o in OSES for o in on)):
                errors.append(f"{j['id']}{'' if k == 'journey' else '#' + k}: checked_on must list systems from {', '.join(OSES)} (got {on!r})")
        apps = j.get("apps")
        if apps is not None and not (isinstance(apps, list) and all(isinstance(a, str) for a in apps)):
            errors.append(f"{j['id']}: apps must be a list of catalog package names (got {apps!r})")
        elif apps and not PACKAGES:
            warns.append(f"{j['id']}: apps can't be checked: no platforms.json (run platforms.py)")
        for a in apps or []:
            if PACKAGES and a not in PACKAGES:
                errors.append(f"{j['id']}: apps: {a!r} is not a package in the official catalog (platforms.json)")
            elif PACKAGES and PACKAGES[a].get("type") != "ui_qml":
                warns.append(f"{j['id']}: apps: {a} is a module, not an app ({PACKAGES[a].get('type')})")
        for o, _, s, _ in records(j):
            where = f"{j['id']}#{s['id']}" + (f" on {o}" if o else "")
            for a in s.get("asks") or []:
                if "://" not in a["url"] and a["url"] not in journeys:
                    errors.append(f"{where}: ask links to no journey: {a['url']}")
            if s.get("checked") and not CHECKED_RE.match(str(s["checked"])):
                errors.append(f"{where}: checked must be a date or a date and time, e.g. \"2026-12-09T12:00+01:00\" (got {s['checked']!r})")
            checked_any = any(v != "unchecked" for v in s["checks"].values())
            if checked_any and not (s.get("checked") and s.get("version")):
                errors.append(f"{where}: has results but no checked date + version")
            st = step_status(s["checks"])
            if st in ("red", "yellow") and not s.get("notes"):
                errors.append(f"{where}: {st} without notes saying what fails")
            for x in s.get("evidence") or []:
                if not str(x).startswith("http") and not (HERE / x).exists():
                    errors.append(f"{where}: evidence file missing: {x}")
            if st == "red" and not s.get("asks"):
                warns.append(f"{where}: red with no issue filed")
            for msg in ask_fit(s, ISSUE_CACHE):
                warns.append(f"{where}: {msg}")
            miss = unexplained(s)
            if miss:
                warns.append(f"{where}: no issue or reason for " + ", ".join(f"{c} ({v})" for c, v in miss))
            if s.get("checked"):
                age = (today_ - date.fromisoformat(str(s["checked"])[:10])).days
                if age > STALE_DAYS:
                    warns.append(f"{where}: checked {age} days ago")
    e2, w2, _ = pipeline_lint(cfg)
    return errors + e2, warns + w2


# ---- personas + rules lint (strict, from 2026-12-22) --------------------------------------------------
# Every run record, every step with a friction or block check (journeys.yaml) and every finding names the
# personas it affects: ids from `personas:` at the top of journeys.yaml, or `all`. Every friction or block
# check in a run record cites rule ids from rules/index.yaml, or `none-fits` with a one-line `none_fits:`
# reason. `personas_by: agent <date>` marks an agent's proposal that a person hasn't reviewed yet.
RULES_DIR = HERE / "rules"
RUNS_STRICT_FROM = "2026-12-22"  # run records dated earlier are exempt (append-only), unless backfilled_on is set
NONE_FITS = "none-fits"
FAILING = ("friction", "block")


def rule_index():
    """{id: entry} from rules/index.yaml."""
    f = RULES_DIR / "index.yaml"
    d = yaml.safe_load(f.read_text()) if f.exists() else {}
    return {r["id"]: r for r in (d or {}).get("rules") or []}


def persona_ids(cfg):
    return [p.get("id") for p in cfg.get("personas") or []]


def bad_personas(val, known):
    """None if `val` is a valid personas: value, else why not."""
    if val == "all" or val == ["all"]:
        return None
    if not val:
        return "no personas: (ids from journeys.yaml personas:, or all)"
    if not isinstance(val, list):
        return f"personas must be a list of ids or the word all (got {val!r})"
    unk = [x for x in val if x not in known]
    return f"unknown persona(s) {', '.join(map(str, unk))} (known: {', '.join(known)}, or all)" if unk else None


def failing_step(s):
    """A step with a friction or block check on any system: it describes a finding."""
    return any(v in FAILING for b in [s] + list((s.get("os") or {}).values()) for v in ((b or {}).get("checks") or {}).values())


def lint_rules_index(errors, warns):
    """rules/index.yaml lists every rules/*.md and nothing else; the app-review runbook (git config journeys.runbook,
    private) maps each U item to the same rule id as the index."""
    idx = rule_index()
    files = {p.stem for p in RULES_DIR.glob("UX-*.md")}
    for x in sorted(files - set(idx)):
        errors.append(f"rules/{x}.md is not in rules/index.yaml")
    for x in sorted(set(idx) - files):
        errors.append(f"rules/index.yaml: {x} has no rules/{x}.md")
    for rid, r in idx.items():
        st = r.get("stages")
        if not (st == "all" or isinstance(st, list) and st):
            errors.append(f"rules/index.yaml: {rid}: stages must be all or a list of step stages")
    try:
        rb = subprocess.run(["git", "config", "--path", "--get", "journeys.runbook"], cwd=HERE,
                            capture_output=True, text=True).stdout.strip()
    except OSError:
        rb = ""
    if rb and Path(rb).exists():
        mine = {r["runbook"]: rid for rid, r in idx.items() if r.get("runbook")}
        theirs = dict(re.findall(r"^\*\*(U\d+) [^*]+\*\* → (UX-[A-Z]+-\d+)", Path(rb).read_text(), re.M))
        for u in sorted(set(mine) | set(theirs), key=lambda u: int(u[1:])):
            if mine.get(u) != theirs.get(u):
                errors.append(f"runbook {u} maps to {theirs.get(u) or 'nothing'}, rules/index.yaml to {mine.get(u) or 'nothing'}")


def run_files():
    """[(path, run date, record or None, load error)] for runs/<date>/*.yaml."""
    out = []
    for p in sorted((HERE / "runs").glob("*/*.yaml")):
        try:
            out.append((p, p.parent.name, yaml.safe_load(p.read_text()) or {}, None))
        except yaml.YAMLError as x:
            out.append((p, p.parent.name, None, str(x).splitlines()[0]))
    return out


def strict_run(day, rec):
    return str(day) >= RUNS_STRICT_FROM or str((rec or {}).get("backfilled_on") or "") >= RUNS_STRICT_FROM


def lint_run(where, rec, known, rules, jids, errors, warns):
    why = bad_personas(rec.get("personas"), known)
    if why:
        errors.append(f"{where}: {why}")
    if rec.get("journey") not in jids:
        warns.append(f"{where}: journey {rec.get('journey')!r} is not in journeys.yaml")
    steps = rec.get("steps")
    if steps and not isinstance(steps, dict):
        errors.append(f"{where}: steps must map step ids to results (got a {type(steps).__name__})")
    for sid, st in (steps if isinstance(steps, dict) else {}).items():
        if not isinstance(st, dict):
            continue
        for field in ("checks", "rc_checks"):
            cs = st.get(field)
            if not isinstance(cs, dict):  # "not recorded", or none: nothing to grade
                continue
            for c, v in cs.items():
                val = v.get("value") if isinstance(v, dict) else v
                if val not in FAILING:
                    continue
                ids = v.get("rules") if isinstance(v, dict) and v.get("rules") is not None else st.get("rules")
                if isinstance(ids, dict):
                    ids = ids.get(c)
                here = f"{where} {sid}.{field}.{c} ({val})"
                if not ids:
                    errors.append(f"{here}: no rules: (ids from rules/index.yaml, or [{NONE_FITS}] with none_fits: reason)")
                    continue
                if not isinstance(ids, list):
                    ids = [ids]
                for r in ids:
                    if r != NONE_FITS and r not in rules:
                        errors.append(f"{here}: unknown rule {r!r}")
                if NONE_FITS in ids:
                    reason = (v.get("none_fits") if isinstance(v, dict) else None) or st.get("none_fits")
                    if isinstance(reason, dict):
                        reason = reason.get(c)
                    if not isinstance(reason, str) or not reason.strip():
                        errors.append(f"{here}: rules: [{NONE_FITS}] needs a one-line none_fits: reason")
                    elif len(reason) > REASON_MAX:
                        warns.append(f"{here}: none_fits reason is {len(reason)} characters (at most {REASON_MAX})")


def pipeline_lint(cfg):
    """Personas on run records and failing steps, rule ids on failing checks, rules index vs files. Returns
    (errors, warns, info): info counts the agent proposals waiting for review and the exempt records."""
    errors, warns = [], []
    known = persona_ids(cfg)
    rules = rule_index()
    lint_rules_index(errors, warns)
    proposed = 0
    for j in cfg["journeys"]:
        if j.get("group") == "future":
            continue
        for s in j.get("steps") or []:
            where = f"{j['id']}#{s['id']}"
            if "personas" in s or failing_step(s):
                why = bad_personas(s.get("personas"), known)
                if why:
                    errors.append(f"{where}: friction/block step: {why}")
            proposed += bool(s.get("personas_by"))
    jids = {j["id"] for j in cfg["journeys"]}
    exempt = 0
    for p, day, rec, err in run_files():
        where = str(p.relative_to(HERE))
        if err:
            errors.append(f"{where}: not valid YAML: {err}")
            continue
        if not strict_run(day, rec):
            exempt += 1
            continue
        lint_run(where, rec, known, rules, jids, errors, warns)
        proposed += bool(rec.get("personas_by"))
    return errors, warns, {"proposed": proposed, "exempt": exempt}


def pipeline_lines(cfg):
    errs, ws, info = pipeline_lint(cfg)
    head = (f"Personas and rules lint: {len(errs)} error(s)" if errs else "Personas and rules lint: pass") + (
        f"; {info['proposed']} agent-proposed persona assignment(s) to review; "
        f"{info['exempt']} run record(s) before {RUNS_STRICT_FROM} exempt")
    return errs, [head] + [f"  - ERROR {x}" for x in errs] + [f"  - warn {x}" for x in ws]


def status(cfg, wstate):
    """Short state of every journey, for session start: what's red, unchecked, stale or due a recheck."""
    errs, ws = [], []
    lint_target(cfg, wstate, errs, ws)
    lines = [f"Checked against Basecamp {cfg.get('target')} (target: in journeys.yaml)"] + [f"  - {x}" for x in errs + ws]
    now = date.today()
    for j in today(cfg):
        crit = " [launch-critical]" if j.get("launch_critical") else ""
        for o in journey_oses(j) or [None]:  # one line per OS for a journey that varies by OS
            name = j["id"] + (f" on {o}" if o else "")
            if unavailable(j, o):
                lines.append(f"{name} (Not available){crit}: {na_note(j, o)}")
                continue
            sts = [(s, view_status(s)) for x, _, s, _ in views(j) if x == o]
            w = min((x for _, x in sts), key=RANK.get)
            lines.append(f"{name} ({LABEL[w]}){crit}: " + ", ".join(f"{s['id']}={LABEL[x]}" for s, x in sts))
            flags = []
            for s, x in sts:
                why = []
                rc = recheck(s, cfg, wstate)
                if rc: why.append("recheck: " + ", ".join(rc[:2]) + " shipped since")
                if s.get("checked") and (now - date.fromisoformat(str(s["checked"])[:10])).days > STALE_DAYS:
                    why.append("stale")
                if x == "unknown": why.append("not run on this system" if s.get("not_run") else "never checked")
                if x == "red" and not s.get("asks"): why.append("red, no issue filed")
                if why: flags.append((s["id"], why))
            for only in ("never checked", "not run on this system"):
                if len(flags) > 1 and all(why == [only] for _, why in flags) and len(flags) == len(sts):
                    flags = [("all steps", [only])]
            nr = [sid for sid, why in flags if why == ["not run on this system"]]
            if len(nr) > 1:  # checks run on another system only: one line, not one per step
                flags = [f for f in flags if f[1] != ["not run on this system"]] + [(f"{len(nr)} steps", ["not run on this system"])]
            lines += [f"  - {sid}: " + "; ".join(why) for sid, why in flags]
    # Every friction or block check needs an ask mapped to it or a reason (README: Why a check isn't green).
    miss = [(f"{j['id']}#{s['id']}" + (f" on {o}" if o else ""), unexplained(v))
            for j in today(cfg) for o, s, v, _ in records(j)]
    miss = [(w, m) for w, m in miss if m]
    n = sum(len(m) for _, m in miss)
    lines.append(f"No issue or reason: {n} friction/block check(s) on {len(miss)} step(s)" if n
                 else "No issue or reason: none (every friction/block check has one)")
    lines += [f"  - {w}: " + ", ".join(f"{c} ({v})" for c, v in m) for w, m in miss]
    fit = [(f"{j['id']}#{s['id']}" + (f" on {o}" if o else ""), ask_fit(v, ISSUE_CACHE))
           for j in today(cfg) for o, s, v, _ in records(j)]
    fit = [(w, m) for w, m in fit if m]
    if fit:
        lines.append(f"Links that don't fit their step: {sum(len(m) for _, m in fit)}")
        lines += [f"  - {w}: " + "; ".join(m) for w, m in fit]
    fut = future(cfg)  # not built yet: a stage, no status
    if fut:
        lines.append(f"Future, not built yet ({len(fut)}): " + ", ".join(
            f"{j['id']} [{FUTURE_STAGES.get(j.get('stage'), j.get('stage'))}]" for j in fut))
    return "\n".join(lines)


def main():
    cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
    cf = HERE / "issues.json"
    cache = json.loads(cf.read_text()) if cf.exists() else {}
    if "--refresh" in sys.argv:
        cache = refresh_docs(cfg, refresh_states(cfg, cache))
        ISSUE_CACHE.clear(); ISSUE_CACHE.update(cache)
        cf.write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n")
    wstate = None
    if "--state" in sys.argv:
        wstate = json.loads(Path(sys.argv[sys.argv.index("--state") + 1]).read_text())
    if "--status" in sys.argv:
        print(status(cfg, wstate))
        errs, lines = pipeline_lines(cfg)
        print("\n".join(lines))
        sys.exit(1 if errs else 0)
    errors, warns = lint(cfg)
    lint_target(cfg, wstate, errors, warns)
    for x in warns: print("warn:", x, file=sys.stderr)
    for x in errors: print("ERROR:", x, file=sys.stderr)
    if errors and "--strict" in sys.argv:
        sys.exit(1)
    built = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    hist = load_history()
    if update_history(cfg, hist, datetime.now(timezone.utc).strftime("%Y-%m-%d")):
        (HERE / "history.json").write_text(json.dumps(hist, indent=1, sort_keys=True) + "\n")
    CLASSIC.mkdir(exist_ok=True)
    (CLASSIC / "index.html").write_text(render_index(cfg, cache, built))
    JOURNEY_NAMES.update({j["id"]: j["name"] for j in cfg["journeys"]})
    for j in today(cfg):  # future cards are listed on the index only
        (CLASSIC / f"{j['id']}.html").write_text(render_journey(j, cfg, cache, wstate, built, hist))
        print(f"{worst(j):8} classic/{j['id']}.html")
    for j in retired(cfg):  # kept as a record, with a banner
        (CLASSIC / f"{j['id']}.html").write_text(render_journey(j, cfg, cache, wstate, built, hist))
        print(f"retired  classic/{j['id']}.html")
    print("classic/index.html; run log.py, platforms.py, then board.py for the board")


if __name__ == "__main__":
    main()
