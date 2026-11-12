---
aliases:
  - "B1 FND-001"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-001 Boost output caps about 9 mm from VOUT; power traces

**Board:** [[Board 1]]  
**Record:** `FND-001` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | must-fix |
| Audit item | A1 |
| Finding | Boost output caps ~9 mm from VOUT; power traces 0.2-0.5 mm for ~5 A |
| Source / rule | [[TI TPS61088 datasheet\|SRC-003]] Fig 21; [[TI SLVA773 Five steps to a good boost layout\|SRC-004]] step 1 |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | REV-B: caps 1.8/4.1/6.4 mm on one VOUT bar |
| Evidence | audit/REWORK_2026-11-07.md, rework/scripts/measure.py |
| Evidence status | analysis-supported (geometry measured) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 1 output capacitor first]]

## Related
- [[TI SLVA773 Five steps to a good boost layout]]
