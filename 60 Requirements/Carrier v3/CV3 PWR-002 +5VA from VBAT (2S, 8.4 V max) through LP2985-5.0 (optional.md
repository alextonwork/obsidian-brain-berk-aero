---
aliases:
  - "CV3 PWR-002"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 PWR-002 +5VA from VBAT (2S, 8.4 V max) through LP2985-5.0 (optional

**Board:** [[Carrier v3]]  
**Record:** `PWR-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Analog and digital supply split\|+5VA]] from VBAT (2S, 8.4 V max) through [[LP2985\|LP2985-5.0]] (optional fit) |
| Source | [[Carrier schematic plan and review\|SRC-005]] |
| Acceptance | [[LDO]] junction stays within derating limit ([[CV3 UNK-007 Derating limits\|UNK-007]]) at max load |
| Verification method | Analysis |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
