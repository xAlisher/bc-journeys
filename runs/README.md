# Run records

One YAML file per journey x platform x session: `runs/<date>/<journey>-<platform>.yaml` (add `-b`, `-c`
for a second session that day). Append-only: a record is never edited after review, except to add the
review. A later run is a new file. journeys.yaml keeps the current verdict per step; the run record
keeps what one run saw, on what, against which scenario.

A verdict is current only when it cites the latest reviewed scenario version and the board's target
release. A closed ask triggers a confirmation run of the checks it maps to; a release triggers a
regression run of every `must` cell of the journeys that block a launch.

## Fields

```yaml
run: 2026-12-09-j0-linux            # <date>-<journey>-<platform>[-b]
journey: j0-install-basecamp
backfilled: false                   # true: written after the fact from journeys.yaml, not during the run
backfilled_on: 2026-12-22           # backfills only: the day the record was written (puts it under the strict lint)
scenario: j0@1                      # the journey scenario version; steps name their own below
brief: "tools/brief.py j0-install-basecamp install-app --platform linux"   # the brief the tester loaded first
personas: [evaluator, community-member]   # required: who this run stood in for, ids from journeys.yaml personas:, or all
personas_by: agent 2026-12-22       # optional: set when an agent chose them; a reviewer deletes it
started: "2026-12-09T10:05+01:00"   # local time with offset
tester: {kind: agent | person, id: "...", reviewed_by: "...", reviewed_on: 2026-12-10}
environment:
  os: linux | macos | windows
  version: "Ubuntu 24.04"           # distribution or OS version
  arch: x86_64 | arm64
  display: "Xvfb 1280x800"          # or the real screen and its size
  start_method: terminal            # how Basecamp was started
  browser: "Firefox 133"            # for steps on the web
build:
  basecamp: {version: "0.4.1", file: "logos-basecamp-x86_64.AppImage", sha256: "...", commit: "..."}
  previous: {version: "0.4.0", ...} # upgrade runs: the version upgraded from
  modules: ...                      # from `python3 tools/versions.py <profile> --app <install dir>`, never typed by hand
  catalog: {index: "...", fetched: "...", sha256: "..."}
  website: {url: "https://logos.co/basecamp", fetched: "..."}
steps:
  install-app:
    scenario: j0.install-app@1
    checked: "2026-12-09T10:20+01:00"
    readiness: {preconditions_met: true}          # the step's Given held; if not, say which line didn't
    variants: [V1, V2]                            # the rows of the step's matrix this run covered
    extensions_hit: [1a]
    task: {result: completed-with-docs, minutes: 6, dead_ends: 1}   # completed | completed-with-docs | completed-with-workaround | failed
    checks:
      installs: {value: friction, rules: [UX-INST-01], actual: "Permission denied until chmod +x"}
      # or step-level: rules: [UX-INST-01] (covers every friction/block check of the step),
      # rules: {works: [UX-STAT-01], understandable: [none-fits]} with none_fits: "one-line reason" 
    evidence: [evidence/2026-12-09/j0-linux/j0-lin-08-terminal-permission-denied-then-logs.png]
    deviations: "V3 not run: no file manager in the test session."
    asks: [{url: "https://github.com/logos-co/logos-basecamp/issues/613", checks: [findable, installs, works, understandable]}]
session:                            # the journey charter's session sheet; "none" if no charter ran
  charter: "Explore installing, moving, starting and replacing Basecamp ..."
  minutes: 30
  on_charter_vs_opportunity: 80/20
  bugs: ["..."]
  issues: ["..."]                   # questions the session raised
```

## Before the run: the brief

Every run starts with `python3 tools/brief.py <journey> <step> --platform <os>`, once per step it will judge. It
prints the personas to play (need and lifecycle stage), the scenario file, today's verdict, the UX rules that
apply (rules/index.yaml) and, on steps that touch an app, the app guards. The reviewer compares the record
against the brief: the personas played, the rules cited.

## Strict lint (from 2026-12-22)

`python3 build.py --status` fails (exit 1) and `build.py --strict` refuses to publish when a record dated
2026-12-22 or later, or carrying `backfilled_on:` from that day on, has:

- no `personas:` (ids from journeys.yaml `personas:`, or `all`), or an unknown id;
- a friction or block check (in `checks:` or `rc_checks:`) without rule ids: on the check
  (`{value, rules}`), or on the step (`rules: [...]` for all its failing checks, or `rules: {check: [...]}`);
- an id not in rules/index.yaml, or `none-fits` without a one-line `none_fits:` reason.

Records dated before 2026-12-22 are exempt: run records are append-only, so they keep what they said.
`personas_by: agent <date>` marks an agent's choice; build.py --status counts those still waiting for review.

## Rules

- Anything not recorded is written `not recorded`. Never fill a version, hash or time from memory.
- Module and app versions come from `tools/versions.py`, which reads the profile's installed manifests
  and its newest log, read-only. Run it on the test profile at the end of the session.
- `checks` use the six check names; `actual` says what the person met, in one plain sentence, and
  `rules` cites rule IDs from `rules/` (the list: rules/index.yaml).
- Evidence paths are relative to the repository root, as in journeys.yaml.
- Backfilled records (written before scenarios existed) say `backfilled: true` and
  `scenario: none (ad-hoc run before scenarios existed)`, and copy results from journeys.yaml as it
  stood after the run. Backfills written from 2026-12-22 add `backfilled_on:` and `sources:` (what they were
  written from) and pass the strict lint like any new record.

## Release-candidate records

`runs/<date>/rc-<journey>-<os>.yaml` hold a release candidate's pass (`build.basecamp.version`, e.g. `0.4.2-rc.2`)
and never change journeys.yaml. Each step that ran gets `rc_checks:` (the six checks on the candidate, written by
the reviewer from the record's `actual` text); the board's RC view grades a step from `rc_checks` only, never from
its words. A step the candidate couldn't run (modules held out of it, no hardware, out of scope) stays
`status: not_run` with the reason in `note`.

Release-candidate app and module builds in a candidate catalog are unsigned test builds by design, installed with
the developer (dev-portable) Basecamp. Unsigned is never a "not signed" blocker for them: grade `installs` on what
happened (pass when the install went through on the developer build, block or friction only for a real failure,
such as a dependency that won't resolve or a dialog that misleads), and record the signing state in the step's
`note` ("RC build unsigned by design; installed with the developer build"), not in a grade.

App and module candidates (records with `build.candidate`) share one RC view, `apps-<Basecamp version>`, over all
their rounds. A round is the run date plus the file's suffix after the system (`-b` is round 2 that day); each
step and system shows the newest round that ran it, and its sheet lists the other rounds.

## Paused runs (calendar waits)

A step that waits hours or days records `status: waiting` with `resume_after` (date-time) and `resume_check`
(what to look at), instead of a verdict. The resumed session fills in the checks and clears `status`.
