---
aliases:
  - "B2B FND-257"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-257 Stock J2 SM08B-GHS-TB 0 at LCSC (2026-11-29) and 1 at JLC

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-257` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | Stock: J2 SM08B-GHS-TB 0 at LCSC (2026-11-29) and 1 at JLC (2026-11-30); [[STM32G431\|STM32G431CBT6]] 44 at LCSC, 283 at JLC (snapshot 2026-11-02). Every new part except the BLM18PG121 bead is a JLC extended part |
| Severity | low |
| Disposition | J2 moved to the hand-solder list and out of the JLC [[BOM]]/CPL ([[B2B DEC-269 Stock-driven choices (LCSC 2026-11-29, JLC 2026-11-30) 330\|DEC-269]], [[B2B UNK-262 JLC stock of J2 (SM08B-GHS-TB) and STM32G431CBT6 at order\|UNK-262]]); bro buys SM08B-GHS-TB elsewhere. Re-check the [[STM32G071RB\|STM32]] at order time |
| Status | OPEN: order-time stock item |
