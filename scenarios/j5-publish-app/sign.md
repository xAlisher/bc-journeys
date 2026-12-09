---
id: j5.sign
journey: j5-publish-app
step: sign
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-WORD-01]
---

## Task card
When I publish my app, I want it signed by me, so people see who made it and can trust me once.
Card (read as is, no hints): "Sign your package with your own key, and check the signature."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends. Expected wait: building `lgx` under 5 min; ceiling 20 min.

## Given
- The portable .lgx from package. No signing key yet.

## Main path (intent, not UI)
1. Person gets the `lgx` tool.
2. Person makes a key and signs the package.
3. Person verifies the signature.
4. On another Basecamp, the install dialog names the signer and offers to trust it.
Postcondition: the package carries the builder's signature; a person installing it is asked once to trust the signer.

## Extensions
1a. The LGX reference says `lgx` has no release binaries and to build it with Nix; logos-package has a 0.1.0 release (2026-12-09). -> rejoin 2
4a. The repository's `trustedSigners` lists the key, and Basecamp still says "signed by a publisher you don't trust yet" (by design: the reference says trust comes only from the installer's own keyring). -> rejoin postcondition

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | `lgx keygen`, `lgx sign`, `lgx verify`, `lgx` built with Nix | Run 2026-12-09 |
| V2 | `lgx` from the logos-package release | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | docs.logos.co has a signing procedure | Only a reference and a GitHub README | Nothing says how | UX-NAV-01 |
| installs | `lgx` is ready within the ceiling | | It won't build | |
| works | Sign and verify succeed; Basecamp shows the signer | | | |
| understandable | Basecamp says who signed it and what trusting means | | | UX-WORD-01 |
| documented | The docs describe the signing steps as they work | No procedure, or a claim about the tool that isn't true | | UX-DOC-01 |
| leads-on | The docs continue to publishing the signed file | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they find `lgx keygen` and `lgx sign` (logos-package README, linked from the reference)? (findable)
- Q4 Will they understand why the dialog says "don't trust yet" when the repository vouches for the key? (understandable)

## Evidence to capture
sign-01 keygen, sign, verify output · -02 the install dialog naming the signer.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
