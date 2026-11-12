---
aliases:
  - "B1 FND-014"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-014 Boost FB divider 8 mm from FB pin (10.5 mm trace), 2.7 mm

**Board:** [[Board 1]]  
**Record:** `FND-014` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | low |
| Audit item | - |
| Finding | Boost [[Feedback divider\|FB divider]] 8 mm from FB pin (10.5 mm trace), 2.7 mm from SW |
| Source / rule | [[TI SLVA773 Five steps to a good boost layout\|SRC-004]] step 4 |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Change made | none yet: proposed to leave as is (runs over solid GND, not parallel to SW) |
| Evidence | DOCS_REVIEW |
| Evidence status | OPEN |
| Human acceptance | accepted by bro 2026-11-08 (leave as is; bench ripple check) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 2 inductor and switch node]]

## Related
- [[TI SLVA773 Five steps to a good boost layout]]
