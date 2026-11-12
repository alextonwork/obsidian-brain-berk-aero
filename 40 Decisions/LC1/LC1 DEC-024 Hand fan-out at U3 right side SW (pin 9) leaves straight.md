---
aliases:
  - "LC1 DEC-024"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-024 Hand fan-out at U3 right side SW (pin 9) leaves straight

**Board:** [[LC1]]  
**Record:** `DEC-024` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Hand fan-out at U3 right side: SW (pin 9) leaves straight out at 0.25 mm then 0.4 mm between the C13 [[Pad size\|pads]]; SLEEP (pin 8) runs to C13 V3V3 (datasheet: tie SLEEP to VOUT when unused); PG (pin 7) below it. [[TPS2557\|U13]] pins 9/13/14: short F.Cu stubs, GND via 0.5/0.2 mm beside pin 9 |
| Why | The [[Autorouter blind spots\|autorouter]] and [[Grid router\|maze router]] left these pins boxed in; datasheet pin functions re-checked ([[TI TPS62177 buck datasheet\|SRC-103]] Pin Functions p.3: 8 SLEEP, 9 SW, 10 VOS) |
| Sources | [[TI TPS62177 buck datasheet\|SRC-103]] p.3; [[ST STM32G071RB datasheet\|SRC-117]]; [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]] (short [[Switch node\|SW node]]) |
| Status | PROPOSED |
