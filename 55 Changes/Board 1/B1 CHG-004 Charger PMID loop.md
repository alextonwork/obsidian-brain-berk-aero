---
aliases:
  - "B1 CHG-004"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-004 Charger PMID loop

**Board:** [[Board 1]]  
**Record:** `CHG-004` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** REV-B r32. **Result:** r33 (`vtvl_board1/vtvl_board1.kicad_pcb`).
- **Affected:** [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell|PWR-002]], [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated|PWR-003]]. Fixes [[B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer|FND-012]].
- **Change made:**
  - The F.Cu SW [[Copper pour|pour]] is gone. SW leaves pin 16 into a small F.Cu island under the IC with 3 [[Via|vias]] (0.45/0.2 mm), crosses on an In2 pour (about 2 mm wide, 1.7 mm at one notch), and comes back up through 4 vias (0.6/0.3 mm) to an F.Cu island at L1.
  - C5 (100 nF) is at (34.35, 103.45) and C4 (10 µF) at (34.1, 101.7). Their [[PMID capacitor loop|PMID]] [[Pad size|pads]] sit on an F.Cu PMID pour into pin 17. Their GND pads sit on an F.Cu GND pour (rw_CHG_PGND) joined to pin 15 by a short neck, with 3 GND vias to In1 next to C4.
  - Re-routed: VBUS, CE, [[I2C|SCL]], SDA, INT, BTST and the 3V3_D links. SCL drops to In2 at (36.3, 105.5). SDA drops at (37.3, 105.9) and runs on B.Cu back to its old stub. INT runs on F.Cu between the L1 pads.
- **Checks executed** ([[KiCad 7 versus KiCad 10|KiCad 7]].0.11, scripts in `rework/scripts/`):
  - [[DRC]]: 0 errors, 0 unconnected pads. The warnings are the same as before: 192 library footprint, 24 + 24 silkscreen, 12 [[Silkscreen|silk]] at edge.
  - Pad parity against the generator netlist: 192 parts, 0 differences.
  - Loop geometry (pad centre to pin centre, mm):

    | | r32 | r33 |
    |---|---|---|
    | C5 PMID to pin 17 | 3.43 | **1.63** |
    | C5 GND to pin 15 | 4.55 | **1.91** |
    | C4 PMID to pin 17 | 2.70 | 3.35 |
    | C4 GND to pin 15 | 4.65 | 3.49 |
    | Layer changes in the PMID–GND loop | 2 (through In1) | **0 (all F.Cu)** |

    The 100 nF part is now the closest, which is the order TI asks for.
  - B.Cu under the In2 SW pour: no tracks. The nearest ones are CHG_STAT at 0.12 mm (slow status line), CHG_BTST (rides on SW anyway), 3V3_D at 0.35 mm and SDA at 0.47 mm.
  - I2C to SW copper (`i2csw.py`). Before: F.Cu SCL 0.24 mm, SDA 0.77 mm. After: F.Cu SCL 0.18 mm and SDA 0.37 mm, In2 0.33 / 0.57 mm, B.Cu SDA 0.60 mm. I estimate about 0.1 pF of coupling in total, which gives a spike of a few mV on the bus. **Not measured.** See [[B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass|FND-017]].
  - Teardrops regenerated: 472.
- **Not executed:** a thermal check of the In2 SW path ([[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm|FND-018]], [[B1 UNK-011 Inner copper weight at the fab|UNK-011]]), DRC in KiCad 10, any bench test.
- **Different from the proposal:** I did not add "more GND vias under the IC". The RYK0018A package has no centre pad, and the 0.4 mm pin pitch leaves no room between pins. The IC's GND reaches In1 through the F.Cu pour and 3 vias by C4. Pin 15 joins the PMID caps on F.Cu, which is what step 1 of the datasheet requires.
- **Invalidates:** the [[B1 FND-003 Charger no VBUS cap; SW as thin traces across layers|FND-003]] charger measurements and the REV-B charger images. They're replaced by `rework/images/CHG004_charger_before.png` and `CHG004_charger_after.png` (red F.Cu, green In2, blue B.Cu, orange SW, grey GND).
