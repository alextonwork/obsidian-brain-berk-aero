---
aliases:
  - "Freerouting 1.9"
tags:
  - tools
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Freerouting

> [!abstract] Definition
> An open-source Java autorouter that reads a Specctra DSN file exported from [[KiCad 7 versus KiCad 10|KiCad]] and writes a SES session file back.

## How it works (3 layers of "how?")

- **How?** Export DSN (pcb_prep.py sets classes and plane).

  - **And how does that work?** `xvfb-run -a java -jar freerouting.jar -mt 1` (single-thread, bro-approved).

    - **And how does that work?** Import SES (ses_import.py), then pours and post-route scripts.

## Why it matters (3 layers of "why?")

- **Why?** Routes hundreds of signal nets in minutes.

  - **But why?** Single-thread is deterministic.

    - **But why?** Its blind spots required post-processing ([[Autorouter blind spots]]).

## How we used it
[[Board 1]] rev A, [[Carrier v1|carrier v1]], [[LC1]] (route.py stages all/dsn/finish). [[Carrier v3]] used Claude\'s own grid router instead ([[Grid router]]).

## Related
- [[Autorouter blind spots]]
- [[Grid router]]
- [[Board generator pipeline]]
