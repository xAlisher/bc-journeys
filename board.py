#!/usr/bin/env python3
"""Build the whiteboard (index.html) and the old per-journey links (j*.html) from this repo's data.

    python3 board.py

Run it last, after build.py (history.json, issues.json, classic/), log.py (log.json) and
platforms.py (platforms.json). It reads only this repo: journeys.yaml through build.py's helpers
(including each ask's `checks:` and each step's `reasons:`), issues.json, history.json, log.json and
platforms.json. board/template.html is the page; the data goes into it as JSON. Journeys checked today go
in `journeys`; future cards (group: future) in `future`, with their links' issue states; `systems` lists
the platform switcher (desktop systems, then systems with no Basecamp build yet).
`rc` lists the release candidates found in run records (runs/<date>/rc-<journey>-<os>.yaml), read by
build.py's rc_views: the board's RC view (index.html?v=<version>) shows them; journeys.yaml is untouched.

The Brief (index.html#brief, and brief.html for a clean link) is one screen for leadership, worked out
here as `brief` in the data: launch readiness per platform, the weekly share of launch-critical steps that
pass, the fixes mapped to the most failing launch-critical checks, what changed this week, what is
waiting for a decision (decisions.yaml entries with open: true, through log.json) and the future cards
by stage. It names repos and issues, never teams or owners.

Old links keep working: issues and posts point at <journey>.html#<step-id>. Each of those pages is
now a small one that sends the browser to index.html#<journey>/<step-id>, keeping the step. The
full list pages are in classic/ (built by build.py) and linked from the board's Views panel.
"""
import json
from datetime import date, timedelta

import yaml

import build as B

HERE = B.HERE
TEMPLATE = HERE / "board" / "template.html"
SLOTS = ("/*__DATA__*/null", "/*__LOG__*/[]")


def blob(x):
    """JSON that is safe inside a <script> element: no '<' can close it or open a comment."""
    return json.dumps(x, separators=(",", ":"), default=str).replace("<", "\\u003c")


def ask(a, cache):
    """An ask as the board needs it. `checks`: the checks it would turn green, from journeys.yaml
    (an ask without `checks`, or with `checks: []`, goes to the step sheet's Other block)."""
    k = B.issue_key(a["url"])
    return {"url": a["url"], "label": a.get("label"), "key": k, "state": cache.get(k) if k else None,
            "checks": a.get("checks")}


def data(cfg, cache, hist, plat):
    # The board names repos and issues, never teams or owners.
    out = {"stages": cfg.get("stages"), "components": cfg.get("components"),
           "crosscutting": [{k: v for k, v in c.items() if k != "teams"} for c in cfg.get("crosscutting") or []],
           "checks": B.CHECKS, "labels": B.LABEL, "check_help": B.CHECK_HELP, "oses": B.OSES, "journeys": [],
           "systems": B.platforms(cfg), "future_stages": B.FUTURE_STAGES, "link_kinds": B.LINK_KINDS, "future": [],
           "tracks": cfg.get("tracks"), "target": str(cfg["target"]) if cfg.get("target") else None}
    if plat:  # one line in the Views panel: apps with a build per system
        out["platforms"] = {"generatedAt": plat.get("generatedAt"), "summary": plat.get("summary") or []}
    for j in B.future(cfg):  # cards below the line: a stage, never a status
        jj = {k: v for k, v in j.items() if k not in ("steps", "links", "help")}
        jj["links"] = [dict(x, **ask(x, cache)) for x in j.get("links") or []]
        jj["help"] = [dict(x, **ask(x, cache)) for x in j.get("help") or []]
        jj["steps"] = [{"id": s["id"], "name": s["name"]} for s in j.get("steps") or []]
        out["future"].append(jj)
    for j in B.today(cfg):
        oses = B.journey_oses(j)
        jj = {k: v for k, v in j.items() if k != "steps"}
        jj["oses"] = list(oses)
        jj["status"] = B.worst(j) if not oses else {o: B.worst(j, o) for o in oses}
        na = {o: {"note": B.na_note(j, o), "apps": B.unavailable(j, o)} for o in oses if B.unavailable(j, o)}
        if na:  # an app it needs has no build there (platforms.json): "Not available on <system>"
            jj["na"] = na
        jj["steps"] = []
        for s in j["steps"]:
            ss = {k: v for k, v in s.items() if k not in ("os", "teams")}
            ss["status"] = B.step_status(s["checks"])
            ss["asks"] = [ask(a, cache) for a in s.get("asks") or []]
            ss["reasons"] = s.get("reasons") or {}  # check -> one sentence: why it isn't green
            ss["docs"] = [{"url": u, "title": B.doc_title(u)} for u in B.docs_of(s)]  # "Docs: <page title>" in the sheet
            if oses:
                ss["os"] = {}
                for o in oses:
                    v = B.on_os(s, o, j)
                    if v.get("na") or v.get("not_run"):  # nothing was run here: the sheet says why
                        ss["os"][o] = {k: v[k] for k in ("checks", "checked", "version", "evidence", "asks", "reasons", "notes")}
                        ss["os"][o].update(status=B.view_status(v), na=bool(v.get("na")), not_run=bool(v.get("not_run")))
                        continue
                    if o not in (s.get("os") or {}):
                        continue  # the step's own record stands for this system
                    b = dict(s["os"][o] or {})
                    b["status"] = B.step_status(b.get("checks") or s["checks"])
                    # asks and reasons only when the OS sets its own; otherwise the step's apply (build.py's on_os)
                    if "asks" in b:
                        b["asks"] = [ask(a, cache) for a in b["asks"] or []]
                    if "reasons" in b:
                        b["reasons"] = b["reasons"] or {}
                    ss["os"][o] = b
            ss["history"] = hist.get(f'{j["id"]}/{s["id"]}')
            jj["steps"].append(ss)
        out["journeys"].append(jj)
    # Release candidates: their run records laid over the released grades (build.py rc_views), for the
    # title's version switch (?v=<version>). The released grades above stay as they are.
    out["rc"] = B.rc_views(cfg)
    # Retired: off the board and out of every count; listed once at the bottom, with why.
    out["retired"] = [{"id": j["id"], "name": j["name"], **(j.get("retired") or {})} for j in B.retired(cfg)]
    return out


# ---- the Brief (index.html#brief) -------------------------------------------------------------
# One screen for leadership, read in a minute. Everything is worked out here from the same data as the
# board; the template only lays it out. A "step check" is one step on one system: it passes when all six
# checks pass there. Journeys that aren't split by system were checked once, for all three desktops.

WEEK = 7
MAX_CHANGED = 7
REPO_SHORT = {"execution-zone": "LEZ", "execution-zone-wallet-ui": "LEZ wallet", "execution-zone-module": "LEZ module"}


def ref(key):
    """logos-co/logos-basecamp#319 -> basecamp#319: the board's short name for an issue or PR."""
    repo, n = key.split("#")
    r = repo.split("/")[1]
    r = r[len("logos-"):] if r.startswith("logos-") else r
    return f"{REPO_SHORT.get(r, r)}#{n}"


def ask_state(key, cache):
    """open / merged / closed, and whether it is a PR, from issues.json."""
    c = cache.get(key) or {}
    return c.get("state") or "open", c.get("kind") or "issue"


def first_block(v):
    """The check a step view fails worst, and the sentence that says why (its reason)."""
    for want in ("block", "friction"):
        for c in B.CHECKS:
            if v["checks"].get(c) == want and (v.get("reasons") or {}).get(c):
                return c, v["reasons"][c]
    return None, ""


def systems_label(oses, desk):
    """Linux, macOS ... for a subset of the desktop systems; "" when it is all of them (or not split)."""
    if not oses or None in oses or set(oses) >= set(desk):
        return ""
    return ", ".join(B.OSES[o] for o in desk if o in oses)


def ran_on(j, s, o):
    """The systems one record stands for: its OS, or where the step's own checks were run."""
    return [o] if o else B.checked_on(j, s)


def where_it_breaks(j, desk):
    """One line: the first blocked step on the main path (with the systems it is blocked on), else a
    blocked side path, else the first step with friction. Its reason says what a person hits."""
    oses = B.journey_oses(j) or [None]
    views = [(o, s, B.on_os(s, o, j)) for s in j["steps"] for o in oses]

    def first(want, branch):
        for s in j["steps"]:
            if bool(s.get("branch")) != branch:
                continue
            hit = [(o, v) for o, ss, v in views if ss is s and B.view_status(v) == want]
            if hit:
                return s, [o for o, _ in hit], hit[0][1]
        return None

    for want, branch in (("red", False), ("red", True), ("yellow", False)):
        f = first(want, branch)
        if not f:
            continue
        s, on, v = f
        on = [x for o in on for x in ran_on(j, s, o)]
        _, why = first_block(v)
        where = systems_label(on, desk)
        if want == "red" and not branch:  # the cells say on which systems
            head = f"Blocked at {s['name']}."
        elif want == "red":
            head = f"{s['branch']}: blocked" + (f" on {where}" if where else "") + "."
        else:
            head = f"Friction from {s['name']}."
        return {"text": head + (f" {why}" if why else ""), "step": s["id"]}
    return {"text": "Works end to end.", "step": None}


def lc_views(cfg, runs=False):
    """(journey, os, step, step-as-seen-there, history key) for every step of the launch-critical journeys:
    as shown on each system, or (runs=True) only the records of runs that happened, one per history key."""
    for j in B.today(cfg):
        if j.get("launch_critical"):
            for o, s, v, key in (B.records(j) if runs else B.views(j)):
                yield j, o, s, v, key


def status_at(rows, day):
    """A step's status at the end of a day, from its history rows (unknown before its first row)."""
    st = "unknown"
    for r in rows or []:
        if r["date"] <= day:
            st = r["status"]
    return st


def trend(cfg, hist, today):
    """Per week (seven days ending today, then a week earlier, ...): the state of every launch-critical step on
    every system where it's available, at the week's last day. Every week is counted against today's set, so
    the total never shifts between points; a step keeps its last result until it is checked again, and a step
    never checked counts as Not checked. `on_target` counts the checked ones whose last check was on the target."""
    cells = [(v, key) for _, _, _, v, key in lc_views(cfg) if not v.get("na")]
    keys = [k for v, k in cells if not v.get("not_run")]
    days = [r["date"][:10] for k in keys for r in hist.get(k) or [] if r["status"] != "unknown"]
    if not days:
        return {"points": [], "since": None, "total": len(cells)}
    target, name = str(cfg.get("target") or ""), {"green": "works", "yellow": "friction", "red": "blocked", "partial": "partial"}
    start, pts, end = min(days), [], today
    while end.isoformat() >= start and len(pts) < 12:
        d = end.isoformat()
        c = {"works": 0, "friction": 0, "blocked": 0, "partial": 0, "unchecked": 0, "on_target": 0}
        for v, k in cells:
            rows = [] if v.get("not_run") else [r for r in hist.get(k) or [] if r["date"][:10] <= d]
            st = rows[-1]["status"] if rows else "unknown"
            c[name.get(st, "unchecked")] += 1
            if st in name and target and str(rows[-1].get("version") or "") == target:
                c["on_target"] += 1
        pts.append(dict(end=d, total=len(cells), **c))
        end -= timedelta(days=WEEK)
    return {"points": pts[::-1], "since": start, "total": len(cells)}


def checks_run(cfg, today):
    """Step checks run in the last seven days (a step's last run on each system), all and launch-critical."""
    lo = (today - timedelta(days=WEEK - 1)).isoformat()
    n = lc = 0
    for j in B.today(cfg):
        for _, _, v, _ in B.records(j):
            c = str(v.get("checked") or "")[:10]
            if lo <= c <= today.isoformat():
                n += 1
                lc += bool(j.get("launch_critical"))
    return {"all": n, "launch_critical": lc, "from": lo}


def top_fixes(cfg, cache, desk, n=5):
    """Issues and PRs ranked by the failing checks on launch-critical journeys they are mapped to (each
    ask's `checks:`), blocks first on a tie. Closed or merged ones count while their checks still fail."""
    acc = {}
    for j, o, s, v, _ in lc_views(cfg):
        for a in v.get("asks") or []:
            k = B.issue_key(a["url"])
            hit = [c for c in a.get("checks") or [] if v["checks"].get(c) in ("friction", "block")]
            if not k or not hit:
                continue
            x = acc.setdefault(k, {"key": k, "url": a["url"], "label": a.get("label") or "", "checks": 0, "blocks": 0,
                                   "oses": set(), "steps": [], "journeys": []})
            x["checks"] += len(hit)
            x["blocks"] += sum(v["checks"][c] == "block" for c in hit)
            x["oses"].add(o)
            if (j["id"], s["id"]) not in x["steps"]:
                x["steps"].append((j["id"], s["id"]))
            if j["name"] not in x["journeys"]:
                x["journeys"].append(j["name"])
    out = []
    for x in sorted(acc.values(), key=lambda x: (-x["checks"], -x["blocks"], x["key"]))[:n]:
        st, kind = ask_state(x["key"], cache)
        out.append({"ref": ref(x["key"]), "url": x["url"], "label": x["label"], "checks": x["checks"], "blocks": x["blocks"],
                    "state": st, "kind": kind, "on": systems_label(x["oses"], desk), "journeys": x["journeys"],
                    "steps": len(x["steps"]), "hash": "/".join(x["steps"][0])})
    return out


def changed(cfg, hist, log, today):
    """What changed in the last seven days, at most MAX_CHANGED lines, newest first. Status lines come
    from history.json (the source of log.json's status posts): a step's first checks on a day are summed
    up per journey; a change from one checked status to another gets its own line. Merges and closures,
    decisions made and releases come from log.json. When there is more, the lines that matter most for
    launch are kept: releases and changes on launch-critical journeys first."""
    lo, hi = (today - timedelta(days=WEEK - 1)).isoformat(), today.isoformat()
    lcids = {j["id"] for j in B.today(cfg) if j.get("launch_critical")}
    items = []
    for j in B.today(cfg):
        lc = j["id"] in lcids
        firsts = {}
        for o, s, v, key in B.records(j):
            rows = hist.get(key) or []
            on = systems_label(ran_on(j, s, o), list(B.OSES))
            for day in sorted({r["date"] for r in rows if lo <= r["date"] <= hi}):
                before = status_at([r for r in rows if r["date"] < day], day)
                after = status_at(rows, day)
                if before == after:
                    continue
                if before == "unknown":
                    f = firsts.setdefault(day, {"n": {}, "oses": set(), "step": s["id"]})
                    f["n"][after] = f["n"].get(after, 0) + 1
                    f["oses"].update(ran_on(j, s, o))
                    continue
                better = B.RANK[after] > B.RANK[before]
                items.append({"date": day, "kind": "status", "score": 5 if lc else 3, "journey": j["name"],
                              "text": f"{s['name']}{' (' + on + ')' if on else ''}: {B.LABEL[before]} → {B.LABEL[after]}",
                              "tone": "green" if better else "red", "hash": f"{j['id']}/{s['id']}"})
        for day, f in firsts.items():
            total = sum(f["n"].values())
            parts = [f"{f['n'][st]} {w}" for st, w in (("red", "blocked"), ("yellow", "with friction"),
                     ("partial", "partly checked"), ("green", "work")) if f["n"].get(st)]
            where = ", ".join(B.OSES[o] for o in B.OSES if o in f["oses"])
            items.append({"date": day, "kind": "check", "score": (4 if total > 2 else 3) if lc else 2, "journey": j["name"],
                          "text": f"First checks{' on ' + where if where else ''}: {total} step{'s' if total > 1 else ''}, " + ", ".join(parts),
                          "tone": "red" if f["n"].get("red") else "yellow" if f["n"].get("yellow") else "green",
                          "hash": j["id"] if total > 1 else f"{j['id']}/{f['step']}"})
    ends = {}
    for p in log:
        if not lo <= p["date"] <= hi:
            continue
        lc = any(sc["journey"] in lcids for sc in p.get("scope") or [])
        if p["kind"] == "issue" and p["id"].endswith(("-merged", "-closed")):
            u = p["links"][0]["url"]
            e = ends.setdefault(p["date"], {"merged": [], "closed": [], "lc": False, "urls": []})
            e["merged" if p["id"].endswith("-merged") else "closed"].append(ref(B.issue_key(u)))
            e["urls"].append(u)
            e["lc"] |= lc
        elif p["kind"] == "release":
            items.append({"date": p["date"], "kind": "release", "score": 6, "journey": "", "text": p["title"],
                          "tone": "", "url": p["links"][0]["url"] if p.get("links") else None})
        elif p["kind"] == "decision" and not p.get("open"):
            items.append({"date": p["date"], "kind": "decision", "score": 2 if lc else 1, "journey": "",
                          "text": "Decided: " + p["title"], "tone": "", "hash": "log"})
    for day, e in ends.items():  # one line a day: "Merged a, b; closed c"
        txt = "; ".join(f"{w} " + ", ".join(e[w]) for w in ("merged", "closed") if e[w])
        one = len(e["urls"]) == 1
        items.append({"date": day, "kind": "issue", "score": 4 if e["lc"] else 2, "journey": "",
                      "text": txt[0].upper() + txt[1:], "tone": "", "url": e["urls"][0] if one else None,
                      "hash": None if one else "log"})
    keep = sorted(items, key=lambda x: (x["score"], x["date"]), reverse=True)[:MAX_CHANGED]
    keep.sort(key=lambda x: (x["date"], x["score"]), reverse=True)
    return {"items": keep, "more": len(items) - len(keep), "from": lo}


def waiting(log):
    """Decisions still to be made (decisions.yaml open: true), longest waiting first."""
    out = []
    for p in log:
        if p.get("open") and p.get("question"):
            js = []
            for sc in p.get("scope") or []:
                if sc["journey"] not in js:
                    js.append(sc["journey"])
            out.append({"question": p["question"], "since": p["date"], "journeys": js,
                        "links": [{"url": l["url"], "ref": ref(B.issue_key(l["url"])) if B.issue_key(l["url"]) else l["label"]}
                                  for l in p.get("links") or []]})
    return sorted(out, key=lambda w: w["since"])


def brief(cfg, cache, hist, log, today):
    desk = list(B.OSES)
    rows = []
    for j in B.today(cfg):
        if not j.get("launch_critical"):
            continue
        oses = B.journey_oses(j)
        cells = {o: B.worst(j, o) for o in oses} if oses else {o: B.worst(j) for o in desk}
        rows.append({"id": j["id"], "name": j["name"], "split": bool(oses), "cells": cells,
                     "na": {o: B.na_note(j, o) for o in desk if B.unavailable(j, o)},
                     "line": where_it_breaks(j, desk)})
    fut = {}
    for c in B.future(cfg):
        fut.setdefault(c["stage"], []).append({"id": c["id"], "name": c["name"]})
    return {"today": today.isoformat(), "grid": rows, "trend": trend(cfg, hist, today), "run": checks_run(cfg, today),
            "fixes": top_fixes(cfg, cache, desk), "changed": changed(cfg, hist, log, today), "waiting": waiting(log),
            "direction": [{"stage": k, "name": v, "cards": fut.get(k, [])} for k, v in B.FUTURE_STAGES.items()]}


BRIEF_PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>Brief: Basecamp journeys</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22%3E%3Ctext y=%22.9em%22 font-size=%2290%22%3E%E2%9B%BA%3C/text%3E%3C/svg%3E">
<script>location.replace("index.html" + location.search + "#brief");</script>
<noscript><meta http-equiv="refresh" content="0; url=index.html#brief"></noscript>
</head><body style="font:15px/1.5 system-ui,sans-serif;margin:24px 16px">
<p>The Brief is on the <a href="index.html#brief">journeys site</a>.</p>
</body></html>
"""


def redirect(j):
    """The old <journey>.html: sends the browser to the board, keeping #<step-id> as index.html#<journey>/<step-id>."""
    jid, name = j["id"], B.e(j["name"])
    to = f"index.html#{B.e(jid)}"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>{name}: Basecamp journeys</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22%3E%3Ctext y=%22.9em%22 font-size=%2290%22%3E%E2%9B%BA%3C/text%3E%3C/svg%3E">
<script>(function () {{ var h = location.hash.slice(1);
  location.replace("index.html" + location.search + "#" + {json.dumps(jid)} + (h ? "/" + h : "")); }})();</script>
<noscript><meta http-equiv="refresh" content="0; url={to}"></noscript>
</head><body style="font:15px/1.5 system-ui,sans-serif;margin:24px 16px">
<p>{name} is on the <a href="{to}">journeys board</a> now.
As a plain list: <a href="classic/{B.e(jid)}.html">classic view</a>.</p>
</body></html>
"""


def retired_page(j):
    """The old <journey>.html of a retired journey: it is off the board, so say so instead of redirecting."""
    name = B.e(j["name"])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>{name} (retired): Basecamp journeys</title></head><body style="font:15px/1.5 system-ui,sans-serif;margin:24px 16px;max-width:720px">
<h1>{name}</h1><p>{B.retired_note(j)}</p>
<p>The record of its checks is kept: <a href="classic/{B.e(j["id"])}.html">classic view</a>. Back to the <a href="index.html">journeys board</a>.</p>
</body></html>
"""


def main():
    cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
    cache = json.loads((HERE / "issues.json").read_text())
    log = [p for p in json.loads((HERE / "log.json").read_text()) if p.get("public_ok") is True]
    pf = HERE / "platforms.json"
    plat = json.loads(pf.read_text()) if pf.exists() else None
    tpl = TEMPLATE.read_text()
    if any(tpl.count(s) != 1 for s in SLOTS) or tpl.index(SLOTS[0]) > tpl.index(SLOTS[1]):
        raise SystemExit(f"board.py: {TEMPLATE.name} needs exactly one {' and one '.join(SLOTS)}, in that order")
    head, rest = tpl.split(SLOTS[0])
    mid, tail = rest.split(SLOTS[1])  # in that order, so the data can't be mistaken for a slot
    hist = B.load_history()
    d = data(cfg, cache, hist, plat)
    d["brief"] = brief(cfg, cache, hist, log, date.today())
    page = head + blob(d) + mid + blob(log) + tail
    (HERE / "index.html").write_text(page)
    tj = B.today(cfg)
    for j in tj:  # future cards never had their own page, so they get no redirect
        (HERE / f"{j['id']}.html").write_text(redirect(j))
    for j in B.retired(cfg):
        (HERE / f"{j['id']}.html").write_text(retired_page(j))
    (HERE / "brief.html").write_text(BRIEF_PAGE)  # a clean link to the Brief
    print(f"index.html {len(page)} bytes; {len(tj)} journey links redirect to it; {len(B.future(cfg))} future cards")
    import coverage  # the matrix page reads the same data, so it is rebuilt with the board
    coverage.main()
    import personas  # who each journey is for, by lifecycle stage
    personas.main()


if __name__ == "__main__":
    main()
