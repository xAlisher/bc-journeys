#!/usr/bin/env python3
"""Coverage matrix: coverage.html, a bird's-eye view of every step of every journey on every desktop system.

One row per journey, one square per step on Linux, macOS and Windows, coloured by status. A square links to
that step on the board with the system selected. A step last checked on an older Basecamp than the target
is drawn faded. Side-path steps sit after a small gap.

A release candidate found in run records (build.py rc_views) gets its own matrix, coverage.html?v=<version>:
a step run on it shows its result there, any other keeps the released colour, faded; a changed grade is
marked (up: fixed, down: regressed). Both matrices are in the page; a small script shows the one in the URL.

  python3 coverage.py
"""
import datetime, html, json
from pathlib import Path

import yaml

import build as B

HERE = Path(__file__).resolve().parent
DESK = [("linux", "Linux"), ("macos", "macOS"), ("windows", "Windows")]
WORD = {"green": "Works", "yellow": "Friction", "red": "Blocked", "partial": "Partly checked",
        "unknown": "Not checked", "behind": "Not checked, after a Blocked step", "na": "Not available"}
e = html.escape


def cells(j, o, target):
    out, blocked_by = [], None  # the first main-path step on o that is Blocked
    for s in j["steps"]:
        v = B.on_os(s, o, j) if B.journey_oses(j) else s  # one record stands for all three systems
        st = B.view_status(v)
        ver = str(v.get("version") or "")
        stale = st not in ("unknown", "na") and target and ver and ver != target
        behind = blocked_by if st == "unknown" and blocked_by else None
        if st == "red" and not s.get("branch") and not blocked_by:
            blocked_by = s.get("name") or s["id"]
        out.append({"id": s["id"], "name": s.get("name") or s["id"], "branch": bool(s.get("branch")),
                    "st": "behind" if behind else st, "behind": behind, "ver": ver, "stale": bool(stale),
                    "checked": str(v.get("checked") or "")[:16].replace("T", " "),
                    "ck": "".join({"pass": "p", "friction": "f", "block": "b"}.get((v.get("checks") or {}).get(c), "u") for c in B.CHECKS)})
    return out


def rc_cells(j, o, target, rc):
    """cells() on a release candidate: the step's result where it ran there, else the released one, faded."""
    out = []
    for c in cells(j, o, target):
        r = rc["cells"].get(f'{j["id"]}/{c["id"]}/{o}')
        c = dict(c, stale=False, rcv=rc["v"])
        if r and r["k"] == "ran":
            c.update(st=r["st"], ran=True, mark=r.get("mark"), checked=r["checked"][:16].replace("T", " "), ver=r.get("round") if rc["v"].startswith("apps-") else rc["v"], behind=None)
            if r.get("mark"):
                c["was"] = WORD[r["rel"]]
        else:
            c.update(ran=False, why={"ungraded": "ran there, no grade recorded"}.get(r["k"] if r else "", "not run there"))
        out.append(c)
    return out


def square(j, o, c):
    tip = f'{c["name"]}: {WORD[c["st"]]}' + (f' (an earlier step is Blocked: {c["behind"]})' if c.get("behind") else "")
    if c.get("rcv") and not c.get("ran"):
        tip = f'{c["name"]}: {c["why"]} on {c["rcv"]}; {WORD[c["st"]]} on the release'
    elif c["checked"]:
        tip += f' · checked {c["checked"]}' + (f' on {c["ver"]}' if c["ver"] else "")
    if c.get("mark"):
        tip += f' · {"fixed" if c["mark"] == "up" else "regressed"}: {c["was"]} on the release'
    href = f'index.html?os={o}' + (f'&v={c["rcv"]}' if c.get("rcv") else "") + f'#{j["id"]}/{c["id"]}'
    cls = (f'sq s-{c["st"]}' + (" stale" if c["stale"] else "") + (" br" if c["branch"] else "")
           + (" rcf" if c.get("rcv") and not c.get("ran") else "") + (f' m-{c["mark"]}' if c.get("mark") else ""))
    ck = "" if c.get("rcv") or c["st"] == "na" else f' data-c="{c.get("ck", "")}" data-st="{c["st"]}"'
    return f'<a class="{cls}" href="{e(href)}" title="{e(tip)}" aria-label="{e(tip)}"{ck}></a>'


LC_WEIGHT = 3  # a launch-critical journey's steps count three times in the ranking


def tag(url):
    """core, ui or docs, read from the repository name. An issue that needs both says so in its title; the
    tag is only a first sort."""
    k = B.issue_key(url) or ""
    repo = k.split("#")[0].split("/")[-1] if k else ""
    if not repo:
        return "docs" if "docs.logos.co" in url else "other"
    if "docs" in repo:
        return "docs"
    if repo.endswith("-ui") or repo.endswith("_ui") or "-ui-" in repo or repo in ("logos-design-system",):
        return "ui"
    return "core"


def issue_rows(cfg, target, critical=False):
    """Per issue or PR cited on a step: the steps it is cited for as Blocked or Friction, and the unchecked
    steps that sit after a step it blocks (per system, as coverage.html counts squares)."""
    rows = {}
    for j in B.today(cfg):
        lc = bool(j.get("launch_critical"))
        if critical and not lc:
            continue
        for o, _ in DESK:
            cs = cells(j, o, target)
            first_red = next((c["id"] for c in cs if c["st"] == "red" and not c["branch"]), None)
            behind_n = sum(c["st"] == "behind" for c in cs)
            for s, c in zip(j["steps"], cs):
                if c["st"] in ("na", "unknown", "behind"):
                    continue
                v = B.on_os(s, o, j) if B.journey_oses(j) else s
                for a in v.get("asks") or []:
                    url = a.get("url") or ""
                    if "github.com" not in url:
                        continue
                    fixes = a.get("checks") or []
                    blk = [x for x in fixes if (v.get("checks") or {}).get(x) == "block"]
                    fr = [x for x in fixes if (v.get("checks") or {}).get(x) == "friction"]
                    if not blk and not fr:
                        continue
                    r = rows.setdefault(url, {"url": url, "label": a.get("label") or url, "blocked": [], "friction": [],
                                              "behind": 0, "score": 0, "lc": 0, "systems": set(), "journeys": set()})
                    ref = (j["id"], s["id"], o, s.get("name") or s["id"], j["name"])
                    w = LC_WEIGHT if lc else 1
                    r["systems"].add(o); r["journeys"].add(j["name"])
                    if blk:
                        r["blocked"].append(ref); r["score"] += 2 * w; r["lc"] += lc
                        if s["id"] == first_red:
                            r["behind"] += behind_n; r["score"] += behind_n * w
                    else:
                        r["friction"].append(ref); r["score"] += w; r["lc"] += lc
    out = sorted(rows.values(), key=lambda r: (-r["score"], -len(r["blocked"]), r["label"]))
    for r in out:
        st = (B.ISSUE_CACHE.get(B.issue_key(r["url"])) or {}).get("state", "")
        r["state"] = st
        r["tag"] = tag(r["url"])
    if critical:
        out = [r for r in out if r["tag"] != "docs"]
    return out


def issue_tbody(rows):
    sysn = dict(DESK)
    body = []
    for i, r in enumerate(rows, 1):
        k = B.issue_key(r["url"]) or r["url"]
        def lst(refs):
            return "".join(f'<li><a href="index.html?os={o}#{e(jid)}/{e(sid)}">{e(jn)}: {e(sn)}</a> <span class="os">{sysn[o]}</span></li>'
                           for jid, sid, o, sn, jn in refs)
        det = ""
        if r["blocked"] or r["friction"]:
            det = (f'<details><summary>steps</summary>'
                   + (f'<p>Blocked:</p><ul>{lst(r["blocked"])}</ul>' if r["blocked"] else "")
                   + (f'<p>Friction:</p><ul>{lst(r["friction"])}</ul>' if r["friction"] else "") + '</details>')
        stc = f' <span class="ist {e(r["state"])}">{e(r["state"])}</span>' if r["state"] else ""
        body.append(
            f'<tr><td class="n">{i}</td><td><a href="{e(r["url"])}">{e(k)}</a>{stc}<div class="lbl">{e(r["label"])}</div>{det}</td>'
            f'<td><span class="tag t-{r["tag"]}">{r["tag"]}</span></td>'
            f'<td class="n">{len(r["blocked"])}</td><td class="n">{r["behind"]}</td><td class="n">{len(r["friction"])}</td>'
            f'<td class="n">{r["lc"]}</td><td>{", ".join(sysn[o] for o, _ in DESK if o in r["systems"])}</td></tr>')
    return "".join(body)


def issues_table(rows, crit):
    head = ('<thead><tr><th>#</th><th>Issue</th><th>Tag</th><th>Blocked</th><th>After</th>'
            '<th>Friction</th><th>Launch-critical</th><th>Systems</th></tr></thead>')
    return ('<h2 id="issues">Issues by the steps they unlock</h2>'
            '<p class="sub">Every GitHub issue or PR a step cites for a check it fails. <b>Blocked</b>: steps it is cited for as Blocked. '
            '<b>After</b>: unchecked steps that sit after the first Blocked step it is cited on (they open up only when every blocker '
            'on that step is fixed). <b>Friction</b>: steps it would smooth. Counted per system, as the squares above. Ranked by '
            f'2 per Blocked step, 1 per step after it or Friction step, launch-critical journeys ×{LC_WEIGHT}. '
            'Tag from the repository: core (modules, catalog, packaging), ui (app screens), docs; an issue can need both.</p>'
            '<div class="flt" role="group" aria-label="Filter issues">'
            f'<button type="button" data-f="all" aria-pressed="true">All ({len(rows)})</button>'
            f'<button type="button" data-f="critical" aria-pressed="false">Critical ({len(crit)})</button>'
            '<span class="fh">Critical: only steps of launch-critical journeys, docs issues left out, re-ranked.</span></div>'
            f'<div class="wrap" data-v="all"><table class="iss">{head}<tbody>{issue_tbody(rows)}</tbody></table></div>'
            f'<div class="wrap" data-v="critical" hidden><table class="iss">{head}<tbody>{issue_tbody(crit)}</tbody></table></div>'
            """<script>(function(){var b=document.querySelectorAll('.flt button');function set(f){
b.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.f===f)});
document.querySelectorAll('[data-v]').forEach(function(v){v.hidden=v.dataset.v!==f});}
b.forEach(function(x){x.onclick=function(){set(x.dataset.f);history.replaceState(null,'',x.dataset.f==='critical'?'#issues-critical':'#issues')}});
if(location.hash==='#issues-critical'){set('critical');document.getElementById('issues').scrollIntoView()}})();</script>""")


def matrix(groups, target, rc=None):
    """The matrix's header cells, body rows and totals: on the release, or on one release candidate (rc)."""
    tot = {o: {"all": 0, "checked": 0, "on": 0, "works": 0, "behind": 0, "ran": 0, "up": 0, "down": 0} for o, _ in DESK}
    body = []
    for track, title in (("user", "Using Basecamp"), ("builder", "Building for Basecamp")):
        js = groups.get(track) or []
        if not js:
            continue
        body.append(f'<tr class="grp"><th colspan="4">{title}</th></tr>')
        for j in js:
            tds = []
            for o, _ in DESK:
                cs = rc_cells(j, o, target, rc) if rc else cells(j, o, target)
                for c in cs:
                    if c["st"] == "na":
                        continue
                    t = tot[o]; t["all"] += 1
                    t["ran"] += bool(c.get("ran")); t["up"] += c.get("mark") == "up"; t["down"] += c.get("mark") == "down"
                    t["behind"] += c["st"] == "behind"
                    if c["st"] not in ("unknown", "behind"):
                        t["checked"] += 1; t["on"] += not c["stale"]; t["works"] += c["st"] == "green"
                if all(c["st"] == "na" for c in cs):
                    tds.append('<td class="na">Not available</td>')
                    continue
                main_ = "".join(square(j, o, c) for c in cs if not c["branch"])
                side = "".join(square(j, o, c) for c in cs if c["branch"])
                tds.append(f'<td class="sqs">{main_}{"<i class=gap></i>" + side if side else ""}</td>')
            lc = ' <span class="lc" title="Launch-critical (proposed)">⚑</span>' if j.get("launch_critical") else ""
            vq = f'?v={e(rc["v"])}' if rc else ""
            body.append(f'<tr><th scope="row"><a href="index.html{vq}#{e(j["id"])}">{e(j["name"])}</a>{lc}</th>{"".join(tds)}</tr>')
    if rc:
        head = "".join(
            f'<th scope="col">{n}<span class="sum">{tot[o]["ran"]} of {tot[o]["all"]} graded on {e(rc["label"])} · {tot[o]["up"]} fixed · {tot[o]["down"]} regressed'
            f'<span class="bar"><span style="width:{(100 * tot[o]["ran"] // max(tot[o]["all"], 1))}%"></span></span></span></th>'
            for o, n in DESK)
    else:
        head = "".join(
            f'<th scope="col">{n}<span class="sum">{tot[o]["checked"]} of {tot[o]["all"]} checked · {tot[o]["behind"]} after a block · {tot[o]["works"]} work'
            f'<span class="bar"><span style="width:{(100 * tot[o]["checked"] // max(tot[o]["all"], 1))}%"></span></span></span></th>'
            for o, n in DESK)
    return head, "".join(body), tot


def main():
    cfg = yaml.safe_load(open(HERE / "journeys.yaml"))
    target = str(cfg.get("target") or "")
    groups = {}
    for j in B.today(cfg):
        groups.setdefault(j.get("track") or "user", []).append(j)
    head, body, tot = matrix(groups, target)
    side = {}  # j/s/o -> what the sidebar shows for one square
    for j in B.today(cfg):
        for o, _ in DESK:
            for s in j["steps"]:
                v = B.on_os(s, o, j) if B.journey_oses(j) else s
                notes = v.get("notes") or ""
                if isinstance(notes, list):
                    notes = " ".join(str(x) for x in notes)
                side[f'{j["id"]}/{s["id"]}/{o}'] = {
                    "j": j["name"], "s": s.get("name") or s["id"], "lc": bool(j.get("launch_critical")), "st": B.view_status(v),
                    "checks": v.get("checks") or {}, "reasons": v.get("reasons") or {}, "notes": str(notes)[:600],
                    "checked": str(v.get("checked") or "")[:16].replace("T", " "), "ver": str(v.get("version") or ""),
                    "asks": [{"url": a.get("url"), "label": a.get("label") or a.get("url"), "checks": a.get("checks") or []} for a in v.get("asks") or [] if a.get("url")]}
    side_js = json.dumps(side, separators=(",", ":")).replace("<", "\\u003c")
    rcs = B.rc_views(cfg)
    rcm = [(rc, *matrix(groups, target, rc)) for rc in rcs]
    allc = sum(t["checked"] for t in tot.values()); alln = sum(t["all"] for t in tot.values())
    allb = sum(t["behind"] for t in tot.values())
    today = datetime.date.today().isoformat()
    legend = "".join(f'<span><i class="sq s-{k}"></i>{w}</span>' for k, w in WORD.items() if k != "na")
    # one matrix per release candidate, hidden until ?v=<version> asks for it (as the issue filters below)
    vsw = rcblocks = ""
    if rcm:
        vsw = (f'<select class="vsw" id="vsel" aria-label="Basecamp version shown"><option value="">{e(target)}</option>'
               + "".join(f'<option value="{e(rc["v"])}">{e(rc["label"])}</option>' for rc, *_ in rcm) + '</select>')
        for rc, h, b, _t in rcm:
            n = rc["count"]
            ung = f', {n["ungraded"]} ran without a grade' if n["ungraded"] else ""
            rcblocks += (f'<div data-rv="{e(rc["v"])}" hidden><p class="sub"><b>{e(rc["label"])} vs {e(target)}: {n["fixed"]} fixed, {n["regressed"]} regressed, '
                         f'{n["not_run"]} not run</b> · {n["same"]} unchanged{ung}. '
                         f'Per step and system, from the release candidate\'s run records (runs/). A step not run on {e(rc["v"])} keeps its {e(target)} colour, faded; '
                         f'one whose grade changed is marked &#9650; fixed or &#9660; regressed. journeys.yaml is unchanged.</p>'
                         f'<div class="legend">{legend}<span><i class="sq s-yellow rcf"></i>Not run on {e(rc["label"])}: colour from {e(target)}</span>'
                         f'<span><i class="sq s-yellow m-up"></i>Fixed</span><span><i class="sq s-red m-down"></i>Regressed</span></div>'
                         f'<div class="wrap"><table><thead><tr><th scope="col">Journey</th>{h}</tr></thead><tbody>{b}</tbody></table></div></div>')
        rcblocks += """<script>(function(){var s=document.getElementById('vsel');function set(v){
var ok=false;document.querySelectorAll('[data-rv]').forEach(function(x){x.hidden=x.dataset.rv!==v;ok=ok||x.dataset.rv===v});
if(!ok){v='';document.querySelector('[data-rv=""]').hidden=false}s.value=v;}
var v0=new URLSearchParams(location.search).get('v')||'';set(v0);
s.onchange=function(){set(s.value);var u=new URL(location.href);if(s.value)u.searchParams.set('v',s.value);else u.searchParams.delete('v');history.replaceState(null,'',u.pathname+u.search+u.hash)};})();</script>"""
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>Coverage: Basecamp Journeys</title>
<style>
:root{{--bg:#f5f4ef;--surface:#fff;--ink:#1c1c1f;--ink-3:#85878d;--line:#d8d5cc;--link:#6a45f0;
--st-red:#bf3328;--st-yellow:#c98a12;--st-partial:#2d6bb0;--st-unknown-bg:#e7e7ea;--st-green:#2b7a37;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141518;--surface:#1e2024;--ink:#ececef;--ink-3:#83868d;--line:#363940;--link:#a993ff;
--st-red:#ff7d72;--st-yellow:#f0b649;--st-partial:#82b4ef;--st-unknown-bg:#2c2f35;--st-green:#72cf7e;color-scheme:dark}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:20px 16px 40px}}
a{{color:var(--link)}} h1{{font-size:22px;margin:0 0 4px}} .sub{{color:var(--ink-3);margin:0 0 14px}}
.wrap{{overflow-x:auto;background:var(--surface);border:1px solid var(--line);border-radius:10px}}
table{{border-collapse:collapse;width:100%;min-width:760px}}
th,td{{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}}
thead th{{font-size:13px;position:sticky;top:0;background:var(--surface)}}
th[scope=row]{{font-weight:600;white-space:nowrap;font-size:13px}} th[scope=row] a{{color:var(--ink);text-decoration:none}}
th[scope=row] a:hover{{text-decoration:underline}} .lc{{color:var(--ink-3);font-size:11px}}
tr.grp th{{background:var(--bg);font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-3)}}
.sum{{display:block;font-weight:400;color:var(--ink-3);font-size:12px}}
.bar{{display:block;height:4px;background:var(--st-unknown-bg);border-radius:2px;margin-top:4px;max-width:200px}}
.bar span{{display:block;height:100%;background:var(--link);border-radius:2px}}
.sqs{{line-height:0}} .sq{{display:inline-block;width:14px;height:14px;margin:1px;border-radius:3px;vertical-align:middle}}
.sq:focus-visible,.sq:hover{{outline:2px solid var(--ink);outline-offset:1px}}
.s-green{{background:var(--st-green)}} .s-yellow{{background:var(--st-yellow)}} .s-red{{background:var(--st-red)}}
.s-partial{{background:var(--st-partial)}} .s-behind{{background:repeating-linear-gradient(135deg,var(--st-red) 0 2px,transparent 2px 5px);box-shadow:inset 0 0 0 1px var(--st-red);opacity:.7}} .s-unknown{{background:var(--st-unknown-bg);box-shadow:inset 0 0 0 1px var(--line)}}
.sq.stale{{opacity:.45}} .gap{{display:inline-block;width:8px}} td.na{{color:var(--ink-3);font-size:12px}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 14px;margin:12px 0;color:var(--ink-3);font-size:12px}}
h2{{font-size:18px;margin:28px 0 4px}} .flt{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 12px}} .flt button{{font:inherit;font-size:13px;min-height:36px;padding:0 14px;border-radius:18px;border:1px solid var(--line,#8884);background:transparent;color:inherit;cursor:pointer}} .flt button[aria-pressed=true]{{background:var(--ink,#ddd);color:var(--bg,#111);border-color:transparent}} .fh{{font-size:12px;color:var(--ink-3)}} table.iss td{{vertical-align:top}} td.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.lbl{{color:var(--ink-3);font-size:12px}} .tag{{font-size:11px;padding:1px 6px;border-radius:8px;border:1px solid var(--line)}}
.t-core{{color:var(--st-red)}} .t-ui{{color:var(--link)}} .t-docs{{color:var(--st-yellow)}} .ist{{font-size:11px;color:var(--ink-3);margin-left:4px}}
details summary{{cursor:pointer;color:var(--ink-3);font-size:12px}} details ul{{margin:4px 0 6px 18px;padding:0}} details li{{font-size:12px}} .os{{color:var(--ink-3)}}
.legend span{{display:inline-flex;align-items:center;gap:5px}} .legend .sq{{margin:0}}
.sq.rcf{{opacity:.3}} .sq{{position:relative}} .sq.m-up::after,.sq.m-down::after{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:9px;line-height:14px;color:#fff}}
.sq.m-up::after{{content:"\\25B2"}} .sq.m-down::after{{content:"\\25BC"}}
.ckf{{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin:4px 0 12px;font-size:13px}} .ckf label{{display:inline-flex;gap:5px;align-items:center;cursor:pointer}}
.ckf button{{font:inherit;font-size:12px;min-height:28px;padding:0 10px;border-radius:14px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}}
.sq.cdim{{opacity:.25;filter:grayscale(1)}} .sq.on{{outline:2px solid var(--ink);outline-offset:1px}}
#side{{position:fixed;top:0;right:0;bottom:0;width:min(420px,100vw);background:var(--surface);border-left:1px solid var(--line);box-shadow:-8px 0 24px rgba(0,0,0,.12);overflow:auto;padding:16px 18px 24px;z-index:20;box-sizing:border-box}}
#side[hidden]{{display:none}} #side h3{{margin:0 0 2px;font-size:17px}} #side .x{{float:right;font:inherit;font-size:20px;border:none;background:none;color:var(--ink);cursor:pointer}}
#side .meta{{color:var(--ink-3);font-size:12px;margin:0 0 10px}} #side ul{{list-style:none;margin:0 0 12px;padding:0}} #side li{{padding:5px 0;border-bottom:1px solid var(--line);font-size:13px}}
#side .v{{font-weight:700;float:right}} #side .v.pass{{color:var(--st-green)}} #side .v.friction{{color:var(--st-yellow)}} #side .v.block{{color:var(--st-red)}} #side .v.unchecked{{color:var(--ink-3)}}
#side .why{{display:block;color:var(--ink-3);font-size:12px;margin-top:2px}} #side .hid{{opacity:.45}} #side h4{{font-size:13px;margin:12px 0 4px}}
#side .go{{display:inline-block;margin-top:8px;font-weight:600}} #side .stb{{display:inline-block;font-size:12px;font-weight:700;padding:1px 8px;border-radius:8px;color:#fff;margin-right:6px}}
.vsw{{font:inherit;font-size:15px;margin-left:6px;padding:2px 6px;border-radius:8px;border:1px solid var(--line);background:var(--surface);color:var(--ink)}}
</style></head><body><main>
<p><a href="index.html">← Basecamp Journeys</a> · <a href="about.html">How this works</a></p>
<h1>Coverage{vsw}</h1>
<div data-rv="">
<p class="sub">Every step of every journey on each desktop system, against Basecamp {e(target)}: {allc} of {alln} checked, and {allb} more not checked sit after a Blocked step on the same system ({allc + allb} of {alln} checked or behind a block). Most of those can't be reached until the block is fixed; some side paths still can. Each square links to its step. As of {today}.</p>
<div class="legend">{legend}<span><i class="sq s-green stale"></i>Checked on an older version</span><span>Side-path steps follow a small gap</span><span>⚑ Launch-critical (proposed)</span></div>
<aside id="side" hidden aria-label="Step details"></aside>
<div class="ckf" id="ckf"><span class="lbl">Checks shown:</span>{"".join(f'<label><input type="checkbox" data-ck="{c}" checked>{c}</label>' for c in B.CHECKS)}<button data-ckp="all">All</button><button data-ckp="ux">UI/UX (no docs)</button><button data-ckp="documented">Docs only</button><span class="lbl" id="ckn"></span></div>
<div class="wrap"><table><thead><tr><th scope="col">Journey</th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div>{rcblocks}
<script>(function(){{var C={json.dumps(B.CHECKS)},S=new Set(C);
try{{var q=new URLSearchParams(location.search).get('checks');if(q){{var a=q.split(',').filter(function(c){{return C.indexOf(c)>=0}});if(a.length)S=new Set(a)}}}}catch(_){{}}
function st(ck){{var v=C.map(function(c,i){{return S.has(c)?ck[i]:null}}).filter(function(x){{return x}});
if(v.indexOf('b')>=0)return'red';if(v.indexOf('f')>=0)return'yellow';if(v.length&&v.every(function(x){{return x==='p'}}))return'green';if(v.indexOf('p')>=0)return'partial';return'unknown'}}
function apply(){{var all=S.size===C.length,n=0;document.querySelectorAll('.sq[data-c]').forEach(function(el){{var ck=el.dataset.c,o=el.dataset.st;
var s=all?o:(o==='behind'&&st(ck)==='unknown'?'behind':st(ck));var hid=!all&&s!=='red'&&s!=='yellow'&&C.some(function(c,i){{return!S.has(c)&&(ck[i]==='b'||ck[i]==='f')}});
el.className=el.className.replace(/\\bs-[a-z]+\\b/,'s-'+s).replace(/ cdim/g,'')+(hid?' cdim':'');if(s==='red'||s==='yellow')n++;
var u=new URL(el.getAttribute('href'),location.href);if(all)u.searchParams.delete('checks');else u.searchParams.set('checks',C.filter(function(c){{return S.has(c)}}).join(','));el.setAttribute('href',u.pathname.split('/').pop()+u.search+u.hash)}});
document.querySelectorAll('#ckf [data-ck]').forEach(function(i){{i.checked=S.has(i.dataset.ck)}});
document.getElementById('ckn').textContent=all?'':n+' step checks fail on the chosen checks; the counts above use all six. Greyed: fails only on hidden checks.';
try{{var u=new URL(location.href);if(all)u.searchParams.delete('checks');else u.searchParams.set('checks',C.filter(function(c){{return S.has(c)}}).join(','));history.replaceState(null,'',u.pathname+u.search+u.hash)}}catch(_){{}}}}
var SIDE={side_js},OSN={{linux:'Linux',macos:'macOS',windows:'Windows'}},WD={json.dumps(B.LABEL)},CV={{pass:'Pass',friction:'Friction',block:'Block',unchecked:'Not checked'}};
function esc(x){{return String(x==null?'':x).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
var sd=document.getElementById('side'),cur=null;
function openSide(el){{var h=el.getAttribute('href'),u=new URL(h,location.href),os=u.searchParams.get('os'),k=u.hash.slice(1)+'/'+os,d=SIDE[k];if(!d)return false;
document.querySelectorAll('.sq.on').forEach(function(x){{x.classList.remove('on')}});el.classList.add('on');cur=el;
var stc={{red:'var(--st-red)',yellow:'var(--st-yellow)',green:'var(--st-green)',partial:'var(--st-partial)'}}[d.st]||'var(--ink-3)';
sd.innerHTML='<button class="x" aria-label="Close">&times;</button><h3>'+esc(d.s)+'</h3><p class="meta">'+esc(d.j)+(d.lc?' · ⚑ launch-critical':'')+' · '+esc(OSN[os]||os)+'</p>'+
'<p><span class="stb" style="background:'+stc+'">'+esc(WD[d.st]||d.st)+'</span><span class="meta">'+(d.checked?'checked '+esc(d.checked)+(d.ver?' on Basecamp '+esc(d.ver):''):'never checked')+'</span></p>'+
'<h4>Checks</h4><ul>'+C.map(function(c){{var v=d.checks[c]||'unchecked',r=d.reasons[c];return'<li class="'+(S.has(c)?'':'hid')+'">'+esc(c)+'<span class="v '+v+'">'+CV[v]+'</span>'+(r?'<span class="why">'+esc(r)+'</span>':'')+'</li>'}}).join('')+'</ul>'+
(d.asks.length?'<h4>Issues and PRs</h4><ul>'+d.asks.map(function(a){{return'<li><a href="'+esc(a.url)+'" target="_blank" rel="noopener">'+esc(a.label)+'</a>'+(a.checks.length?'<span class="why">fixes: '+esc(a.checks.join(', '))+'</span>':'')+'</li>'}}).join('')+'</ul>':'')+
(d.notes?'<h4>Notes</h4><p class="meta">'+esc(d.notes)+'</p>':'')+
'<a class="go" href="'+esc(el.getAttribute('href'))+'">See it in Journeys →</a>';
sd.hidden=false;sd.querySelector('.x').onclick=closeSide;try{{history.replaceState(null,'',location.pathname+location.search+'#sq='+encodeURIComponent(k))}}catch(_){{}}return true}}
function closeSide(){{sd.hidden=true;if(cur){{cur.classList.remove('on');cur.focus()}}cur=null;try{{history.replaceState(null,'',location.pathname+location.search)}}catch(_){{}}}}
document.addEventListener('click',function(e){{var a=e.target.closest('.sq');if(!a||!a.closest('.wrap')||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;if(openSide(a))e.preventDefault()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!sd.hidden)closeSide()}});
try{{var m=decodeURIComponent(location.hash).match(/^#sq=(.+)[/]([a-z]+)$/);if(m){{var t=[].slice.call(document.querySelectorAll('.sq')).find(function(x){{var u=new URL(x.getAttribute('href'),location.href);return u.hash.slice(1)===m[1]&&u.searchParams.get('os')===m[2]}});if(t)openSide(t)}}}}catch(_){{}}
document.getElementById('ckf').addEventListener('change',function(e){{var c=e.target.dataset.ck;if(!c)return;e.target.checked?S.add(c):S.delete(c);if(!S.size)S=new Set(C);apply();if(cur)openSide(cur)}});
document.getElementById('ckf').addEventListener('click',function(e){{var p=e.target.dataset.ckp;if(!p)return;S=p==='all'?new Set(C):p==='ux'?new Set(C.filter(function(c){{return c!=='documented'}})):new Set([p]);apply();if(cur)openSide(cur)}});
apply()}})();</script>
<p class="sub"><a href="#issues">Issues by the steps they unlock ↓</a></p>
{issues_table(issue_rows(cfg, target), issue_rows(cfg, target, critical=True))}
</main></body></html>'''
    (HERE / "coverage.html").write_text(page)
    print(f"coverage.html: {allc} of {alln} step checks done, {allb} behind a block; " + ", ".join(f"{n} {tot[o]['checked']}/{tot[o]['all']}" for o, n in DESK))


if __name__ == "__main__":
    main()
