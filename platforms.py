#!/usr/bin/env python3
"""Which official apps run on which system: platforms.html + platforms.json from the default catalog.

Reads the official catalog index (logos-co/logos-modules-release, release `index`, index.json) and
lists, per app, the systems its package ships a build for, and whether every module it depends on
(directly or not) ships one too. An app listed for Windows whose dependencies don't all have Windows
builds can't actually be installed there, so it shows as "needs <module>".

  python3 platforms.py            # uses the cached index if GitHub can't be reached
  python3 platforms.py --refresh  # fetch the latest index first
"""
import argparse, datetime, json, subprocess, sys
from pathlib import Path

import yaml

import build as B

HERE = Path(__file__).resolve().parent
CACHE = Path.home() / ".cache/bc-journeys"
INDEX = CACHE / "catalog-index.json"
REPO = "logos-co/logos-modules-release"
PLATS = [("linux-amd64", "Linux", "x86_64"), ("linux-arm64", "Linux", "ARM"),
         ("darwin-arm64", "macOS", "Apple silicon"), ("windows-x86_64", "Windows", "x86_64")]
UNLISTED = ("tor_",)  # package-name prefixes left out of the table and platforms.json; dependency checks still see them


def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["gh", "release", "download", "index", "-R", REPO, "--pattern", "index.json",
                        "--output", str(INDEX), "--clobber"], capture_output=True, text=True)
    if r.returncode:
        print(f"platforms: couldn't fetch the catalog index ({r.stderr.strip()}); using the cache", file=sys.stderr)


def load():
    idx = json.load(open(INDEX))
    pk = {}
    for p in idx["packages"]:
        v = p["versions"][0]  # newest first
        m = v["manifest"]
        pk[p["name"]] = {"name": p["name"], "display": m.get("displayName") or m.get("display_name") or p["name"],
                         "type": m.get("type"), "version": m.get("version"), "category": m.get("category") or "",
                         "deps": [d["name"] if isinstance(d, dict) else d for d in (m.get("dependencies") or [])], "plats": set((m.get("main") or {}).keys()),
                         "released": v.get("releasedAt", "")[:10]}
    return idx, pk


def missing_on(pk, name, plat, seen=None):
    """Dependencies (any depth) of `name` with no build for `plat`, or not in the catalog at all."""
    seen = seen if seen is not None else set()
    out = []
    for d in pk[name]["deps"]:
        if d in seen:
            continue
        seen.add(d)
        if d not in pk:
            out.append(d + " (not in the catalog)")
            continue
        if plat not in pk[d]["plats"]:
            out.append(d)
        out += missing_on(pk, d, plat, seen)
    return out


def cell(pk, name, plat):
    p = pk[name]
    if plat not in p["plats"]:
        return "none", "No build", []
    miss = missing_on(pk, name, plat)
    if miss:
        return "needs", "Missing modules", miss
    return "yes", "Yes", []


CSS = """
table.plat{border-collapse:collapse;width:100%;min-width:820px;font-size:14px}
table.plat th,table.plat td{border-bottom:1px solid var(--line,#3334);padding:6px 8px;text-align:left;vertical-align:top}
table.plat th{position:sticky;top:0;background:var(--bg,#fff)}
table.plat td.p{max-width:190px;overflow-wrap:anywhere}
table.plat td.v{white-space:nowrap}
.pv{display:inline-block;border-radius:6px;padding:1px 8px;font-size:13px;font-weight:600}
.pv.yes{background:#1f7a3a22;color:#1f7a3a}.pv.none{background:#8882;color:#777}
.pv.needs{background:#b5650022;color:#b56500}
.warnbox{border:1px solid #b5650066;background:#b5650012;border-radius:10px;padding:10px 14px;margin:12px 0}
@media (prefers-color-scheme:dark){.pv.yes{color:#5fd47f}.pv.needs{color:#f0a64a}table.plat th{background:#111}}
.tw{overflow-x:auto}
.pf{display:inline-flex;border:1px solid var(--line,#8884);border-radius:999px;padding:3px;gap:2px;margin:6px 0 14px}
.pf button{border:0;background:transparent;color:inherit;font:inherit;font-size:14px;padding:6px 14px;border-radius:999px;cursor:pointer;min-height:36px}
.pf button[aria-pressed=true]{background:#8883;font-weight:650}
"""


def n_absent(pk, names):
    return sum(1 for n in names if any(cell(pk, n, key)[0] != "yes" for key, _, _ in PLATS))


FILTER_JS = """<script>
(function(){
  const btns = document.querySelectorAll('.pf button');
  function apply(mode){
    document.querySelectorAll('table.plat tr[data-absent]').forEach(tr => {
      tr.hidden = mode === 'absent' && tr.dataset.absent !== '1';
    });
    btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode ? 'true' : 'false'));
    const u = new URL(location.href);
    if (mode === 'absent') u.searchParams.set('show', 'absent'); else u.searchParams.delete('show');
    history.replaceState(null, '', u);
  }
  btns.forEach(b => b.addEventListener('click', () => apply(b.dataset.mode)));
  apply(new URL(location.href).searchParams.get('show') === 'absent' ? 'absent' : 'all');
})();
</script>"""


def table(pk, names, journeys_by_app):
    head = "<tr><th>App</th><th>Version</th>" + "".join(f"<th>{B.e(o)}<br><span class='small muted'>{B.e(a)}</span></th>" for _, o, a in PLATS) + "<th>In journeys</th></tr>"
    rows = ""
    for n in names:
        p = pk[n]
        cells = ""
        for key, _, _ in PLATS:
            cls, word, miss = cell(pk, n, key)
            title = (" title='" + B.e("Its package has a build, but these dependencies don't: " + ", ".join(miss)) + "'") if miss else ""
            extra = ("<div class='small muted' style='margin-top:3px'>" + ", ".join(B.e(m) for m in miss) + "</div>") if miss else ""
            cells += f"<td class='p'><span class='pv {cls}'{title}>{B.e(word)}</span>{extra}</td>"
        js = journeys_by_app.get(n, [])
        jl = ", ".join(f"<a href='{B.e(j)}.html'>{B.e(j.split('-')[0])}</a>" for j in js) or "<span class='muted'>-</span>"
        absent = any(cell(pk, n, key)[0] != "yes" for key, _, _ in PLATS)
        rows += (f"<tr data-absent='{1 if absent else 0}'><td><b>{B.e(p['display'])}</b><br><span class='small muted'>{B.e(n)}</span></td>"
                 f"<td class='v'>{B.e(p['version'])}<br><span class='small muted'>{B.e(p['released'])}</span></td>{cells}<td>{jl}</td></tr>")
    return f"<div class='tw'><table class='plat'>{head}{rows}</table></div>"


def app_journeys():
    """Which journeys need which app (by package name): each journey's `apps:` in journeys.yaml. A journey is
    Not available on a system where one of its apps shows No build or Missing modules here."""
    cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
    out = {}
    for j in B.today(cfg):
        for a in j.get("apps") or []:
            out.setdefault(a, []).append(j["id"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()
    if a.refresh or not INDEX.exists():
        fetch()
    idx, pk = load()
    APP_JOURNEYS = app_journeys()
    listed = {n: p for n, p in pk.items() if not n.startswith(UNLISTED)}
    apps = sorted((n for n, p in listed.items() if p["type"] == "ui_qml"), key=lambda n: pk[n]["display"].lower())
    mods = sorted((n for n, p in listed.items() if p["type"] != "ui_qml"), key=lambda n: n)
    # Summary per platform, for apps.
    summ = []
    for key, o, arch in PLATS:
        y = sum(1 for n in apps if cell(pk, n, key)[0] == "yes")
        nd = sum(1 for n in apps if cell(pk, n, key)[0] == "needs")
        summ.append({"platform": key, "os": o, "arch": arch, "apps": len(apps), "available": y, "needs_dependency": nd,
                     "no_build": len(apps) - y - nd})
    gen = idx.get("generatedAt", "")[:16].replace("T", " ")
    lines = "".join(f"<li><b>{B.e(s['os'])} {B.e(s['arch'])}:</b> {s['available']} of {s['apps']} apps"
                    + (f", {s['needs_dependency']} more listed but missing a dependency" if s['needs_dependency'] else "")
                    + "</li>" for s in summ)
    body = f"""<p class="small"><a href="index.html">&larr; All journeys</a> · <a href="about.html">How this works</a></p>
<h1>Official apps by system</h1>
<p>Which apps in Basecamp's default catalog (Logos Official) ship a build for each system. <b>Yes</b> means the app
and every module it needs have a build there. <b>Missing modules</b> means the app's own package has a build but a module it
depends on doesn't, so it can't be installed there yet. <b>No build</b> means the app has none for that system.</p>
<ul>{lines}</ul>
<div class="warnbox"><b>Windows today:</b> the catalog itself doesn't load in Basecamp 0.4.1 on Windows
(<a href="https://github.com/logos-co/logos-package-downloader/issues/61">logos-package-downloader#61</a>),
so none of these can be installed there until that's fixed. The table shows what the catalog ships, not what a
Windows user can install right now.</div>
<div class="pf" role="group" aria-label="Show"><button type="button" data-mode="all">All ({len(apps) + len(mods)})</button><button type="button" data-mode="absent">Absent ({n_absent(pk, apps) + n_absent(pk, mods)})</button></div>
<p class="small muted" style="margin-top:-6px">Absent: no build, or missing modules, on at least one system.</p>
<h2>Apps ({len(apps)}<span class="small muted">, absent somewhere: {n_absent(pk, apps)}</span>)</h2>{table(pk, apps, APP_JOURNEYS)}
<h2>Modules ({len(mods)}<span class="small muted">, absent somewhere: {n_absent(pk, mods)}</span>)</h2>
<p class="small muted">The parts apps are built on. Most aren't opened directly.</p>{table(pk, mods, {})}
<p class="small muted" style="margin-top:32px">From the default catalog's index, generated {B.e(gen)} UTC
(<a href="https://github.com/{REPO}/releases/tag/index">{REPO}</a>). Built by platforms.py.</p>{FILTER_JS}"""
    (HERE / "platforms.html").write_text(B.page("Official apps by system", body,
                                                 "Which official Basecamp apps run on Linux, macOS and Windows", CSS))
    out = {"generatedAt": idx.get("generatedAt"), "summary": summ,
           "packages": [{"name": n, "display": pk[n]["display"], "type": pk[n]["type"], "version": pk[n]["version"],
                         "platforms": {key: {"status": cell(pk, n, key)[0], "missing": cell(pk, n, key)[2]} for key, _, _ in PLATS},
                         "journeys": APP_JOURNEYS.get(n, [])} for n in apps + mods]}
    (HERE / "platforms.json").write_text(json.dumps(out, indent=1))
    for s in summ:
        print(f"{s['os']} {s['arch']}: {s['available']}/{s['apps']} apps, {s['needs_dependency']} need a dependency, {s['no_build']} no build")


if __name__ == "__main__":
    main()
