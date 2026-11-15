---
aliases:
  - "B1 FND-035"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-035 No reverse-polarity protection and no fuse on LIHV_BAT_POS

**Board:** [[Board 1]]  
**Record:** `FND-035` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should (process + next rev) |
| Audit item | - |
| Finding | No reverse-polarity protection and no fuse on LIHV_BAT_POS. J_BATT1 is a SolderWire 1x02 footprint (hand-soldered BT2.0 pigtail), so polarity depends on one solder joint, not on board keying. A simple PFET (gate to GND) would pass charge current both ways, but with USB plugged the charger can hold it on from the BAT side, so it would not protect then. A reversed or shorted [[LiHV cell]] is not [[Current limiting\|current-limited]] anywhere on the battery net |
| Source / rule | [[TI BQ25622 datasheet\|SRC-002]] (BAT abs max -0.3 V); SRC-033 sec. C1 (battery polarity); Fable 5.2 review 2026-11-14 |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Change made | no copper change for r37. Three MANDATORY controls: (1) first power-up from a bench supply at 4.2 V, ~0.5 A limit, not from a cell; (2) after soldering the pigtail, meter the BT2.0 plug against [[Silkscreen\|silk]] +/- before any cell is connected, repeated for every new pigtail or pack; (3) in-line fast fuse 7-7.5 A (7.5 A standard mini-blade) in the + battery lead within a few cm of the cell connector, required before any LiHV cell is connected. Basis: 5.2 A worst-case boost input is ~70-75 % of rating; [[BQ25622]] [[BATFET]] 6 A OCP acts first for faults downstream of the charger; the fuse covers faults on the BAT net itself. Value is analysis only: bench-confirm it holds at full 5V_SYS load and record fuse + holder drop. [[Fuse]] and holder purchase is bro's call. NEXT REVISION (required): reverse-polarity protection + on-board fuse |
| Evidence | README [[Bring-up procedure\|bring-up]] notes 6; BRO_ATTENTION.md; [[Parts order\|order list]] 'Not on this list' (not bought) |
| Evidence status | not executed (process) |
| Human acceptance | ACCEPTED for r37 as a known limitation with three mandatory controls (2026-11-14, review thread, delegated by bro); not a [[Gate status\|Gate 5]] condition, but control (3) is a condition for connecting a cell; reverse-polarity protection + on-board fuse required next rev |

## What this means
Board 1 r37 has no reverse-polarity protection or fuse on the battery net, so the protection is procedural: bench supply first, meter every pigtail, and an in-line 7.5 A fuse before any cell. The next revision must add both on the board.
