---
aliases:
  - "B2 FND-201"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-201 KiCad 7 local DRC silk_overlap 3 silk_over_copper 2

**Board:** [[Board 2 perception board]]  
**Record:** `FND-201` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | [[KiCad 7 versus KiCad 10\|KiCad 7]] local [[DRC]]: silk_overlap 3 / silk_over_copper 2 / silk_edge 1 (connector [[Silkscreen\|silk]] at the board edge); no copper violations |
| Severity | cosmetic |
| Disposition | fixed by gen/silk.py ([[B2 DEC-218 Silk references placed by `gensilk.py` (1.0 mm 0.15 mm\|DEC-218]]); CI 9364e29 shows no silk findings |
| Status | CLOSED 2026-11-12 (review thread, delegated by bro) |
