---
aliases:
  - "B1 DEC-011"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-011 L_BOOST1 and L1 buy Coilcraft XGL4020-102MEC instead of

**Board:** [[Board 1]]  
**Record:** `DEC-011` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | L_BOOST1 and L1: buy Coilcraft XGL4020-102MEC instead of XAL4020-102MEC (stock-driven). BQ25622RYKR: buy from LCSC (C6135214). |
| Why | Octopart 2026-11-12: XAL4020-102MEC 0 at Coilcraft Direct (brokers only); XGL4020-102MEC 179,877 at Coilcraft Direct, same 4 x 4 x 2.1 mm size, 1 uH 20 %, DCR 9 mOhm vs 14.6, listed 8.7 A / 9.6 A. BQ25622RYKR out of stock at TI, DigiKey, Mouser; LCSC 37 in stock. Coilcraft XGL4020 page (read 2026-11-12): 1.0 uH Isat 3.8 A (10 % drop), 6.3 A (20 %), 8.8 A (30 %), Irms 8.8 A (20 C rise); boost worst-case peak is about 6.7 A (R_ILIM 56.2k), so L drops roughly 20-25 % at the limit, soft saturation. [[Footprint\|Land pattern]] assumed identical to XAL4020 (same 4 x 4 mm body, same series family), not checked against the drawing. |
| Sources | Octopart and LCSC listings (2026-11-12), own judgement |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]] |
| Status | PROPOSED under bro's stock-priority rule (2026-11-12). Land pattern drawing not compared. |

## What this means
A stock-driven buy substitution, not a design change: XGL4020-102MEC has the same 4 x 4 mm footprint and 1 uH value as [[XAL4020-102]], with lower DCR. Re-check the saturation margin against the boost peak current ([[Inductor saturation]]) when the parts arrive.
