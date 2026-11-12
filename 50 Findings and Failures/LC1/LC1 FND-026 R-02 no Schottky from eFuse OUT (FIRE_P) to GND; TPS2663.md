---
aliases:
  - "LC1 FND-026"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-026 R-02 no Schottky from eFuse OUT (FIRE_P) to GND; TPS2663

**Board:** [[LC1]]  
**Record:** `FND-026` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | safety |
| Finding | R-02: no [[Schottky diode\|Schottky]] from [[eFuse]] OUT (FIRE_P) to GND; TPS2663 OUT abs max is -0.3 V and the datasheet asks for one with inductive loads |
| Source | SRC-131 R-02; [[TI TPS2663x eFuse datasheet\|SRC-102]] sec 6.1, 9.4, 10 |
| Requirements | [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch\|LC1-005]] |
| Current implementation | U5 FIRE_P |
| Action to close | [[LC1 DEC-026 D22 PMEG4030ER (Nexperia, 40 V 3 A Schottky, SOD-123W) from\|DEC-026]]: [[LCP D22 Lamps run at 5 mA from high-efficiency 2 mA-class LEDs\|D22]] PMEG4030ER (40 V, 3 A) cathode on FIRE_P, anode to GND, next to U5 pins 18-20. Leakage at 3 V ([[Continuity sense\|continuity sense]]) to be measured on the bench |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
