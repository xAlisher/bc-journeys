---
id: j2
journey: j2-store-share
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j2 Store and share a file

**Goal (job story).** When I have a file I want to keep or pass on, I want to put it on my own Storage
node and hand someone a short address for it, so they can fetch it without a cloud account.

**Persona.** `non-technical`: uses Basecamp's home screen, never a terminal. **Trigger.** The person
wants to keep or share a file.

**Success guarantee.** Storage runs, the file is uploaded and shows its address (CID) with a copy
button, and a second person's Basecamp fetches the file's details and then the file from that address.

**Minimal guarantee.** A fetch that can't reach the file says so, with a reason the person can act on,
and the sharer's copy stays where it was.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Storage starts | [storage-start](storage-start.md) |
| 2 | Install apps over Logos Storage | [install-over-storage](install-over-storage.md) |
| 3 | Upload a file and share it | [upload-share](upload-share.md) |

## Extensions

1a. Windows 0.4.1: the catalog never loads (logos-package-downloader#61), so Storage can't be installed
  from Applications: 1a1 download storage_ui-3.1.0.lgx from the catalog's release and use Install Local
  Package (a workaround nobody would find without the catalog index). -> rejoin 1
3a. The sharer's node is Not reachable: the other Basecamp tries for about 6 minutes and ends in
  "Failed to fetch manifest ... after 10 attempts: Key doesn't exist" (Windows VM sharer, 2026-12-09). -> end
  "The file can't be shared from this network".

## Coverage (branches x platforms)

|  | Linux | macOS | Windows | Android | iOS |
|---|---|---|---|---|---|
| Main path, 1-3 | must | must | must | n/a: no build | n/a: no build |
| 1a Install from a local file | n/a | n/a | rotate (until #61 is fixed) | n/a | n/a |

Last runs: Windows 2026-12-09 ([run record](../../runs/2026-12-09/j2-windows.yaml)); Linux 2026-12-08
(before scenarios existed).

## Charter (30 min; session sheet in the run record)

Explore sharing between two Basecamps on different networks and NAT setups (home router, a VM's NAT,
a cloud runner), with public and private fetches and files below and above 64 KB, to discover what a
person sees when the other side can't reach the file and whether the app's "you can still share
everything" promise holds.

## Change log

- v1 2026-12-09: first draft, from the Windows run of 2026-12-09 (lane E, wave 1). Not reviewed.
