---
id: j13
journey: j13-lez-tokens
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
level: user goal
---

# j13 Create and swap tokens on LEZ

**Goal (job story).** When I have tokens in a LEZ account, I want to make my own token and trade or pool it on the Logos DEX, so I can try what LEZ is for.

**Persona.** `non-technical`, has finished j4 (tokens in a LEZ account). **Trigger.** The person wants to create or trade a token.

**Success guarantee.** A token the person created is in their account, a pool for it exists, a swap went through, and they can see and withdraw their position.

**Minimal guarantee.** Installing the DEX or Token apps leaves the LEZ Wallet and its account working; a failed transaction costs at most its fee.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Start with tokens in your LEZ account | [lt-start](lt-start.md) |
| 2 | Install the Logos DEX App and Token | [lt-install](lt-install.md) |
| 3 | Connect both apps to your LEZ wallet | [lt-connect](lt-connect.md) |
| 4 | Create a token | [lt-create](lt-create.md) |
| 5 | Create a pool for it | [lt-pool](lt-pool.md) |
| 6 | Swap on the Logos DEX | [lt-swap](lt-swap.md) |
| 7 | See your position, take liquidity out | [lt-position](lt-position.md) |

## Extensions (the branches in journeys.yaml)

1a. *Trade on the DEX?* Send privately -> branch **Send privately**: pv-keys, pv-send, pv-receive (command line). -> end

lt-start, lt-create, lt-pool and lt-swap are paused for funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
