---
aliases:
  - "B1 CHG-009"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-009 Silkscreen labels

**Board:** [[Board 1]]  
**Record:** `CHG-009` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r36 after [[B1 CHG-008 Off-board holes and sensor no-go areas|CHG-008]]. **Result:** r36. Fixes [[B1 FND-029 Board had no board-level silkscreen text no battery or pyro|FND-029]].
- **Change:** board-level text added by `rework/scripts/chg009_silk_labels.py` (1.0 mm high, 0.15 mm line, placed only where it clears [[Pad size|pads]], holes and other [[Silkscreen|silk]]). Top: `+`/`-` at J_BATT1 and J_PYRO_BATT1, `ARM PLUG`, `CH1`, `CH2`, `NTC`, `SYNC>BOX` with `S`/`G`, `B2`/`B3`, `CHG ONLY` at USB-C, `GPS ANT`, `VTVL BOARD 1`, `REV B r36`, `PYRO: DUMMY LOAD ONLY UNTIL REVIEWED`. Bottom: the same polarity marks, `ARM`, `CH1`, `CH2`, board ID. C45's reference is hidden on silk to make room for the pyro `-`.
- **Sources:** [[ECSS-Q-ST-70-12C Design rules for PCBs|SRC-006]] sec. 6.4 req 1200015 (board marked with part number and revision). Polarity and function labels are my own judgement, no library source.
- **Checks executed:** [[KiCad 7 versus KiCad 10|KiCad 7]].0.11 [[DRC]] 0 errors, 0 unconnected. KiCad 10.0.8 CI: see `05_verification/ci_runs.md`.
- **Not executed:** a look at the labels in KiCad 10 by bro.
- **Invalidates:** silkscreen [[Gerber files|Gerbers]] only.
