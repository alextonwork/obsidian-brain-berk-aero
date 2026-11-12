---
aliases:
  - "LC1 DEC-011"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-011 Charger TS network 9.09 kohm from REGN and 174 kohm to GND

**Board:** [[LC1]]  
**Record:** `DEC-011` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Charger [[NTC temperature window\|TS network]]: 9.09 kΩ from REGN and 174 kΩ to GND, with a 10k B3435 NTC |
| Why | Maps the [[BQ25886]] fixed thresholds to about 0 °C and 45 °C (re-solved here; an earlier suggestion of 5.36k/30.9k gave 0 to 57 °C) |
| Sources | [[TI BQ25886 datasheet\|SRC-105]] (TS thresholds); [[Berk launch controller paper design\|SRC-101]] [[LCP D25 Charger TS network 9.09 kohm 174 kohm with a 10 kohm B=3435\|D25]] |
| Status | PROPOSED |
