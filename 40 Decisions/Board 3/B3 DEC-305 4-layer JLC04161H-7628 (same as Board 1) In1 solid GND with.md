---
aliases:
  - "B3 DEC-305"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-305 4-layer JLC04161H-7628 (same as Board 1) In1 solid GND with

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-305` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | 4-layer [[JLC04161H-7628 stackup\|JLC04161H-7628]] (same as [[Board 1]]): In1 solid GND with no routing, In2 VMOT plane, signals on top and bottom with GND pours. Each [[TMC2300]] has 10 µF + 100 nF on VS at the pin, 100 nF on 1V8OUT returned straight to the die pad, and separate sense resistors per coil, each with its own GND via |
| Why | TMC2300 datasheet layout rules. A [[Solid ground plane\|solid ground plane]] under every cable signal keeps the [[Return current path\|return path]] under the trace |
| Sources | [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] sec. 2.2 (VS > 10 µF), sec. 20.3 (1V8OUT cap, sense resistor grounds not shared); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.6 and 2.3 (return current, no plane slots); [[B3 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] (stackup) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
