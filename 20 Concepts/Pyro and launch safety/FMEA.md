---
aliases:
  - "failure modes and effects analysis"
  - "failure analysis"
tags:
  - analysis
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
  - "[[Board 1]]"
---

# FMEA

> [!abstract] Definition
> **Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it.

## How it works (3 layers of "how?")

- **How?** List components and their failure modes (open, short, stuck, drift).

  - **And how does that work?** Trace each to its effect on the system.

    - **And how does that work?** Record detection (firmware cross-check, lamp) and mitigation.

## Why it matters (3 layers of "why?")

- **Why?** The Berk brief listed 14 failure modes; the [[LC paper design|paper design]] added HS short, LS short, each [[Hardware sequencer|sequencer]] signal stuck, oscillator fast, window stuck, watchdog silent, induced current/ESD, display/buzzer failure, and welded key or [[Key switch and ABORT|ABORT]] contacts.

  - **But why?** Formal cut-set search then checks combinations FMEA alone cannot.

    - **But why?** [[Board 1]] FND-016 asks for the same discipline on the pyro/recovery function.

## Related
- [[Cut set]]
- [[Formal model checking]]
- [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has]]
