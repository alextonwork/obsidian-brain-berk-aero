---
aliases:
  - "B1 FND-007"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm

**Board:** [[Board 1]]  
**Record:** `FND-007` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | B1 |
| Finding | [[GPS antenna feed\|GPS RF trace]] 18 mm at ~67-68 ohm |
| Source / rule | [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] |
| Requirements | [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]] |
| Change made | REV-B: 6.1 mm at 0.36 mm = 51.0 ohm calc |
| Evidence | rework/scripts/z.py |
| Evidence status | analysis-supported (needs [[B1 UNK-003 PCB stackup at the fab\|UNK-003]]) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
