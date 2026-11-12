---
aliases:
  - "B1 FND-011"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-011 U8 CE via ring overlapped its pin

**Board:** [[Board 1]]  
**Record:** `FND-011` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | minor |
| Audit item | - |
| Finding | U8 CE via [[Annular ring\|ring]] overlapped its pin |
| Source / rule | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] ([[Via in pad\|via in pad]]) |
| Requirements | - |
| Change made | [[B1 CHG-002 U8 CE via moved\|CHG-002]] (done): via to (34.82,104.72) |
| Evidence | vtvl_board1/drc_report.txt |
| Evidence status | [[DRC]] executed |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
