---
aliases:
  - "LC1 LC1-016"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-016 POWER, ARMED, HOT and CHG lamps are hardware-driven

**Board:** [[LC1]]  
**Record:** `LC1-016` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | POWER, ARMED, HOT and CHG lamps are hardware-driven |
| Source | spec [[LCP D9 POWER, ARMED, HOT and CHG lamps are hardware-driven; seven\|D9]]/[[LCP D57 The hardware ARMED lamp means ARM rail live in any firmware\|D57]]/[[LCP D65 HOT lamp is switched by a 2N7002 on HS_EN, LED and 330 ohm\|D65]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | Lamps follow rails with MCU held in reset |
| Verification method | Test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
