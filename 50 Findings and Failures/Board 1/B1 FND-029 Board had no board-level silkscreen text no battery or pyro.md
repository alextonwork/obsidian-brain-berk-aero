---
aliases:
  - "B1 FND-029"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-029 Board had no board-level silkscreen text no battery or pyro

**Board:** [[Board 1]]  
**Record:** `FND-029` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | Board had no board-level silkscreen text: no battery or pyro polarity, no connector function, no board ID or revision |
| Source / rule | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] sec. 6.4 req 1200015 (board marked with part and revision number); polarity marks are own judgement |
| Requirements | [[B1 PYRO-001 Two pyro channels powered from a separate 3S HV pack via\|PYRO-001]],[[B1 PWR-001 Battery 1S LiHV 680 mAh BETAFPV Lava II on BT2.0 pigtail\|PWR-001]] |
| Change made | [[B1 CHG-009 Silkscreen labels\|CHG-009]] (r36): +/- at both batteries on both sides, [[Arming plug\|ARM PLUG]], CH1/CH2, [[NTC temperature window\|NTC]], [[SYNC link Board 1 to box\|SYNC]]>BOX, board ID and rev, pyro dummy-load warning |
| Evidence | rework/scripts/chg009_silk_labels.py; CI run 42860537477 |
| Evidence status | executed: [[DRC]] |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Board marking with part number and revision (6.4a)]]

## Related
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
