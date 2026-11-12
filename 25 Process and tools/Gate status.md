---
aliases:
  - "GATE_STATUS"
  - "GATE_STATUS.md"
  - "gates"
  - "Gate 5"
tags:
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Gate status

> [!abstract] Definition
> The per-board table of [[PCB evidence workflow|Gates 1-7]] with state and blocker. [[Carrier v3]] (2026-11-08): no gate closed; Gate 4 routed with [[DRC]] 0/0; Gate 5 draft outputs only. [[Board 1]]: cleared to order (r36 replacing r35), bro to place the order and the [[VTVL avionics system|VTVL]] thread to mark Gate 5 released and tag the repo.

## How it works (3 layers of "how?")

- **How?** Each gate row says what it needs, its state and who it is waiting on.

  - **And how does that work?** Claude updates states with evidence; only bro writes "closed".

    - **And how does that work?** A release (Gate 5) requires Gates 1-4 to be closed.

## Why it matters (3 layers of "why?")

- **Why?** It answers "can I order this board?" in one table.

  - **But why?** It makes blockers explicit (datasheets missing, decisions pending).

    - **But why?** It prevents ordering a revision with a known problem (r35 off-board [[Drill file|drill holes]]).

## Related
- [[PCB evidence workflow]]
- [[Release package]]
- [[Bring-up procedure]]
