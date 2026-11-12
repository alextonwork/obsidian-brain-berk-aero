---
aliases:
  - "CV3 SYNC-001"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 SYNC-001 Board 1 SYNC input J19 JST-GH 2-pin - PC817C - Teensy pin 7

**Board:** [[Carrier v3]]  
**Record:** `SYNC-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Board 1]] [[SYNC link Board 1 to box\|SYNC]] input: J19 JST-GH 2-pin -> [[Optocoupler\|PC817C]] -> [[Teensy 4.1\|Teensy]] pin 7 with 10k [[Pull-up resistor\|pull-up]] and 10 nF; B1_GND never touches box GND; [[Isolation clearance\|ISO clearance]] >= 0.8 mm |
| Source | [[Box and Board 1 integration review\|SRC-004]] rounds 3-5 |
| Acceptance | [[DRC]] with ISO netclass; [[Continuity sense\|continuity test]] 3 |
| Verification method | Inspection + test |
| Status | BASELINE (2026-11-12, review thread, delegated by bro); agreed with the Board 1 thread |
