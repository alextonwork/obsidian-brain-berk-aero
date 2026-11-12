---
aliases:
  - "B1 DEC-004"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-004 Stackup is JLC04161H-7628 with 1 oz inner copper (bro

**Board:** [[Board 1]]  
**Record:** `DEC-004` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Stackup]] is [[JLC04161H-7628 stackup\|JLC04161H-7628]] with **1 oz [[Copper weight\|inner copper]]** (bro 2026-11-08), and the [[GPS antenna feed\|GPS feed]] is 0.36 mm (51 Ω calculated). |
| Why | It's JLC's standard 4-layer stackup, and impedance can be calculated from its published data. |
| Sources | [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] |
| Requirements | [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]] |
| Status | AI-proposed. bro must pick this stackup at order ([[B1 UNK-003 PCB stackup at the fab\|UNK-003]]). |
