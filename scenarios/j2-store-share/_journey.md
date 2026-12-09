---
id: j2
journey: j2-store-share
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
level: user goal
---

# j2 Store and share a file

**Goal (job story).** When I have a file to share, I want to put it on Logos Storage and give a friend a code to fetch it.

**Persona.** `non-technical`: Basecamp installed (j0). **Trigger.** A friend wants a file.

**Success guarantee.** The friend downloads the same file.

**Minimal guarantee.** The sharer's file stays where it was.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Storage starts | [storage-start](storage-start.md) |
| 2 | Install apps over Logos Storage | [install-over-storage](install-over-storage.md) |
| 3 | Upload a file and share it | [upload-share](upload-share.md) |

## Extensions

- Both nodes behind a home router: the friend gets the manifest but the download never starts (macOS and Linux).

## Coverage (branches x platforms)

|  | Linux | macOS | Windows |
|---|---|---|---|
| Main path | must | must | n/a: no Storage build checked |

Last macOS run: 2026-12-09 ([run record](../../runs/2026-12-09/j2-store-share-macos.yaml)): main profile shares, a fresh profile on the same Mac fetches.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 macOS run on Basecamp 0.4.1 (m1). Linux and Windows runs on the board are not yet written up as scenarios here.
