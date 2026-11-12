---
aliases:
  - "CV3 PWR-001"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 PWR-001 Power USB bank via Teensy USB (prototype) or J3 5V IN via

**Board:** [[Carrier v3]]  
**Record:** `PWR-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Power: USB bank via [[Teensy 4.1\|Teensy]] USB (prototype) or J3 5V IN via [[Schottky diode\|Schottky]] D1 to Teensy VIN. Never both at once unless the [[Teensy VIN VUSB pad\|VIN/VUSB pad]] is cut |
| Source | [[Carrier schematic plan and review\|SRC-005]] review note |
| Acceptance | [[Silkscreen]] warning; procedure |
| Verification method | Inspection |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
