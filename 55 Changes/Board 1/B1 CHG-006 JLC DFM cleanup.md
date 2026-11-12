---
aliases:
  - "B1 CHG-006"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-006 JLC DFM cleanup

**Board:** [[Board 1]]  
**Record:** `CHG-006` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r34. **Result:** r35. Fixes [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50|FND-020]].
- **Change:** 15 same-net [[Via|vias]] moved so a [[Solder mask dam|mask dam]] fits next to their [[Pad size|pads]] (`rework/scripts/chg006a_via_nudge.py`). Reference labels moved off pads, holes and other [[Silkscreen|silk]]; 16 with no clean spot hidden on silk, still on F.Fab (`chg006b_silk_labels.py`). Teardrops regenerated (471).
- **Checks executed ([[KiCad 7 versus KiCad 10|KiCad 7]].0.11):** [[DRC]] 0 errors, 0 unconnected; silk_over_copper 24 -> 0; silk_overlap 24 -> 1 (inside the [[Teensy 4.1|Teensy]] library footprint); reference label on pad 62 -> 0 (`chg006_silkchk.py`); netlist vs PCB 0 differences; [[Pick and place file|CPL]] identical to r34.
- **Residuals:** 7 vias boxed in by other copper, left close to their pads (listed in [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50|FND-020]]). All tented.
- **Not changed:** USB-C 0.6 mm slots (stock footprint).
- **Not executed:** [[JLC DFM]] re-run on r35; KiCad 10 DRC (bro).
