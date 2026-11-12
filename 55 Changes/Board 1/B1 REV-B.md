---
aliases:
  - "B1 REV-B"
tags:
  - change
  - b1
type: change
cssclasses:
  - bk-change
boards:
  - "[[Board 1]]"
---

# B1 REV-B

**Board:** [[Board 1]]  
**Record:** `REV-B` in [06_releases/CHANGES.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/06_releases/CHANGES.md)

- **Base:** rev A (backup at `vtvl-avionics/board1_kicad_backup_2026-11-07/`).
- **Affected:** [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell|PWR-002]]/003/004, [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a|PYRO-002]]/003, [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581|SENS-001]], [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V|GPS-001]].
- **Change:** power section, [[Pyro channel|pyro block]], [[GPS antenna feed|GPS feed]] and [[Load switch|load switches]] re-placed and re-routed. Findings [[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces|FND-001]] to [[B1 FND-009 Pyro low side thin copper, no Schottkys|FND-009]].
- **Checks executed:** [[KiCad 7 versus KiCad 10|KiCad 7]].0.11 [[DRC]] (0 errors, 0 unconnected); schematic-to-PCB pad parity (0 differences); geometry measurement (`rework/scripts/measure.py`).
- **Checks not executed:** ERC in KiCad 10; any bench measurement.
- **Evidence:** `audit/REWORK_2026-11-07.md`.
