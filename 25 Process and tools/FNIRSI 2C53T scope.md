---
aliases:
  - "FNIRSI"
  - "scope"
  - "oscilloscope"
  - "2C53T"
tags:
  - test
  - tooling
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# FNIRSI 2C53T scope

> [!abstract] Definition
> bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail.

## How it works (3 layers of "how?")

- **How?** Hook the probe to a [[Test points|test point]], ground clip to the nearest GND test point.

  - **And how does that work?** Set timebase and trigger for the event (e.g. 10 ms [[SYNC link Board 1 to box|SYNC pulse]], boost ripple at 600 kHz).

    - **And how does that work?** Photo → Claude reads amplitude, timing, ringing.

## Why it matters (3 layers of "why?")

- **Why?** Most checks need a waveform, not a DC number.

  - **But why?** Its bandwidth is limited, so fast ringing may be under-read: note that in pass/fail calls.

    - **But why?** Test points were sized (2 mm pad, 1 mm hole) for its hook probes.

## Related
- [[Test points]]
- [[Bring-up procedure]]
