---
aliases:
  - "JLCDFM"
  - "DFM"
  - "design for manufacture"
  - "DFM report"
tags:
  - fab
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

# JLC DFM

> [!abstract] Definition
> JLC's web-based design-for-manufacture checker (JLCDFM): upload [[Gerber files|Gerbers]], get a report of "danger" and "warning" items against their process.

## On our boards

![[jlcdfm_board1_pcb.png]]
**Board 1 PCB.** Fine-pitch U8 (BQ25622) and U4 (BMP581) are where JLCDFM would flag track/pad/mask limits.

![[jlcdfm_board1_3d.png]]
**Board 1 3D.**

![[jlc_dfm_board1_track_widths.gif]]
**GIF.** Distribution of Board 1 track widths; the DFM check compares the smallest with the fab limit.

## How it works (3 layers of "how?")

- **How?** bro uploads the release-candidate zip.

  - **And how does that work?** The report flags [[Clearance|spacing]], [[Solder mask|mask]] bridges, [[Silkscreen|silk]] on [[Pad size|pads]]/holes, slot widths, [[Same-net via to pad spacing|via-to-pad]] distances.

    - **And how does that work?** Each item is fixed or explained in a finding row with evidence (own geometry check scripts).

## Why it matters (3 layers of "why?")

- **Why?** It is the last word on what the fab will accept.

  - **But why?** It is upload-only (no API), so the CI precheck exists to make it one upload per candidate.

    - **But why?** [[Board 1]] r34 report → 15 [[Via|vias]] moved, 43 labels moved (CHG-006); r36 report → all danger rows explained as same-net or stock-footprint features (FND-031).

## How we used it
Board 1 FND-020, FND-031; [[Carrier v3|carrier v3]] jlcdfm_r1/r2 2026-11-08.

## Related
- [[JLC capabilities]]
- [[Same-net via to pad spacing]]
- [[Silkscreen]]
- [[Geometry checks script]]
- [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50]]
- [[B1 FND-031 JLC DFM report on r36 (bro upload 2026-11-10 1239) Danger]]
