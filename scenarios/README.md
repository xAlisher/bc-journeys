# Scenarios, rules and run records

A journey check on the board says whether a person can do a step today. Until now each run improvised
its own test. This folder holds the test itself: written once, reviewed once by a person, reused by
every run after, and versioned so a result says which test it passed. Status: j0 reviewed 2026-12-09; other journeys to follow.

```
scenarios/j0-install-basecamp/
  _journey.md                           the journey as a use case: main path, extensions, coverage, charter
  install-app.md                        one file per step of the main path
  upgrading-basecamp--upgrade.md        a branch step: <branch-slug>--<step-id>
rules/UX-ERR-01.md                      one UX rule per file, cited by ID
rules/index.yaml                        the one list of rules: which stages each applies to, app-only or not
runs/2026-12-09/j0-linux.yaml           one run record per journey x platform x session (see runs/README.md)
tools/brief.py                          the run brief: what a tester loads before running a step
tools/versions.py                       prints the versions a run record needs, from a Basecamp profile
```

## The layers

| Layer | What it is | Why |
|---|---|---|
| Journey (`_journey.md`) | A lite fully dressed use case (Cockburn): goal as a job story, trigger, success guarantee, minimal guarantee, main path, extensions numbered from the step they leave and ending in rejoin, done or end | Our branches already are extensions. The minimal guarantee ("a failed upgrade leaves the old version working") becomes something a run can check. |
| Step (one file each) | A task card in the person's words that never names a button, a stop rule, Given, the main path as intent, extensions, variants, a coverage matrix, and what pass, friction and block look like for each of the six checks | Agents read the source and the docs, so they "know" where the button is. The card and stop rule force the newcomer's view; the table makes two runs judge alike. |
| Judging | The cognitive walkthrough's four questions, asked of each action on the main path | Turns "understandable" from taste into a method. Any "no" makes the mapped check at least friction, with the answer as its reason. |
| Coverage | Named variants (classes, states, boundaries) and a variants x platforms matrix | "Test the edge cases" becomes a finite list, and gaps show. |
| Unknowns | One exploratory charter per journey, 30 minutes, with a short session sheet in the run record | Covers what the scripts miss. Someone reads the sheet, or it is noise. |
| Results (`runs/`) | A run record: scenario@version, the exact build, environment, tester, reviewer, per-step results with evidence and asks | Answers "what exactly was tested on what". |
| UX rules (`rules/`) | WCAG-style rules: an ID, one testable sentence, how to test, pass, fail and not-applicable examples, "not to be confused with", sources | Reasons cite rules by ID, so each rule shows which steps fail it. |

## Before every run: the brief

`python3 tools/brief.py <journey> <step> --platform <os>` prints, for one step: the personas to play (their
need and lifecycle stage; the step's own personas, else the journey's), this folder's scenario file, today's
verdict, the UX rules that apply (rules/index.yaml, by step stage; app-screen rules where the step touches an
app or the shell; the scenario's own `rules:` first) and, on app steps, a pointer to the app guards. A tester
(person or agent) loads it first and plays the step as that persona, not as someone who read the source. The
run record names the `personas:` it played and cites rule ids on every friction or block check
(runs/README.md, strict lint).

## Conventions

- **Checks** are the board's six (findable, installs, works, understandable, documented, leads-on), each
  pass, friction (works, but costs the person) or block (can't go on). A cosmetic problem is a note on a pass.
- **Stop rule.** A run first plays the card as a newcomer: no docs, no source. Each step names a time and a
  number of dead ends. Hitting it means the newcomer is stuck: the run notes where, then opens the guide.
  Done with the guide: findable is at least friction. Not done even with the guide: block.
- **Three clocks** (2026-12-09). *Effort*: the person is actively doing something (reading, searching,
  clicking); the stop rule counts only this. *Wait*: the system works and the person waits (download, node
  sync, registration, install); each step states an expected wait and a ceiling: within it = pass, past it =
  works friction, no progress shown = understandable friction, never finishes = block. *Calendar*: hours or
  days (finality, epochs, a human approval); the run pauses with a checkpoint in its run record
  (`status: waiting`, `resume_after`, what to check) and resumes in a later session. An agent that stops
  mid-wait records "waiting", never a verdict: running out of session time is never friction or block.
- **Walkthrough.** For each main-path action: Q1 will they try to do it (a "no" counts against the
  previous step's leads-on), Q2 will they notice how (findable), Q3 will they link it to their goal
  (understandable), Q4 will they see it worked (understandable, leads-on).
- **Coverage cells.** `must`: every release. `rotate`: at least every second release. `n/a`: can't
  happen on that system.
- **`(proposed)`** marks a threshold that is a judgement call, waiting for review. A run applies it as
  written; review keeps, changes or drops it.
- **Grounding.** Every variant, extension and example comes from a recorded run (the 2026-12-09 runs
  for j0) or from the public release notes and guides. A variant nobody has run yet says "not run".
- **Versions and review.** Agents draft (`status: draft`); Alisher reviews once (`status: reviewed`); only
  reviewed scenarios count. A change to the card, Given, variants or expectations bumps `version`
  and adds a change-log line. Agents propose a change as a new version, never by editing a reviewed test.

## What we left out, and why

- The full IEEE 829 / ISO 29119-3 document set: built for contracts and audits. We keep the test-case
  anatomy and the test-log tuple.
- Gherkin: it needs Cucumber-style tooling we don't run. Plain Given / Then wording only.
- User stories and INVEST: a backlog practice; GitHub issues already carry it.
- Nielsen's 0-4 severity: pass / friction / block already does this (1-2 friction, 3-4 block).
- SUS and SEQ: they need real participants. Later, at workshops with real people.
- Whittaker's tours as a framework: two tours (saboteur, back alley) as charter prompts only.

## Sources

- Cockburn, *Writing Effective Use Cases* (2001); template fields: https://en.wikipedia.org/wiki/Use_case
- Klement, job stories: https://www.intercom.com/blog/using-job-stories-design-features-ui-ux/
- Krug, usability test script: https://www.sensible.com/downloads/test-script-desktop.pdf
- NN/g, cognitive walkthroughs: https://www.nngroup.com/articles/cognitive-walkthroughs/
- Nielsen, severity ratings: https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/
- ISTQB Foundation Level v4.0 (test design techniques): https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/
- NIST, combinatorial testing: https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software
- J. Bach, Session-Based Test Management (2000): https://www.ida.liu.se/~TDDD04/labs/2019/exploratory_testing/stqe-sbtm.pdf
- J. Bach, Heuristic Test Strategy Model: https://developsense.com/htsm
- Whittaker, *Exploratory Software Testing* (2009): https://www.informit.com/store/exploratory-software-testing-tips-tricks-tours-and-9780321636416
- IEEE 829 and its successors: https://en.wikipedia.org/wiki/Software_test_documentation
- Fedora QA, release validation (results per build and environment): https://fedoraproject.org/wiki/QA:Release_validation_test_plan
- W3C, WCAG 2.2: https://www.w3.org/TR/WCAG22/ and the ACT Rules Format: https://www.w3.org/TR/act-rules-format/
- Smith and Mosier, *Guidelines for Designing User Interface Software* (1986): http://hcibib.org/sam/
- Bastien and Scapin, Ergonomic Criteria (INRIA, 1993): https://hal.inria.fr/inria-00070012
- Nielsen, 10 usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
