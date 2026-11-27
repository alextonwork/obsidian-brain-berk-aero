---
aliases:
  - "test point"
  - "TPs"
  - "TP"
tags:
  - test
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
  - "[[Board 1]]"
---

# Test points

> [!abstract] Definition
> Dedicated [[Pad size|pads]] (or hooks) for probing a net with a meter or scope.

## On our boards

![[tp_board1_pcb.png]]
**Board 1 PCB.** Probe pads TP21 (CAN_H), TP22 (CAN_L), TP23 (SYNC), TP24 (FAULT_N) near the top edge.

![[tp_board1_3d.png]]
**Board 1 3D.** Gold 1.0 mm pads.

![[test_points_board1.gif]]
**GIF.** What the 25 Board 1 test points cover.

## How it works (3 layers of "how?")

- **How?** A pad or hole separate from component pads (ECSS 14.3.3g).

  - **And how does that work?** [[Carrier v3]]: 2 mm pads with 1 mm holes for scope hooks.

    - **And how does that work?** [[LC1]]: 13 test points on [[Hardware sequencer|sequencer]] signals (COUNT_OK, USED, NOT_EXPIRED, HS_EN, LS_GATE, [[Window watchdog|WDOG_OK]]...).

## Why it matters (3 layers of "why?")

- **Why?** [[Bring-up procedure|Bring-up]] needs to see every rail and key signal.

  - **But why?** Probing a component pad can damage the joint or short pins.

    - **But why?** bro\'s [[FNIRSI 2C53T scope|FNIRSI]] scope needs a hook and a ground per block ([[CV3 DEC-09 Ten test points TP1-TP10 (GND x3, +3V3, +5V, +5VA, VBAT|CV3 DEC-09]]).

## Related
- [[Bring-up procedure]]
- [[FNIRSI 2C53T scope]]
