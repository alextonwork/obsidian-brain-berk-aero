---
aliases:
  - "B1 DEC-010"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-010 Order REV-B r37 now as a bench, firmware and static-test

**Board:** [[Board 1]]  
**Record:** `DEC-010` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Order REV-B r37 now as a bench, firmware and static-test board, even though at 74 mm wide it does not fit the 2 in prototype tube (about 48 mm ID). A tube-sized Board 1 comes later, when the airframe is set ([[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]]). GPS ([[GPS antenna feed\|u.FL]] to active patch) and [[LoRa radio link\|LoRa]] (RP-SMA bulkhead) antennas are off-board, so the aluminum airframe needs no PCB change: mount the antennas outside the metal or behind a non-metal section. |
| Why | [[Board 2 perception board\|Board 2]] thread raised the aluminum airframe and 2 in tube (2026-11-12). [[Bring-up procedure\|Bring-up]] and firmware do not depend on tube size. |
| Sources | [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]] (requirement), own judgement |
| Requirements | [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]], [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]] |
| Status | bro 2026-11-12 (decision card: 'Order r37 now for bench use'). |

## What this means
Board 1 r37 is a bench and static-test board: at 74 mm wide it cannot go in the 2 in prototype tube. The airframe consequences (RF through aluminium, tube width) are in [[B1 FND-038 Numbered FND-032 until 2026-11-14; renumbered because the|FND-038]] (numbered [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket|FND-032]] until 2026-11-14); the tube-sized [[Board outline|outline]] stays open under [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final|SYS-003]].
