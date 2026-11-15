---
aliases:
  - "B3 DEC-311"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-311 Motor connectors Molex PicoBlade 53261-0471 (1.25 mm, right

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-311` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Motor connectors: Molex PicoBlade 53261-0471 (1.25 mm, right angle SMD), pinout 1 B2, 2 B1, 3 A1, 4 A2 (driver coil names). Motor wires 1-2 (red, white) = one coil on driver coil B; wires 3-4 (black, brown) = the other coil on driver coil A. The [[GW12T-10BY stepper\|GW12T-10BY]] lead ends in a 1.25 mm 4-way housing, so it should plug in with no re-crimp. Top-edge drivers are rot 0 and bottom-edge drivers rot 180, so both see the same pin order |
| Why | The [[TMC2300]] motor side reads A2, A1, B1, B2 left to right; this pin order lets the four phase traces run straight to the connector with no crossings (routing pass 1 with the old A-first order left all four B2 phases unrouted). Coil pairing (1-2, 3-4) is what matters: which coil is called A, and either coil's polarity, only change the step direction, which is a firmware sign |
| Sources | [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] (wire sequence, "1.25-4Y" terminal); [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] (pin assignment table); [[B3 SRC-312 Footprints Molex PicoBlade 53261-0471, JST GH SMxxB-GHS-TB\|SRC-312]] |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
