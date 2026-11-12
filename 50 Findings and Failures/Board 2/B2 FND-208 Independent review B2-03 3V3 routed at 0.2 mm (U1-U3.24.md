---
aliases:
  - "B2 FND-208"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-208 Independent review B2-03 3V3 routed at 0.2 mm (U1-U3.24

**Board:** [[Board 2 perception board]]  
**Record:** `FND-208` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | Independent review B2-03: 3V3 routed at 0.2 mm (U1-U3.24 ~0.27 Ohm; ~10 mV at the MCU's current) |
| Severity | check |
| Disposition | a 0.3 mm 3V3 class was tried and left LQFP pins unroutable; kept 0.2 mm; each pin has local [[Decoupling capacitor\|decoupling]]. For bro to accept |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
