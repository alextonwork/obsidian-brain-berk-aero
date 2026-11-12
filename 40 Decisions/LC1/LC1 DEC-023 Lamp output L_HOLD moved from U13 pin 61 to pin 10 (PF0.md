---
aliases:
  - "LC1 DEC-023"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-023 Lamp output L_HOLD moved from U13 pin 61 to pin 10 (PF0

**Board:** [[LC1]]  
**Record:** `DEC-023` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Lamp output L_HOLD moved from [[TPS2557\|U13]] pin 61 to pin 10 (PF0, free because LC1 has no HSE crystal). Firmware must drive L_HOLD on PF0 |
| Why | After the [[Hot loop\|hot-loop]] re-placement the pin-61 escape on the top QFP row was boxed in on every layer; pin 10 sits next to the existing L_HOLD B.Cu run |
| Sources | [[ST STM32G071RB datasheet\|SRC-117]] (LQFP64 pinout: pin 10 = PF0-OSC_IN, GPIO when HSE unused) |
| Status | PROPOSED |
