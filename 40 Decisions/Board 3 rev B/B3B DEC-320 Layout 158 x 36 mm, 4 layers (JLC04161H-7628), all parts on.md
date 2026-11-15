---
aliases:
  - "B3B DEC-320"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-320 Layout 158 x 36 mm, 4 layers (JLC04161H-7628), all parts on

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-320` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Layout: 158 × 36 mm, 4 layers ([[JLC04161H-7628 stackup\|JLC04161H-7628]]), all parts on top, logo on bottom [[Silkscreen\|silk]]. Logic at the left end (J1 power and J2 link opening left, MCU, CAN, [[LDO\|LDOs]]), encoder connectors J9/J10 on the top edge and J11/J12 on the bottom edge around x 48–60, then the battery chain along the centre line (J4 [[Arming plug\|XT30]], F1, Q2, Q3, R6) with the [[TVS diode\|TVS]] D2 and the battery bulk C9/C10 on a VBAT skirt right under Q2, buck A in the top band, buck B in the bottom band, servo headers at the right end with the two rails meeting at the header V+ column. [[Mounting holes]] M3 at the four corners (positions provisional, [[B3B UNK-B03 Mounting holes\|UNK-B03]]). Heavy parts (XT30, inductors, electrolytics) to be staked |
| Why | 36 mm width fits the 2 in tube (bore about 42.9 mm, derived from Hunter's 2026-11-12 numbers and not yet confirmed for the 2 in tube; the earlier "about 37 mm usable" had no source and is withdrawn, review B3B-R6). The length was raised from 140 to 158 mm so that all 174 parts place with escape room and each buck keeps courtyard [[Clearance\|spacing]]; length is not constrained in the tube. Battery current flows one way along the board and never crosses the logic |
| Sources | [[B3B SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] (stackup); [[NASA SpaceCube life cycle analysis (physics of failure)\|SRC-012]], [[ECSS-Q-ST-70-61C High reliability assembly\|SRC-015]] (staking); [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] sec. 3 ([[MLCC]] flex near connectors) |
| Status | ACCEPTED except connector facing and silkscreen (2026-11-14, review thread, delegated by bro); those parts re-proposed in [[B3B DEC-322 Re-spin for review B3B-R1..R10 (commit 86348a3 review) (1)\|DEC-322]] |
