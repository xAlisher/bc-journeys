#!/usr/bin/env python3
"""Run brief: what a tester loads before running one journey step.

    python3 tools/brief.py <journey> <step> [--platform linux|macos|windows]
    python3 tools/brief.py j1-first-chat orientation --platform linux

Prints, from this repository only:
  1. who the step is for: its personas (the step's own, else the journey's) with their need, and the
     lifecycle stage;
  2. the step's scenario file (scenarios/<journey>/<step>.md, or <branch>--<step>.md) with its status;
  3. today's verdict on the platform: checks, reasons, open asks;
  4. the UX rules that apply (rules/index.yaml: by step stage, and app-only rules when the step touches an
     app or the Basecamp shell), the scenario's own rules first, `*` on rules whose checks fail today;
  5. when the step touches app behaviour, the app guards G1-G13: their one-line names when
     `git config journeys.guards` names the (private) guards file, else a pointer;
  6. what the run record must carry (runs/README.md): personas, rule ids on every friction or block check.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build as B  # noqa: E402


def frontmatter(p):
    t = p.read_text()
    if not t.startswith("---"):
        return {}
    try:
        return yaml.safe_load(t.split("---", 2)[1]) or {}
    except yaml.YAMLError:
        return {}


def scenario_file(jid, sid):
    d = ROOT / "scenarios" / jid
    for p in [d / f"{sid}.md", *sorted(d.glob(f"*--{sid}.md"))]:
        if p.exists():
            return p
    return None


def touches_app(cfg, s):
    """A step touches app behaviour when one of its components ships catalog packages, or it is the Basecamp
    shell past installing (its own screens: welcome, home, settings)."""
    comps = cfg.get("components") or {}
    return any((c == "basecamp" and s.get("stage") != "install") or (comps.get(c) or {}).get("catalog")
               for c in s.get("components") or [])


def guard_lines():
    try:
        g = subprocess.run(["git", "config", "--path", "--get", "journeys.guards"], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    except OSError:
        g = ""
    if not g or not Path(g).exists():
        return None
    return re.findall(r"^\*\*(G\d+ [^*]+?)\.?\*\*", Path(g).read_text(), re.M)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    plat = argv[argv.index("--platform") + 1] if "--platform" in argv else None
    if plat:
        args.remove(plat)
    if len(args) != 2:
        sys.exit(__doc__)
    jid, sid = args
    cfg = yaml.safe_load((ROOT / "journeys.yaml").read_text())
    j = next((x for x in cfg["journeys"] if x["id"] == jid), None)
    if not j:
        sys.exit(f"no journey {jid!r}; journeys: {', '.join(x['id'] for x in cfg['journeys'])}")
    s = next((x for x in j.get("steps") or [] if x["id"] == sid), None)
    if not s:
        sys.exit(f"no step {sid!r} in {jid}; steps: {', '.join(x['id'] for x in j.get('steps') or [])}")
    if plat and plat not in B.OSES:
        sys.exit(f"--platform must be one of {', '.join(B.OSES)}")
    out = []
    pr = out.append
    stage = s.get("stage")
    life = s.get("lifecycle") or j.get("lifecycle")
    lifes = {x["id"]: x["name"] for x in cfg.get("lifecycle") or []}
    pr(f"# Run brief: {j['name']} > {s['name']} ({jid}#{sid}){' on ' + B.OSES[plat] if plat else ''}")
    pr(f"stage {stage} · lifecycle {life} ({lifes.get(life, '?')})" + (" · launch-critical" if j.get("launch_critical") else ""))

    pr("\n## 1. Who you are playing")
    own = s.get("personas")
    ps = own or j.get("personas") or []
    src = ("the step's, agent-proposed, not reviewed yet" if s.get("personas_by") else "the step's") if own else "the journey's"
    reg = {p["id"]: p for p in cfg.get("personas") or []}
    pr(f"Personas ({src}), primary first. Play the first; note where the others would differ.")
    for pid in (list(reg) if ps in ("all", ["all"]) else ps):
        p = reg.get(pid, {})
        pr(f"- {pid}: {p.get('name', '?')} [{p.get('status', '?')}]. Need: {p.get('need', '?')}")
    pr(f"Where they are: {lifes.get(life, life)}. Judge the step as someone at that point, not as someone who read the code.")

    pr("\n## 2. Scenario")
    sc = scenario_file(jid, sid)
    fm = frontmatter(sc) if sc else {}
    if sc:
        pr(f"{sc.relative_to(ROOT)} (version {fm.get('version', '?')}, {fm.get('status', '?')}). Read the task card, Given, stop rule and pass/friction/block table first.")
    else:
        jf = ROOT / "scenarios" / jid / "_journey.md"
        pr("No scenario file for this step yet: play the step from journeys.yaml"
           + (f" and {jf.relative_to(ROOT)}" if jf.exists() else "") + "; record `scenario: none`.")

    pr("\n## 3. Today on the board")
    view = B.on_os(s, plat, j) if plat else s
    checks = view.get("checks") or {}
    failing = {c for c, v in checks.items() if v in B.FAILING}
    pr("checks: " + ", ".join(f"{c}={checks.get(c, '?')}" for c in B.CHECKS)
       + f" · checked {view.get('checked', 'never')} on {view.get('version', '?')}")
    for c, t in (view.get("reasons") or {}).items():
        pr(f"- {c}: {t}")
    for a in view.get("asks") or []:
        pr(f"- ask: {a.get('url')} (fixes {', '.join(a.get('checks') or []) or '?'})")
    if not plat and s.get("os"):
        pr("This step differs per system: pass --platform to see that system's verdict.")

    pr("\n## 4. UX rules that apply (cite their ids on every friction or block check)")
    app = touches_app(cfg, s)
    idx = B.rule_index()
    named = [r for r in fm.get("rules") or [] if r in idx]
    picked = named + [rid for rid, r in idx.items() if rid not in named
                      and (r.get("stages") == "all" or stage in (r.get("stages") or []))
                      and (app or not r.get("app"))]
    rank = lambda rid: (rid not in named, not (failing & set((frontmatter(B.RULES_DIR / f"{rid}.md") or {}).get("checks") or [])))
    for rid in sorted(picked, key=rank):
        rf = B.RULES_DIR / f"{rid}.md"
        m = frontmatter(rf) if rf.exists() else {}
        hit = "*" if failing & set(m.get("checks") or []) else " "
        why = "scenario" if rid in named else ("app" if idx[rid].get("app") else "stage")
        pr(f"{hit} {rid} {m.get('title', '?')} [{m.get('status', '?')}; checks {', '.join(m.get('checks') or [])}; via {why}]")
    pr(f"No rule fits a problem: write rules: [{B.NONE_FITS}] and a one-line none_fits: reason, and say so in the report.")

    pr("\n## 5. App guards")
    if app:
        g = guard_lines()
        pr("The step touches an app or the Basecamp shell: check how it behaves against the app guards G1-G13 too"
           " (trust in other apps' input, fail closed, validate meaning, consent bound to what was shown, async and bounded).")
        if g:
            pr("  " + " · ".join(g))
        else:
            pr("  (git config journeys.guards is not set here: ask for the guards file before judging app behaviour.)")
    else:
        pr("Not an app step (website, docs, installing or packaging): no guards.")

    pr("\n## 6. The run record must carry (runs/README.md)")
    pr(f"- personas: {ps if isinstance(ps, str) else '[' + ', '.join(ps) + ']'} (or the ones the run really stood in for), and brief: \"tools/brief.py {jid} {sid}{' --platform ' + plat if plat else ''}\"")
    pr("- rules: ids from section 4 on every friction or block check, or [none-fits] with none_fits: reason")
    pr("- `not recorded` for anything not seen; versions from tools/versions.py, never from memory")
    pr("- python3 build.py --status must pass before the record is committed")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
