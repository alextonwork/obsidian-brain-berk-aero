---
aliases:
  - "B1 CHG-010"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-010 Berk Aero logo on silkscreen

**Board:** [[Board 1]]  
**Record:** `CHG-010` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r36. **Result:** r37. Requested by bro 2026-11-12 ("for all circuits figure out how to get this logo on the board ... just needs to be visible").
- **Change:** footprint `vtvl_board1:BerkAero_Logo_27mm` (LOGO1, board-only, not in [[BOM]] or POS) placed on F.SilkS at (16.35, 60.99), 27.0 x 14.5 mm, between BZ1 and A1. All logo colours (red and black) print as [[Silkscreen|silk]]. Made from `art/berk_aero_logo_source.png` by `tools/logo_footprint/make_logo_fp.py`; strokes thinner than 0.15 mm are thickened. Placed by `rework/scripts/chg010_logo.py`, position from a fit search that keeps the logo ink 0.1 mm off every F-side pad, via, courtyard and existing silk, and 1.5 mm off the board edge. Revision text `REV B r36` changed to `REV B r37` on both sides.
- **Sources:** [[ECSS-Q-ST-70-12C Design rules for PCBs|SRC-006]] sec. 6.4 req 1200015 (board marking). JLC published silkscreen minimum line width 0.153 mm (jlcpcb.com capabilities page, not in the library). Logo [[Placement by noise and function|placement]] is own judgement.
- **Checks executed:** [[KiCad 7 versus KiCad 10|KiCad 7]].0.11 [[DRC]]: no new violations (same 4 silk-edge and 1 silk-overlap warnings as r36, 0 unconnected). KiCad 10.0.8 CI runs 43193653372 / 43193685541: DRC 0 / 0, parity 0, ERC 0, warnings unchanged at 155. KiCad 10.0.8 [[Release package|release.py]] on bro's PC: same counts; [[Gerber files|Gerbers]] differ from r36 only on F and B silkscreen (`05_verification/ci_runs.md`).
- **Not executed:** a look at the logo in KiCad 10 by bro.
- **Invalidates:** silkscreen Gerbers and the r36 order zip. Order r37 instead.
