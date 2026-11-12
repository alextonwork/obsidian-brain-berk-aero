---
aliases:
  - "B2 DEC-217"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-217 U2 QOD connected to VOUT through R 100 Ohm (0603) instead

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-217` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | U2 QOD connected to VOUT through R 100 Ohm ([[Package types\|0603]]) instead of directly |
| Why | The datasheet allows QOD to VOUT directly or through an external resistor to set the discharge rate; with ~44 uF on 5V_PI the fall tau is ~5.5 ms (plus the Pi's own load), still far below the supervisor's off time, 0.55 mJ per discharge. It also clears the [[KiCad 7 versus KiCad 10\|KiCad]] [[DRC\|ERC]] pin_to_pin error (QOD open-collector tied to VOUT power-out) found by CI run 43179201250 without a waiver |
| Sources | [[B2 SRC-205 TPS22918 5.5 V 2 A 52 mOhm load switch datasheet\|SRC-205]] (QOD section) |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
