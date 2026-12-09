#!/usr/bin/env python3
"""Build log.json: one feed of dated posts about the journeys, newest first.

    python3 log.py             # offline: GitHub dates from the local cache
    python3 log.py --refresh   # re-fetch issue/PR dates and release lists via `gh` first
    python3 log.py -v          # also list evidence files no step names

Run it after build.py, which updates history.json. Posts come from:

    status     history.json: every change of a step's status (per OS where the step varies)
    issue      the asks in journeys.yaml: filed/opened, then closed/merged (dates from GitHub)
    check      the evidence/ files a step (or one OS of it) names, plus the files matched by name below
    release    Basecamp releases since the journeys began, and catalog module releases tied to a re-check
    decision   decisions.yaml, kind decision (open: true = still to be decided, with its question)
    proposal   decisions.yaml, kind proposal

Future cards (group: future in journeys.yaml) are not built yet: they get no status, issue or check posts.

Post: {id, date, time, kind, title, body, scope: [{journey, step}], links: [{url, label}], media,
source, public_ok}, plus {open: true, question} on a decision that is still to be made. Bodies are plain text, at most 280 characters, with no em dashes. Everything is
public (public_ok is always true): write nothing here or in decisions.yaml that isn't. Posts name
no people: issue posts carry the issue's title and state, not its author.

The GitHub cache (log-gh.json) lives in the user's cache directory (.cache/bc-journeys under the
home directory), not in this repo. When GitHub can't be reached, --refresh keeps the cached entries
and the build carries on from them.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SITE = "https://xalisher.github.io/bc-journeys/"
CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "bc-journeys" / "log-gh.json"
CHECKS = ["findable", "installs", "works", "understandable", "documented", "leads-on"]
LABEL = {"red": "Blocked", "yellow": "Friction", "partial": "Partly checked", "unknown": "Not checked", "green": "Works"}
OSN = {"linux": "Linux", "macos": "macOS", "windows": "Windows"}
GH = "https://github.com/"

cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
hist = json.loads((HERE / "history.json").read_text())
JOURNEYS = {j["id"]: j for j in cfg["journeys"]}
# Future cards (group: future) are not built yet: no status, no checks, so no status, issue or check posts.
FUTURE = {j["id"] for j in cfg["journeys"] if j.get("group") == "future"}
TODAY = [j for j in cfg["journeys"] if j["id"] not in FUTURE]
STEPS = {(j["id"], s["id"]): s for j in cfg["journeys"] for s in j.get("steps") or []}
# Steps removed from journeys.yaml that still have history rows.
REMOVED_STEPS = {"get-basecamp": "Download and install Basecamp from the website"}


# ---- GitHub cache ------------------------------------------------------------------------------

def gh_api(path):
    try:
        out = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as x:
        return {"_error": str(x)[:300]}
    if out.returncode != 0:
        return {"_error": out.stderr.strip()[:300]}
    return json.loads(out.stdout)


def parse(url):
    """(owner/repo, kind, number) for an issue or PR URL, else None."""
    p = url.replace(GH, "").split("/")
    if url.startswith(GH) and len(p) >= 4 and p[2] in ("issues", "pull") and p[3].isdigit():
        return f"{p[0]}/{p[1]}", p[2], int(p[3])
    return None


def load_cache():
    try:
        return json.loads(CACHE.read_text())
    except (OSError, ValueError):
        return {"issues": {}, "releases": {}}


def save_cache(c):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_suffix(".tmp")
    tmp.write_text(json.dumps(c, indent=1, sort_keys=True) + "\n")
    tmp.replace(CACHE)


def fetch_issue(url):
    repo, _, n = parse(url)
    d = gh_api(f"repos/{repo}/issues/{n}")
    if "_error" in d:
        return d
    pr = d.get("pull_request") or None
    return {"repo": repo, "number": n, "kind": "pr" if pr else "issue", "title": d["title"], "state": d["state"],
            "author": d["user"]["login"], "created_at": d["created_at"], "closed_at": d.get("closed_at"),
            "merged_at": (pr or {}).get("merged_at"), "state_reason": d.get("state_reason")}


def fetch_releases(repo):
    d = gh_api(f"repos/{repo}/releases?per_page=40")
    if isinstance(d, dict):
        return d
    return [{"tag": r["tag_name"], "name": r.get("name") or r["tag_name"], "published_at": r["published_at"],
             "prerelease": r["prerelease"], "url": r["html_url"]} for r in d]


def refresh(cache):
    """Re-fetch every ask and release list; an entry that fails keeps its cached value."""
    failed = 0
    for url in sorted({a["url"] for *_, a in all_asks() if parse(a["url"])}):
        d = fetch_issue(url)
        if "_error" in d:
            failed += 1
            continue
        cache["issues"][url] = d
    for repo in ("logos-co/logos-basecamp", "logos-co/logos-modules-release"):
        d = fetch_releases(repo)
        if isinstance(d, dict):
            failed += 1
            continue
        cache["releases"][repo] = d
    if failed:
        print(f"log.py: {failed} GitHub fetch(es) failed; using cached data for those", file=sys.stderr)
    save_cache(cache)
    return cache


# ---- helpers -----------------------------------------------------------------------------------

def short(url):
    p = parse(url)
    return f"{p[0].split('/')[1]}#{p[2]}" if p else url


def clean(s):
    """Plain text: no em dashes, no markdown emphasis."""
    s = s.replace(" — ", ": ").replace("—", ", ").replace("**", "")
    return re.sub(r"\s+", " ", s).strip()


def on_os(s, o):
    """The step as seen on one OS: the OS's own fields, falling back to the step's own."""
    if not o:
        return s
    v = {k: x for k, x in s.items() if k != "os"}
    v.update((s.get("os") or {}).get(o) or {})
    return v


def all_asks():
    """(journey, step, os, ask) for every ask in the yaml, per OS where the step has its own."""
    for j in TODAY:
        for s in j["steps"]:
            for a in s.get("asks") or []:
                yield j["id"], s["id"], None, a
            for o, b in (s.get("os") or {}).items():
                for a in (b or {}).get("asks") or []:
                    yield j["id"], s["id"], o, a


def step_name(jid, sid):
    s = STEPS.get((jid, sid))
    return s["name"] if s else REMOVED_STEPS.get(sid, sid)


def step_link(jid, sid):
    return {"url": f"{SITE}{jid}.html" + (f"#{sid}" if sid else ""),
            "label": step_name(jid, sid) if sid else JOURNEYS[jid]["name"]}


def hhmm(ts):
    return ts[:10], ts[11:16]


def fit(prefix, title, suffix, limit=280):
    """prefix + "title" + suffix, shortening the title to keep the body within limit."""
    room = limit - len(prefix) - len(suffix) - 2
    t = clean(title).replace('"', "'")
    if len(t) > room:
        t = t[: room - 1].rstrip() + "…"
    return f'{prefix}"{t}"{suffix}'


# ---- status ------------------------------------------------------------------------------------

def failing(checks):
    blk = [c for c in CHECKS if checks.get(c) == "block"]
    fr = [c for c in CHECKS if checks.get(c) == "friction"]
    parts = []
    if blk:
        parts.append("Blocked on " + ", ".join(blk) + ".")
    if fr:
        parts.append("Friction on " + ", ".join(fr) + ".")
    return " ".join(parts)


def status_posts():
    posts = []
    for key, rows in hist.items():
        parts = key.split("/")
        jid, sid, o = parts[0], parts[1], (parts[2] if len(parts) > 2 else None)
        if jid not in JOURNEYS or jid in FUTURE:
            continue
        removed = (jid, sid) not in STEPS
        prev = "unknown"
        for i, r in enumerate(rows):
            if r["status"] == prev:
                continue
            name = step_name(jid, sid) + (f" ({OSN[o]})" if o else "")
            body = f"Status changed from {LABEL[prev]} to {LABEL[r['status']]}"
            body += f", checked against version {r['version']}." if r.get("version") else "."
            if i == len(rows) - 1 and not removed:
                f = failing(on_os(STEPS[(jid, sid)], o)["checks"])
                if f:
                    body += " " + f
            if removed:
                body += " This step later moved to the Install Basecamp journey."
            posts.append({
                "id": f"status-{key.replace('/', '-')}-{i}", "date": r["date"], "time": None, "kind": "status",
                "title": f"{name}: {LABEL[prev]} → {LABEL[r['status']]}", "body": body,
                "scope": [{"journey": jid, "step": None if removed else sid}],
                "links": [step_link(jid, None if removed else sid)], "media": [],
                "source": "history", "public_ok": True, "_seq": i,
            })
            prev = r["status"]
    return posts


# ---- issues ------------------------------------------------------------------------------------

def ask_scopes():
    sc = {}
    for jid, sid, _, a in all_asks():
        lst = sc.setdefault(a["url"], [])
        if {"journey": jid, "step": sid} not in lst:
            lst.append({"journey": jid, "step": sid})
    return sc


def issue_posts(cache):
    posts, missing = [], []
    for url, scope in ask_scopes().items():
        if not parse(url):
            missing.append(f"{url} (not an issue or PR: no filed date)")
            continue
        d = cache["issues"].get(url)
        if not d or "_error" in d:
            missing.append(f"{url} ({(d or {}).get('_error', 'not in cache')})")
            continue
        ref = short(url)
        is_pr = d["kind"] == "pr"
        state = "merged" if d.get("merged_at") else d["state"]
        date, t = hhmm(d["created_at"])
        if d["state"] == "open":
            now = "Still open."
        elif d.get("merged_at"):
            now = "Merged."
        else:
            now = "Closed" + (" as not planned." if d.get("state_reason") == "not_planned" else ".")
        posts.append({
            "id": f"issue-{ref.replace('#', '-')}-{'opened' if is_pr else 'filed'}", "date": date, "time": t,
            "kind": "issue", "title": f"{ref} {'opened' if is_pr else 'filed'}",
            "body": fit(f"{'PR opened' if is_pr else 'Filed'}: ", d["title"], f". {now}"),
            "scope": scope, "links": [{"url": url, "label": ref}], "media": [], "source": "github", "public_ok": True,
            "state": state,
        })
        end = d.get("merged_at") or d.get("closed_at")
        if end:
            verb = "merged" if d.get("merged_at") else "closed"
            date, t = hhmm(end)
            posts.append({
                "id": f"issue-{ref.replace('#', '-')}-{verb}", "date": date, "time": t, "kind": "issue",
                "title": f"{ref} {verb}",
                "body": fit(f"{verb.capitalize()}: ", d["title"],
                            f". {'Opened' if is_pr else 'Filed'} on {d['created_at'][:10]}."
                            + (" Not planned." if d.get("state_reason") == "not_planned" else "")),
                "scope": scope, "links": [{"url": url, "label": ref}], "media": [], "source": "github",
                "public_ok": True, "state": state,
            })
    return posts, missing


# ---- checks ------------------------------------------------------------------------------------
# Check posts: step re-checks with screenshots. Files come from each step's (and each OS's) own
# `evidence` field, plus files matched by name below. One post per (journey, step, os, date of the
# evidence folder). Bodies are written per re-check in CHECK_TEXT; one this table doesn't know gets
# the first sentence of the step's notes.
EVIDENCE_BY_NAME = {
    # file → (journey, step, os): named after the issue the step asks for
    "evidence/2026-12-08/basecamp-619-install-dialog-1000x650.png": ("j0-install-basecamp", "upgrade-apps", "linux"),
    "evidence/2026-12-09/pr624/pr624-1000x700-before-after.png": ("j0-install-basecamp", "upgrade-apps", "linux"),
}
CHECK_TEXT = {
    ("j1-first-chat", "first-message", None, "2026-12-01"):
        "Two clean Basecamp 0.4.0 profiles: Chat installed from the default catalog in 61 s, after an 'Install anyway' prompt on the official app. The first direct message arrived in under 30 s with an unread badge.",
    ("j1-first-chat", "keep-talking", None, "2026-12-01"):
        "After a restart the address and name survive, but old conversations become read-only under Previous sessions. The workaround is a new conversation with the same address; there is no Message again action.",
    ("j4-mine-bridge", "stake", None, "2026-12-01"):
        "Staking happens with no user action. The Node tab shows the stage track (Started, Online, Funded, Aged, Proposing, Earning) with Stake and Earned tiles.",
    ("j4-mine-bridge", "empowering", None, "2026-12-03"):
        "Rechecked on blockchain_ui 0.4.1 on a mining node upgraded from 0.4.0: Claim paid exactly the picked account. Still friction: the upgrade is unsigned and stops the node, and Ready to Claim means different things on two tabs.",
    ("j2-store-share", "upload-share", None, "2026-12-08"):
        "Upload is instant and shows the file's address. With the sharer directly reachable the download took under 5 s; with the sharer behind a home router it stayed at 'Looking for peers...' at 0 bytes.",
    ("j0-install-basecamp", "upgrade-apps", "linux", "2026-12-08"):
        "Updating an app on Basecamp 0.4.1: the install confirmation is taller than a 900 px window and doesn't scroll, so Install anyway is off-screen (logos-basecamp#619).",
    ("j0-install-basecamp", "upgrade-apps", "linux", "2026-12-09"):
        "Tested the fix in logos-basecamp#624 against the #619 case: the install dialog now scrolls and its buttons stay in view at 1000x700.",
    ("j0-install-basecamp", "first-launch", "linux", "2026-12-09"):
        "The 0.4.1 AppImage with a fresh profile opens on Welcome to Basecamp. Still friction: the install guide starts it from a terminal that has to stay open, and the glibc and FUSE needs show up only as errors.",
    ("j0-install-basecamp", "upgrade", "linux", "2026-12-09"):
        "0.4.0 to 0.4.1 on Linux: the new version opened the 0.4.0 profile straight to the home screen. Nothing in Basecamp said a new version was out, and neither the guide nor the release notes say how to upgrade.",
}
# A screenshot used by several steps on the same day becomes one post scoped to all of them.
CHECK_MERGE = {("j0-install-basecamp", "upgrade-data", "linux", "2026-12-09"): ("j0-install-basecamp", "upgrade", "linux", "2026-12-09")}
CHECK_LINKS = {
    ("j0-install-basecamp", "upgrade-apps", "linux", "2026-12-08"): [GH + "logos-co/logos-basecamp/issues/619"],
    ("j0-install-basecamp", "upgrade-apps", "linux", "2026-12-09"): [GH + "logos-co/logos-basecamp/pull/624"],
}


def evidence_files():
    return sorted(str(p.relative_to(HERE)) for p in (HERE / "evidence").rglob("*") if p.is_file())


def check_posts():
    groups, used = {}, set()

    def add(jid, sid, o, f):
        date = f.split("/")[1]
        k = CHECK_MERGE.get((jid, sid, o, date), (jid, sid, o, date))
        g = groups.setdefault(k, {"media": [], "scope": []})
        if f not in g["media"]:
            g["media"].append(f)
        sc = {"journey": jid, "step": sid}
        if sc not in g["scope"]:
            g["scope"].append(sc)
        used.add(f)

    for j in TODAY:
        for s in j["steps"]:
            for o, v in [(None, s)] + [(o, on_os(s, o)) for o in (s.get("os") or {})]:
                if o and "evidence" not in (s["os"][o] or {}):
                    continue  # inherited: counted on the step itself
                for f in v.get("evidence") or []:
                    if f.startswith("evidence/"):
                        add(j["id"], s["id"], o, f)
    for f, (jid, sid, o) in EVIDENCE_BY_NAME.items():
        if (HERE / f).is_file():
            add(jid, sid, o, f)

    posts = []
    for (jid, sid, o, date), g in groups.items():
        s = on_os(STEPS[(jid, sid)], o)
        body = CHECK_TEXT.get((jid, sid, o, date))
        if not body:
            notes = s.get("notes")
            notes = " ".join(notes) if isinstance(notes, list) else (notes or "")
            body = clean(notes).split(". ")[0][:270] + "."
        name = step_name(jid, sid) + (f" ({OSN[o]})" if o else "")
        links = [step_link(x["journey"], x["step"]) for x in g["scope"]]
        links += [{"url": u, "label": short(u)} for u in CHECK_LINKS.get((jid, sid, o, date), [])]
        posts.append({
            "id": f"check-{jid}-{sid}{'-' + o if o else ''}-{date}", "date": date, "time": None, "kind": "check",
            "title": f"Checked: {name}", "body": body, "scope": g["scope"], "links": links,
            "media": g["media"], "source": "yaml", "public_ok": True,
        })
    unmatched = [f for f in evidence_files() if f not in used]
    return posts, unmatched


# ---- releases ----------------------------------------------------------------------------------
# Basecamp: every final release since the journeys began, scoped to the steps checked against that
# version on or after its release day (yaml version + history rows). Catalog modules: only where a
# re-check is tied to the release.
JOURNEYS_START = "2026-11-28"
MODULE_RELEASES = [
    # (repo, tag, title, body, scope)
    ("logos-co/logos-modules-release", "blockchain_ui-v0.4.1", "Blockchain app 0.4.1 in the default catalog",
     "Blockchain app 0.4.1 reached the default catalog with the fix for the wrong PoW claim account (logos-basecamp#602). Earn test tokens was rechecked on it the next day.",
     [{"journey": "j4-mine-bridge", "step": "empowering"}]),
    ("logos-co/logos-modules-release", "delivery_module-v0.4.0", "Delivery 0.4.0 and the RLN modules in the default catalog",
     "Delivery 0.4.0 reached the default catalog with rln_module 0.20.0, so the messaging membership comes from the allocator with nothing funded. The membership step was rechecked on a clean profile the same day.",
     [{"journey": "j1-first-chat", "step": "rln-membership"}]),
]


def release_posts(cache):
    posts = []
    for r in cache["releases"].get("logos-co/logos-basecamp") or []:
        if r["prerelease"] or r["published_at"][:10] < JOURNEYS_START:
            continue
        tag, day = r["tag"], r["published_at"][:10]
        scope = []
        for j in TODAY:
            for o in [None] + [x for x in OSN if any(x in (s.get("os") or {}) for s in j["steps"])]:
                for s in j["steps"]:
                    key = f'{j["id"]}/{s["id"]}' + (f"/{o}" if o else "")
                    v = on_os(s, o)
                    hit = str(v.get("version")) == tag and str(v.get("checked") or "") >= day
                    hit |= any(h.get("version") == tag and h["date"] >= day for h in hist.get(key, []))
                    sc = {"journey": j["id"], "step": s["id"]}
                    if hit and sc not in scope:
                        scope.append(sc)
        names = []
        for sc in scope:
            n = JOURNEYS[sc["journey"]]["name"]
            if n not in names:
                names.append(n)
        body = f"Basecamp {tag} released. No step rechecked on it yet."
        if scope:  # name as many journeys as fit in 280 characters, then "and N more"
            head = f"Basecamp {tag} released. Steps checked on it since: {len(scope)}, in {len(names)} journeys: "
            for k in range(len(names), 0, -1):
                more = len(names) - k
                body = head + "; ".join(names[:k]) + (f"; and {more} more." if more else ".")
                if len(body) <= 280:
                    break
        date, t = hhmm(r["published_at"])
        posts.append({"id": f"release-logos-basecamp-{tag}", "date": date, "time": t, "kind": "release",
                      "title": f"Basecamp {tag} released", "body": body, "scope": scope,
                      "links": [{"url": r["url"], "label": f"logos-basecamp {tag}"}], "media": [],
                      "source": "github", "public_ok": True})
    for repo, tag, title, body, scope in MODULE_RELEASES:
        r = next((x for x in cache["releases"].get(repo) or [] if x["tag"] == tag), None)
        if not r:
            continue
        date, t = hhmm(r["published_at"])
        posts.append({"id": f"release-{repo.split('/')[1]}-{tag}", "date": date, "time": t, "kind": "release",
                      "title": title, "body": body, "scope": scope, "links": [{"url": r["url"], "label": tag}],
                      "media": [], "source": "github", "public_ok": True})
    return posts


# ---- decisions and proposals (decisions.yaml) --------------------------------------------------
FIELDS = {"id", "date", "kind", "title", "body", "scope", "links", "open", "question"}
OPTIONAL = {"links", "open", "question"}
QUESTION_MAX = 160  # one line: the choice itself


def decision_posts():
    entries = yaml.safe_load((HERE / "decisions.yaml").read_text()) or []
    posts = []
    for d in entries:
        extra = set(d) - FIELDS
        assert not extra, f"decisions.yaml {d.get('id')}: fields not allowed (public fields only): {sorted(extra)}"
        assert FIELDS - OPTIONAL <= set(d), f"decisions.yaml {d.get('id')}: missing {sorted(FIELDS - OPTIONAL - set(d))}"
        assert d.get("open", False) in (True, False), f"decisions.yaml {d['id']}: open is true or false"
        if d.get("open"):
            q = d.get("question")
            assert isinstance(q, str) and q.strip(), f"decisions.yaml {d['id']}: open needs a question (the choice itself)"
            assert len(q) <= QUESTION_MAX and "—" not in q, f"decisions.yaml {d['id']}: question: one line, at most {QUESTION_MAX} characters, no em dash"
        else:
            assert "question" not in d, f"decisions.yaml {d['id']}: a question goes with open: true"
        assert d["kind"] in ("decision", "proposal"), (d["id"], d["kind"])
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d["date"])), (d["id"], d["date"])
        for l in d.get("links") or []:
            assert set(l) == {"url", "label"} and l["url"].startswith("https://"), (d["id"], l)
        post = {"id": d["id"], "date": str(d["date"]), "time": None, "kind": d["kind"],
                "title": clean(d["title"]), "body": clean(d["body"]),
                "scope": [{"journey": s["journey"], "step": s.get("step")} for s in d["scope"]],
                "links": d.get("links") or [], "media": [],
                "source": "fork" if d["kind"] == "proposal" else "decisions", "public_ok": True}
        if d.get("open"):  # still to be decided: the Brief lists it under Waiting for a decision
            post.update(open=True, question=clean(d["question"]))
        posts.append(post)
    return posts


# ------------------------------------------------------------------------------------------------
def main():
    cache = load_cache()
    if "--refresh" in sys.argv:
        cache = refresh(cache)

    st = status_posts()
    iss, missing = issue_posts(cache)
    chk, unmatched = check_posts()
    rel = release_posts(cache)
    dec = decision_posts()
    posts = st + iss + chk + rel + dec
    for p in posts:
        assert len(p["body"]) <= 280, (p["id"], len(p["body"]))
        assert "—" not in p["body"] + p["title"], p["id"]
        for sc in p["scope"]:
            assert sc["journey"] in JOURNEYS and (sc["step"] is None or (sc["journey"], sc["step"]) in STEPS), (p["id"], sc)
    ids = [p["id"] for p in posts]
    assert len(ids) == len(set(ids)), "duplicate ids"
    order = {"release": 0, "status": 1, "check": 2, "issue": 3, "decision": 4, "proposal": 5}
    posts.sort(key=lambda p: (p["date"], p["time"] or "", -order[p["kind"]], p.get("_seq", 0)), reverse=True)
    for p in posts:
        p.pop("_seq", None)
    (HERE / "log.json").write_text(json.dumps(posts, indent=1, ensure_ascii=False) + "\n")

    kinds = {}
    for p in posts:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    print(f"log.json: {len(posts)} posts", kinds)
    for m in missing:
        print("  no issue post:", m, file=sys.stderr)
    if unmatched:
        print(f"  {len(unmatched)} evidence file(s) not matched to a step" + ("" if "-v" in sys.argv else " (-v lists them)"),
              file=sys.stderr)
        if "-v" in sys.argv:
            for f in unmatched:
                print("   ", f, file=sys.stderr)


if __name__ == "__main__":
    main()
