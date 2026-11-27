---
aliases:
  - "trace width"
  - "track widths"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Track width

> [!abstract] Definition
> The width of a copper trace; sets resistance, current capacity and (on RF) impedance.

## On our boards

![[tw_board1_pcb.png]]
**Board 1 PCB.** FND-001: rev A ran ~5 A boost current on 0.2-0.5 mm tracks; REV-B uses a copper bar/pour at U9 (TPS61088) VOUT.

![[tw_board1_3d.png]]
**Board 1 3D.**

![[track_width_ipc2221.gif]]
**GIF.** $I=0.048\,\Delta T^{0.44}A^{0.725}$ (A in mil²): 5 A needs a few mm of 1 oz copper or a pour.

## How it works (3 layers of "how?")

- **How?** Default signals 0.2 mm on these boards.

  - **And how does that work?** Power 0.5 mm or pours; pyro/fire 0.6-1.0 mm.

    - **And how does that work?** Narrowed (necked) only at fine-pitch pins.

## Why it matters (3 layers of "why?")

- **Why?** Wider = less drop and heat, but needs room.

  - **But why?** RF width is fixed by impedance, not current.

    - **But why?** ECSS 14.3.5: track into a [[NPTH and PTH|PTH]] pad ≤ half the pad diameter (carrier check R6).

## Related
- [[Trace current capacity]]
- [[Neck-down]]
- [[Microstrip impedance]]
