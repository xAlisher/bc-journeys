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
RANK = {"red": 0, "yellow": 1, "partial": 2, "unknown": 3, "green": 4}
LABEL = {"red": "Blocked", "yellow": "Friction", "partial": "Partly checked",
         "unknown": "Not checked", "green": "Works"}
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


def on_os(s, o):
    """The step as seen on one OS: the OS's own fields, falling back to the step's own."""
    if not o: return s
    v = {k: x for k, x in s.items() if k != "os"}
    v.update((s.get("os") or {}).get(o) or {})
    return v


def journey_oses(j):
    """The OSes a journey is checked on: every OS one of its steps names. Empty when it doesn't vary."""
    named = {o for s in j["steps"] for o in (s.get("os") or {})}
    return [o for o in OSES if o in named]


def views(j):
    """(os, step, step-as-seen-on-that-os, history key) for every step; os is None for a journey
    that doesn't vary by OS, so those keep their old keys."""
    for o in journey_oses(j) or [None]:
        for s in j["steps"]:
            yield o, s, on_os(s, o), f'{j["id"]}/{s["id"]}' + (f"/{o}" if o else "")


def step_status(checks):
    vals = [checks.get(c, "unchecked") for c in CHECKS]
    if "block" in vals: return "red"
    if "friction" in vals: return "yellow"
    if all(v == "pass" for v in vals): return "green"
    if "pass" in vals: return "partial"
    return "unknown"


def load_history():
    f = HERE / "history.json"
    return json.loads(f.read_text()) if f.exists() else {}


def update_history(cfg, hist, today):
    """Appends a dated entry whenever a step's status differs from its last recorded one.
    The date is the step's own check date when it has one, so the record says when it was
    observed, not when the page was rebuilt."""
    changed = False
    for j in cfg["journeys"]:
        for _, _, s, key in views(j):
            st = step_status(s["checks"])
            rows = hist.setdefault(key, [])
            if not rows or rows[-1]["status"] != st:
                rows.append({"date": str(s.get("checked") or today)[:10], "status": st,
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


def refresh_states(cfg, cache):
    urls = set()
    for j in cfg["journeys"]:
        for n in j.get("upstream", []):
            urls.add(f"{JOURNEYS_SITE}{n}")
        for _, _, s, _ in views(j):
            urls.update(a["url"] for a in s.get("asks") or [])
    urls.update(c["url"] for c in cfg.get("crosscutting", []))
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
.step:target{outline:2px solid var(--accent)}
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
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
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
    """`branches:` entries are {why, question, from, rejoin | end}; a bare string is just the why."""
    m = (j.get("branches") or {}).get(name) or {}
    return {"why": m} if isinstance(m, str) else m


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
                else:
                    end = f'<div class="node endbox">✕ {e(m.get("end") or "Stops here")}</div>'
                rest = run(steps[i + 1:])
                out.append(f'<div class="arrow">↓</div><div class="fork">'
                           f'<div class="diamond">{e(m.get("question") or name)}</div>'
                           f'<div class="paths"><div class="path yes"><div class="lbl">Yes ↓</div>{rest}</div>'
                           f'<div class="path no"><div class="lbl">No ↓ {e(name)}</div>{"".join(side)}'
                           f'<div class="arrow">↓</div>{end}</div></div></div>')
                return "".join(out)
        return "".join(out)

    return f'<div class="flow">{run(main)}</div>'


def worst(j, o=None, branch=None):
    """A journey is as good as its worst step on the main path: on one OS, or across all of them when
    o is None. A branch is judged on its own (branch=<name>) and shown next to the main path."""
    return min((step_status(v["checks"]) for x, s, v, _ in views(j)
                if (not o or x == o) and s.get("branch") == branch), key=RANK.get)


def strip(j, href="", o=None):
    """The main path, then each branch as its own indented strip with its own status."""
    out = [_strip([s for s in j["steps"] if not s.get("branch")], href, o)]
    for name, steps in branches(j).items():
        out.append(f'<div class="branch"><span class="branch-tag">↳ {e(name)}</span>{chip(worst(j, o, name))}'
                   f'{_strip(steps, href, o)}</div>')
    return "".join(out)


def _strip(steps, href="", o=None):
    out = []
    for s in steps:
        st = step_status(on_os(s, o)["checks"])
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
<tr><td><span class="chip unknown">Not checked</span></td><td>Nothing checked yet</td></tr></table>
<table class="small" style="margin-top:10px"><tr><th>Check</th><th>Passes when</th></tr>""" + "".join(
    f"<tr><td><b>{c}</b></td><td>{e(h)}</td></tr>" for c, h in CHECK_HELP.items()) + "</table>"


def render_step(s, cfg, cache, wstate, hist=None, jid="", oses=()):
    hist = hist or {}
    key = f"{jid}/{s['id']}"
    if oses:  # one pane per OS under the shared title; the switcher shows one at a time
        vs = [(o, on_os(s, o)) for o in oses]
        badge = '<span class="oss">' + "".join(f'<span class="osp os-{o}"><span class="os-tag">{OSES[o]}</span>'
                                               f'{chip(step_status(v["checks"]))}</span>' for o, v in vs) + "</span>"
        detail = "".join(f'<div class="osp os-{o}"><div class="os-tag">{OSES[o]}</div>'
                         f'{step_detail(v, cfg, cache, wstate, hist.get(key + "/" + o))}</div>' for o, v in vs)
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
    st = step_status(s["checks"])
    rows = rows or []
    stage = {x["id"]: x["name"] for x in cfg["stages"]}.get(s.get("stage"), s.get("stage"))
    checks = "".join(
        f'<div class="check c-{e(s["checks"].get(c, "unchecked"))}" title="{e(CHECK_HELP[c])}"><b>{c}</b>{e(s["checks"].get(c, "unchecked"))}</div>'
        for c in CHECKS)
    teams = "".join(f'<span class="team">{e(t)}</span>' for t in s.get("teams", []))
    checked = f'checked {e(s["checked"])}' + (f' on {e(s["version"])}' if s.get("version") else "") if s.get("checked") else "not checked yet"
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
    else:
        ask_html = '<div class="small muted">Nothing open.</div>'
    ev = s.get("evidence") or []
    up = lambda x: x if "://" in str(x) else f"../{x}"
    imgs = "".join(f'<a href="{e(up(x))}"><img src="{e(up(x))}" alt="evidence screenshot" loading="lazy"></a>'
                   for x in ev if str(x).endswith(".png"))
    links = " · ".join(f'<a href="{e(x)}">{e(short(x))}</a>' for x in ev if str(x).startswith("http"))
    return f"""<div class="meta"><span>{e(stage)}</span><span>{checked}</span>{since_html}<span>{teams}</span>{rc_html}</div>
<div class="checks">{checks}</div>
{notes_html(s.get('notes', ''))}
<div class="small"><b>What turns it green</b></div>{ask_html}
{f'<div class="small muted" style="margin-top:6px">Evidence: {links}</div>' if links else ''}
{f'<div class="ev">{imgs}</div>' if imgs else ''}
{hist_html}"""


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
        parts.append(render_step(s, cfg, cache, wstate, hist, j["id"], oses))
    steps = "".join(parts)
    crit = '<span class="chip red" style="margin-left:6px">launch-critical (proposed)</span>' if j.get("launch_critical") else ""
    if oses:  # per-OS status up top; the switcher drives the strip and every step below it
        status_html, strip_html, open_, close_ = os_chips(j, oses), os_strips(j, oses), \
            f'<div class="osj">{os_switcher(j["id"], oses)}', "</div>"
    else:
        status_html, strip_html, open_, close_ = chip(w), (flow(j) if branches(j) else strip(j)), "", ""
    body = f"""<div class="small"><a href="index.html">← All journeys</a> · <a href="../index.html#{e(j['id'])}">This journey on the board</a></div>
<h1>{e(j['name'])}</h1>
<div class="meta"><span>Persona: {e(j.get('persona', ''))}</span>{status_html}{crit}</div>
<p><b>Value:</b> {e(j.get('value', ''))}</p>
<p>{e(j.get('why', ''))}</p>
{open_}{strip_html}
<p class="small muted">Click a step to jump to it. Each step has its own link to share: this page + #step-id.</p>
<h2>Steps</h2>{steps}{close_}{up_html}
<p class="small muted" style="margin-top:40px">Built {built}. Source: <a href="https://github.com/xAlisher/bc-journeys">xAlisher/bc-journeys</a>.</p>"""
    return page(j["name"], body, j.get("why", ""), OS_CSS if oses else "")


def render_index(cfg, cache, built):
    rows = ""
    any_os = False
    for j in cfg["journeys"]:
        w = worst(j)
        oses = journey_oses(j)
        any_os = any_os or bool(oses)
        reds = len({s["id"] for _, s, v, _ in views(j) if step_status(v["checks"]) == "red"})  # on any OS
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
    body = f"""<div class="small"><a href="../index.html">← The journeys board</a> · Classic list view</div>
<h1>Basecamp journeys</h1>{INTRO}<p class="small"><a href="../platforms.html">Which official apps run on Linux, macOS and Windows</a></p><h2>Journeys</h2>{rows}{cc_html}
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


def lint(cfg):
    """Errors break grounding (a status nobody can trace); warnings are things to act on."""
    errors, warns = [], []
    today = date.today()
    journeys = {f"{x['id']}.html" for x in cfg["journeys"]}
    for j in cfg["journeys"]:
        # Every journey ends in something a person values; a path to nowhere isn't a journey.
        if not str(j.get("value", "")).strip():
            errors.append(f"{j['id']}: no value (what the person gets at the end)")
        for s in j["steps"]:
            lint_explained(f"{j['id']}#{s['id']}", s, errors, warns)
            for o, v in (s.get("os") or {}).items():
                if o not in OSES:
                    errors.append(f"{j['id']}#{s['id']}: unknown OS {o!r} (use {', '.join(OSES)})")
                for k in set(v or {}) - OS_FIELDS:
                    errors.append(f"{j['id']}#{s['id']}: {o}.{k} can't vary by OS (only {', '.join(sorted(OS_FIELDS))})")
                lint_explained(f"{j['id']}#{s['id']} on {o}", v or {}, errors, warns)
        for o, _, s, _ in views(j):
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
                age = (today - date.fromisoformat(str(s["checked"])[:10])).days
                if age > STALE_DAYS:
                    warns.append(f"{where}: checked {age} days ago")
    return errors, warns


def status(cfg, wstate):
    """Short state of every journey, for session start: what's red, unchecked, stale or due a recheck."""
    lines = []
    today = date.today()
    for j in cfg["journeys"]:
        crit = " [launch-critical]" if j.get("launch_critical") else ""
        for o in journey_oses(j) or [None]:  # one line per OS for a journey that varies by OS
            sts = [(s, step_status(s["checks"])) for x, _, s, _ in views(j) if x == o]
            w = min((x for _, x in sts), key=RANK.get)
            name = j["id"] + (f" on {o}" if o else "")
            lines.append(f"{name} ({LABEL[w]}){crit}: " + ", ".join(f"{s['id']}={LABEL[x]}" for s, x in sts))
            flags = []
            for s, x in sts:
                why = []
                rc = recheck(s, cfg, wstate)
                if rc: why.append("recheck: " + ", ".join(rc[:2]) + " shipped since")
                if s.get("checked") and (today - date.fromisoformat(str(s["checked"])[:10])).days > STALE_DAYS:
                    why.append("stale")
                if x == "unknown": why.append("never checked")
                if x == "red" and not s.get("asks"): why.append("red, no issue filed")
                if why: flags.append((s["id"], why))
            if o and len(flags) > 1 and all(why == ["never checked"] for _, why in flags) and len(flags) == len(sts):
                flags = [("all steps", ["never checked"])]
            lines += [f"  - {sid}: " + "; ".join(why) for sid, why in flags]
    # Every friction or block check needs an ask mapped to it or a reason (README: Why a check isn't green).
    miss = [(f"{j['id']}#{s['id']}" + (f" on {o}" if o else ""), unexplained(v))
            for j in cfg["journeys"] for o, s, v, _ in views(j)]
    miss = [(w, m) for w, m in miss if m]
    n = sum(len(m) for _, m in miss)
    lines.append(f"No issue or reason: {n} friction/block check(s) on {len(miss)} step(s)" if n
                 else "No issue or reason: none (every friction/block check has one)")
    lines += [f"  - {w}: " + ", ".join(f"{c} ({v})" for c, v in m) for w, m in miss]
    fit = [(f"{j['id']}#{s['id']}" + (f" on {o}" if o else ""), ask_fit(v, ISSUE_CACHE))
           for j in cfg["journeys"] for o, s, v, _ in views(j)]
    fit = [(w, m) for w, m in fit if m]
    if fit:
        lines.append(f"Links that don't fit their step: {sum(len(m) for _, m in fit)}")
        lines += [f"  - {w}: " + "; ".join(m) for w, m in fit]
    return "\n".join(lines)


def main():
    cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
    cf = HERE / "issues.json"
    cache = json.loads(cf.read_text()) if cf.exists() else {}
    if "--refresh" in sys.argv:
        cache = refresh_states(cfg, cache)
        cf.write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n")
    wstate = None
    if "--state" in sys.argv:
        wstate = json.loads(Path(sys.argv[sys.argv.index("--state") + 1]).read_text())
    if "--status" in sys.argv:
        print(status(cfg, wstate)); return
    errors, warns = lint(cfg)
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
    for j in cfg["journeys"]:
        (CLASSIC / f"{j['id']}.html").write_text(render_journey(j, cfg, cache, wstate, built, hist))
        print(f"{worst(j):8} classic/{j['id']}.html")
    print("classic/index.html; run log.py, platforms.py, then board.py for the board")


if __name__ == "__main__":
    main()
