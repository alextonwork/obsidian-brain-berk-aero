---
aliases:
  - "B1 FND-015"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-015 Teensy and radio in friction sockets will walk out under

**Board:** [[Board 1]]  
**Record:** `FND-015` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | [[Teensy 4.1\|Teensy]] and radio in friction sockets will walk out under vibration; heavy parts unstaked |
| Source / rule | [[NASA SpaceCube life cycle analysis (physics of failure)\|SRC-012]], [[ECSS-Q-ST-70-61C High reliability assembly\|SRC-015]] |
| Requirements | [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout\|MECH-001]],[[B1 ENV-001 Operating environment (temperature, vibration, shock\|ENV-001]] |
| Change made | zip-tie slots tried 2026-11-08 and dropped: no spot with 0.5 mm [[Edge clearance\|edge clearance]] (dense In2/B routing, rework/scripts/ziptie_freemap.py). Plan: RTV at socket ends + strap around whole board; no PCB change |
| Evidence | DOCS_REVIEW |
| Evidence status | OPEN (blocked by [[B1 UNK-001 Flighttest environment vibration, shock, temperature range\|UNK-001]]) |
| Human acceptance | plan accepted (2026-11-12, review thread under bro's delegation): RTV at socket ends + board strap at assembly; stays OPEN until done on the built board |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-61C High reliability assembly#Parts over 5 g must be supported]]

![[NASA SpaceCube life cycle analysis (physics of failure)#Conclusion]]

## Related
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[NASA SpaceCube life cycle analysis (physics of failure)]]
