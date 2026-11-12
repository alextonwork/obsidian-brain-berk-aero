---
aliases:
  - "B1 UNK-011"
tags:
  - unknown
  - b1
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 1]]"
---

# B1 UNK-011 Inner copper weight at the fab

**Board:** [[Board 1]]  
**Record:** `UNK-011` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | [[Copper weight\|Inner copper]] weight at the fab |
| Current value / assumption | [[JLC04161H-7628 stackup\|JLC04161H-7628]] data exists for 0.5 oz and 1 oz inner; 0.5 oz assumed (default not confirmed on the order page) |
| Why it matters | Charger SW now runs on In2 ([[B1 CHG-004 Charger PMID loop\|CHG-004]]); sets that path's resistance and temperature rise ([[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm\|FND-018]]) |
| Owner | bro |
| Plan | Pick inner copper at order, or bench-check U8/L1 temperature at full charge current |
| Status | DECIDED: order with 1 oz inner copper (bro 2026-11-08); confirm on JLC order page |
