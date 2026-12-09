---
id: j9.fa-api
journey: j9-first-app
step: fa-api
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-ERR-01, UX-WORD-01]
---

## Task card
When my module runs, I want it to call one Logos module, so my app does something real.
Card (read as is, no hints): "Following one module's API guide, make your app start that module and show that it's connected."
Stop rule (effort clock, waits excluded): 20 minutes or 3 dead ends (proposed). Expected wait: first build 1 to 15 min (proposed),
catalog install of the dependencies about 1 min, network online within 1 min; ceiling 30 min.

## Given
- A released Basecamp 0.4.1. Network. Chat guide (logos-chat-module v0.4.0) as the module picked.

## Main path (intent, not UI)
1. Person creates the app from the guide's template and declares chat_module and delivery_module.
2. Person subscribes to the module's events and calls `init` (guide Steps 3-4).
3. Person builds the package and installs it in Basecamp.
4. Person opens the app and sees the module answer (delivery online).
Postcondition: a call into chat_module succeeds from the app in a released Basecamp.

## Extensions
3a. The guide's Step 8 says `nix build .#lgx` "for installation into logos-basecamp"; that is the development package, which
   the released Basecamp refuses (seen with the same kind of package, 2026-12-09). 3a1 build `.#lgx-portable` (Scaffold guide Step 7). -> rejoin 3
3b. Installed from the local file, the app's dependencies are not installed with it; opening it shows "Missing Dependencies"
   with OK only. 3b1 install Chat Module from the catalog (it brings delivery_module and the RLN modules). -> rejoin 4
4a. The 0.3.1 template's backend runs in ui-host, which Basecamp 0.4.1 logs as deprecated. -> rejoin 4 (it works)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Chat module API, init only (Steps 1-4, 8) | Run 2026-12-09 |
| V2 | Chat: a 1:1 message between two instances (Steps 5, 9) | Not run |
| V3 | Storage or Delivery API guide | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | rotate |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The API guide is linked from the builder pages | | | UX-NAV-01 |
| installs | Installing the app brings its dependencies, or says how to get them | The person installs them by hand | It can't be installed | UX-ERR-01 |
| works | The call succeeds and the app shows it | | It fails | |
| understandable | Every refusal names the fix | A refusal lists what's missing but offers no way to get it | | UX-ERR-01, UX-ERR-02 |
| documented | The guide's commands make a package the released Basecamp takes | A command makes a package it refuses | Steps fail | UX-DOC-01 |
| leads-on | The guide says how to test a real exchange | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they know `.#lgx` is the wrong package for a released Basecamp? (documented)
- Q3 Will they link "Missing Dependencies" to installing Chat Module from the catalog? (understandable)
- Q4 Will they see the call worked? (the template's status line showed "delivery: online")

## Evidence to capture
fa-api-01 install dialog · -02 Missing Dependencies · -03 Chat Module install from the catalog · -04 the app connected.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
