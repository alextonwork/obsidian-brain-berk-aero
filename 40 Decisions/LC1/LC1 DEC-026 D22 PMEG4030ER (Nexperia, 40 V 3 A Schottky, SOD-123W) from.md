---
aliases:
  - "LC1 DEC-026"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-026 D22 PMEG4030ER (Nexperia, 40 V 3 A Schottky, SOD-123W) from

**Board:** [[LC1]]  
**Record:** `DEC-026` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[LCP D22 Lamps run at 5 mA from high-efficiency 2 mA-class LEDs\|D22]] PMEG4030ER (Nexperia, 40 V 3 A [[Schottky diode\|Schottky]], SOD-123W) from FIRE_P (cathode) to GND (anode), placed next to U5 OUT pins 18 to 20 |
| Why | Review R-02: TPS2663 OUT abs max is -0.3 V, and the datasheet asks for an OUT-to-GND Schottky with inductive loads. LC1 turns off up to 4.8 A into a long [[igniter]] pair. In stock (Newark 71k) |
| Sources | SRC-131 R-02; [[TI TPS2663x eFuse datasheet\|SRC-102]] sec 6.1, 9.4, 10; SRC-132 |
| Status | PROPOSED |
