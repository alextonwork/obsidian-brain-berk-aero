---
aliases:
  - "B1 CHG-007"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-007 KiCad 10 schematic-parity sync

**Board:** [[Board 1]]  
**Record:** `CHG-007` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r35. **Result:** r35 (fab outputs unchanged). Found by bro's [[KiCad 7 versus KiCad 10|KiCad 10]] [[DRC]] with schematic parity (86 warnings, 0 errors).
- **Change:** 32 [[Test points|test points]], [[Mounting holes|mounting holes]] and solder-wire [[Pad size|pads]] set to "not in [[BOM]]" in the schematic, matching the PCB (also in `generator/board1.py`). The Notes field copied onto 16 [[Footprint|footprints]]. 38 unused pins given KiCad 10's `unconnected-(...)` nets in the PCB.
- **Checks executed (KiCad 7.0.11):** DRC 0 errors, 0 unconnected; re-plotted [[Gerber files|Gerbers]] and drills match r35 byte for byte (excluding header metadata).
- **Executed by bro (KiCad 10, 2026-11-08):** DRC with schematic parity: 0 errors, 0 unconnected, 0 footprint (parity) issues. Report: `vtvl_board1/drc_report_kicad10_r35_parity.rpt`.
