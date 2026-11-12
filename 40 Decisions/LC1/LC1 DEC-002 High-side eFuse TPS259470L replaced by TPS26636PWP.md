---
aliases:
  - "LC1 DEC-002"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP

**Board:** [[LC1]]  
**Record:** `DEC-002` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[TPS26636\|High-side eFuse]] TPS259470L replaced by TPS26636PWP (HTSSOP-20). ILIM 3.74 kΩ gives about 4.81 A (±7 %). MODE is left open for latch-off. [[Under-voltage lockout\|UVLO]] is 360k/100k (about 5.5 V). SHDN is driven by [[Hardware sequencer\|HS_EN]] with a 10k [[Pull-up resistor\|pull-down]]. Thermal pad uses the footprint's [[Thermal vias\|via array]] |
| Why | The TPS25947 [[Footprint\|land pattern]] (dual exposed pad) was not available to verify. TPS26636 has a [[KiCad 7 versus KiCad 10\|KiCad]] symbol and footprint and the same active current-limit function. Cost: RON about 30 to 53 mΩ, which takes roughly 2 % off the fire-current margin ([[LC1 FND-005 TPS26636 RON (about 30-53 mOhm) and two AO3400A in parallel\|FND-005]]) |
| Sources | [[TI TPS2663x eFuse datasheet\|SRC-102]] (pin table PWP, ILIM and UVLO equations, MODE table); [[Berk launch controller paper design\|SRC-101]] [[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM\|D23]]; [[JPL PD-ED-1226 Thermal design practices\|SRC-009]] (thermal pad [[Via\|vias]]) |
| Status | PROPOSED |
