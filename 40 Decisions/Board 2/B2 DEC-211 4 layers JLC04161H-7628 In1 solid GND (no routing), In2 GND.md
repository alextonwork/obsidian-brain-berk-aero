---
aliases:
  - "B2 DEC-211"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-211 4 layers JLC04161H-7628 In1 solid GND (no routing), In2 GND

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-211` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | 4 layers [[JLC04161H-7628 stackup\|JLC04161H-7628]]: In1 solid GND (no routing), In2 [[Copper pour\|GND pour]], F/B GND pours with stitching |
| Why | [[Return current path\|Return current]] directly under UART/CAN/crystal tracks, no slots |
| Sources | [[TI SCAA082A High speed layout guidelines\|SRC-013]] (sec. 3, return path), [[B2 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
