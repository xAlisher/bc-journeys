#!/usr/bin/env python3
"""Build the whiteboard (index.html) and the old per-journey links (j*.html) from this repo's data.

    python3 board.py

Run it last, after build.py (history.json, issues.json, classic/), log.py (log.json) and
platforms.py (platforms.json). It reads only this repo: journeys.yaml through build.py's helpers
(including each ask's `checks:` and each step's `reasons:`), issues.json, history.json, log.json and
platforms.json. board/template.html is the page; the data goes into it as JSON. Journeys checked today go
in `journeys`; future cards (group: future) in `future`, with their links' issue states; `systems` lists
the platform switcher (desktop systems, then systems with no Basecamp build yet).

Old links keep working: issues and posts point at <journey>.html#<step-id>. Each of those pages is
now a small one that sends the browser to index.html#<journey>/<step-id>, keeping the step. The
full list pages are in classic/ (built by build.py) and linked from the board's Views panel.
"""
import json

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
    out = {"stages": cfg.get("stages"), "components": cfg.get("components"), "crosscutting": cfg.get("crosscutting"),
           "checks": B.CHECKS, "labels": B.LABEL, "check_help": B.CHECK_HELP, "oses": B.OSES, "journeys": [],
           "systems": B.platforms(cfg), "future_stages": B.FUTURE_STAGES, "link_kinds": B.LINK_KINDS, "future": [],
           "tracks": cfg.get("tracks")}
    if plat:  # one line in the Views panel: apps with a build per system
        out["platforms"] = {"generatedAt": plat.get("generatedAt"), "summary": plat.get("summary") or []}
    for j in B.future(cfg):  # cards above the line: a stage, never a status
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
        jj["steps"] = []
        for s in j["steps"]:
            ss = {k: v for k, v in s.items() if k != "os"}
            ss["status"] = B.step_status(s["checks"])
            ss["asks"] = [ask(a, cache) for a in s.get("asks") or []]
            ss["reasons"] = s.get("reasons") or {}  # check -> one sentence: why it isn't green
            ss["docs"] = [{"url": u, "title": B.doc_title(u)} for u in B.docs_of(s)]  # "Docs: <page title>" in the sheet
            if s.get("os"):
                ss["os"] = {}
                for o, blk in s["os"].items():
                    b = dict(blk or {})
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
    return out


def redirect(j):
    """The old <journey>.html: sends the browser to the board, keeping #<step-id> as index.html#<journey>/<step-id>."""
    jid, name = j["id"], B.e(j["name"])
    to = f"index.html#{B.e(jid)}"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>{name}: Basecamp journeys</title>
<script>(function () {{ var h = location.hash.slice(1);
  location.replace("index.html" + location.search + "#" + {json.dumps(jid)} + (h ? "/" + h : "")); }})();</script>
<noscript><meta http-equiv="refresh" content="0; url={to}"></noscript>
</head><body style="font:15px/1.5 system-ui,sans-serif;margin:24px 16px">
<p>{name} is on the <a href="{to}">journeys board</a> now.
As a plain list: <a href="classic/{B.e(jid)}.html">classic view</a>.</p>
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
    page = head + blob(data(cfg, cache, B.load_history(), plat)) + mid + blob(log) + tail
    (HERE / "index.html").write_text(page)
    tj = B.today(cfg)
    for j in tj:  # future cards never had their own page, so they get no redirect
        (HERE / f"{j['id']}.html").write_text(redirect(j))
    print(f"index.html {len(page)} bytes; {len(tj)} journey links redirect to it; {len(B.future(cfg))} future cards")


if __name__ == "__main__":
    main()
