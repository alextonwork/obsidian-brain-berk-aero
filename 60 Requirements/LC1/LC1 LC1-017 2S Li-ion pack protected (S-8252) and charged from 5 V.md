---
aliases:
  - "LC1 LC1-017"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V

**Board:** [[LC1]]  
**Record:** `LC1-017` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Li-ion 2S pack\|2S Li-ion]] pack protected ([[S-8252]]) and charged from 5 V USB-C only ([[BQ25886]]) |
| Source | spec [[LCP D11 5 V USB-C only, standalone 2S boost charger, no USB PD\|D11]]/[[LCP D24 2S, not 3S\|D24]]/[[LCP D25 Charger TS network 9.09 kohm 174 kohm with a 10 kohm B=3435\|D25]] ([[Berk launch controller paper design\|SRC-101]]) |
| Acceptance | Charge 0-45 C window; protection trips |
| Verification method | Test |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
