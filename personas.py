"""Personas x lifecycle: which journeys serve whom, at which point in their life with Basecamp.

One row per persona (journeys.yaml personas:, in priority order), one column per lifecycle stage
(lifecycle:). A cell lists the journeys for that persona at that stage, coloured by the journey's
worst step across Linux, macOS and Windows; future journeys are outlined, never coloured. A step
with its own lifecycle (j0's upgrade steps) puts the journey in that column too, coloured by those
steps. Empty cells are the gaps. Writes personas.html; board.py runs it after the coverage page.
"""
import html
from pathlib import Path

import yaml

import build as B

HERE = Path(__file__).resolve().parent
e = html.escape

CSS = """
table.grid{border-collapse:collapse;width:100%;margin-top:1rem;font-size:.85rem}
.grid th,.grid td{border:1px solid var(--line,#3334);padding:.4rem;vertical-align:top;text-align:left}
.grid th.p{min-width:11rem}.grid th.p small{display:block;font-weight:400;opacity:.75;margin-top:.2rem}
.grid td.gap{background:repeating-linear-gradient(45deg,#8881 0 6px,transparent 6px 12px)}
.grid a.j{display:block;margin:.15rem 0;padding:.15rem .35rem;border-radius:4px;text-decoration:none;color:inherit}
.grid a.red{background:#e5484d33}.grid a.yellow{background:#f5d90a33}.grid a.green{background:#30a46c33}
.grid a.partial,.grid a.unknown{background:#8882}.grid a.future{border:1px dashed #8888}
.grid a.j span{opacity:.7;font-size:.75rem}
.key{margin:.6rem 0;font-size:.85rem}.key span{display:inline-block;margin-right:.8rem;padding:0 .35rem;border-radius:4px}
"""


def rows_for(cfg):
    """{(persona, stage): [(journey, status or 'future', step-part label)]}"""
    out = {}
    for j in B.today(cfg) + B.future(cfg):
        fut = j.get("group") == "future"
        parts = {}  # stage -> step ids, for steps that override the journey's lifecycle
        for s in j.get("steps") or []:
            if s.get("lifecycle") and s["lifecycle"] != j.get("lifecycle"):
                parts.setdefault(s["lifecycle"], []).append(s["id"])
        for p in j.get("personas") or []:
            out.setdefault((p, j.get("lifecycle")), []).append((j, "future" if fut else B.worst(j), "", ""))
            for stage, sids in parts.items():
                st = "future" if fut else part_status(j, sids)
                out.setdefault((p, stage), []).append((j, st, f"{len(sids)} steps", sids[0]))
    return out


def part_status(j, sids):
    """The worst of only these steps, on any system."""
    vals = [B.view_status(v) for x, s, v, _ in B.views(j) if s["id"] in sids]
    return min(vals, key=B.RANK.get) if vals else "unknown"


def main():
    cfg = yaml.safe_load((HERE / "journeys.yaml").read_text())
    personas, stages = cfg.get("personas") or [], cfg.get("lifecycle") or []
    cells = rows_for(cfg)
    head = "".join(f"<th>{e(s['name'])}</th>" for s in stages)
    body = []
    for p in personas:
        tds = []
        for s in stages:
            js = cells.get((p["id"], s["id"]), [])
            if not js:
                tds.append('<td class="gap"></td>')
                continue
            links = "".join(
                f'<a class="j {st}" href="index.html#{e(j["id"])}{"/" + e(sid) if sid else ""}" title="{e(B.LABEL.get(st, "Future") if st != "future" else "Future journey")}">'
                f'{e(j["name"])}{f" <span>({e(lab)})</span>" if lab else ""}</a>'
                for j, st, lab, sid in js)
            tds.append(f"<td>{links}</td>")
        body.append(f'<tr><th class="p">{e(p["name"])}<small>{e(p["need"])}</small></th>{"".join(tds)}</tr>')
    key = ('<div class="key"><span class="red-k" style="background:#e5484d33">Blocked</span>'
           '<span style="background:#f5d90a33">Friction</span><span style="background:#30a46c33">Works</span>'
           '<span style="background:#8882">Not checked</span><span style="border:1px dashed #8888">Future</span>'
           '<span class="gap" style="background:repeating-linear-gradient(45deg,#8881 0 6px,transparent 6px 12px)">No journey yet</span></div>')
    intro = ('<p class="nav" style="font-size:13px;margin:0 0 18px"><a href="index.html">Board</a> · <a href="coverage.html">Coverage</a> · Personas · <a href="platforms.html">Apps by system</a> · <a href="about.html">About</a></p>'
             "<h1>Who each journey is for</h1><p>Rows are personas, in priority order; columns are where the person "
             "is in their life with Basecamp. A journey is coloured by its worst step across Linux, macOS and Windows. "
             "Empty cells are journeys nobody has mapped yet. Personas are working assumptions (proto) until interviews "
             "confirm them.</p>")
    page = B.page("Basecamp journeys: personas", intro + key +
                  f'<table class="grid"><tr><th></th>{head}</tr>{"".join(body)}</table>',
                  "Basecamp user journeys by persona and lifecycle stage", CSS)
    (HERE / "personas.html").write_text(page)
    gaps = sum(1 for p in personas for s in stages if not cells.get((p["id"], s["id"])))
    print(f"personas.html: {len(personas)} personas x {len(stages)} stages, {gaps} empty cells")


if __name__ == "__main__":
    main()
