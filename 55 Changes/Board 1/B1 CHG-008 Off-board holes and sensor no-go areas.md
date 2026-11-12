---
aliases:
  - "B1 CHG-008"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 CHG-008 Off-board holes and sensor no-go areas

**Board:** [[Board 1]]  
**Record:** `CHG-008` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** r35. **Result:** r36. Fixes [[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|FND-024]], [[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track|FND-025]], [[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the|FND-026]]. Decisions [[B1 DEC-007 No copper, vias or mask on F.Cu under the BMI088 and BMP581|DEC-007]], [[B1 DEC-009 Wire strain-relief holes at the pyro battery and arm pads|DEC-009]].
- **Change:**
  - J_PYRO_BATT1 and J_PYRO_ARM1: the 4 [[NPTH and PTH|NPTH]] 3.5 mm relief holes at x = 87 mm (13 mm outside the [[Board outline|outline]]) are removed with their [[Silkscreen|silk]]; a new courtyard covers the two [[Pad size|pads]] (`chg008a_offboard_holes.py`).
  - U2 [[IMU|BMI088]]: the centre via and the F.Cu [[SPI|MISO]] link under the package are gone. GYR_CS now drops at a new via (33.75, 52.30) and joins In2; MISO runs on B.Cu from a new via (30.30, 56.30); GND [[Via|vias]] moved to (33.10, 52.45) and (34.55, 52.35). F.Cu [[Keepout rule area|rule area]] `keep_U2_BMI088`.
  - U4 [[Barometer|BMP581]]: GND link and [[Copper pour|pour]] under the body removed; [[Analog and digital supply split|3V3_A]] re-routed north of the part at 0.3 mm; GND via at (29.57, 62.90); [[Solder mask|mask]] opening and F.Cu rule area `keep_U4_BMP581` (`chg008b_sensor_nogo.py`).
  - Teardrops regenerated (472).
- **Sources:** [[Bosch BMI088 datasheet|SRC-030]] sec. 8.2 (wiring no-go area), [[Bosch handling soldering and mounting instructions|SRC-031]] sec. 7.4, [[Bosch BMP581 datasheet|SRC-021]] sec. 8.2, [[ECSS-Q-ST-70-12C Design rules for PCBs|SRC-006]] req 1200394, [[GSFC-STD-8001 QA requirements for PCBs|SRC-007]].
- **Checks executed:** [[KiCad 7 versus KiCad 10|KiCad 7]].0.11 [[DRC]] 0 errors, 0 unconnected. KiCad 10.0.8 CI run 42859662525: DRC 0 errors (warnings: 150 library footprint, 4 silk at edge, 1 silk overlap), ERC 0 errors (8 library symbol warnings), parity gate passed.
- **Residual:** SCK via (35.14, 53.70) and MISO via (35.03, 55.28) stay at the east edge of the BMI088 body, outside the rule area. Moving them needs a wider re-route of the SPI bus. bro's call ([[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track|FND-025]]).
- **Not executed:** any bench measurement of sensor offset.
- **Invalidates:** r35 [[Gerber files|Gerbers]], [[Drill file|drill files]] and the r35 order zip. Do not order r35.
