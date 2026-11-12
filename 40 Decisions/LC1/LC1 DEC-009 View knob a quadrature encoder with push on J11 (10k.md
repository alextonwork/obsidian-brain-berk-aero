---
aliases:
  - "LC1 DEC-009"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-009 View knob a quadrature encoder with push on J11 (10k

**Board:** [[LC1]]  
**Record:** `DEC-009` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Quadrature encoder\|View knob]]: a quadrature encoder with push on J11 (10k [[Pull-up resistor\|pull-ups]]) pages the display between thrust (N and kgf), pressure, [[Continuity sense\|loop resistance]] and battery |
| Why | bro: "a knob to display [[Load cell\|load cell]] and forces" |
| Sources | [[Adafruit 4694 Sharp memory display\|SRC-116]]; [[LC1 UDP packet spec\|SRC-119]] |
| Status | PROPOSED |
