---
aliases:
  - "CV3 SYS-001"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 SYS-001 The carrier interconnects a socketed Teensy 4.1, Olimex

**Board:** [[Carrier v3]]  
**Record:** `SYS-001` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | The carrier interconnects a socketed [[Teensy 4.1]], [[ADS1220\|Olimex BB-ADS1220]] #1 (thrust), an optional BB-ADS1220 #2 (pressure), 4 Adafruit-style [[MAX31856\|MAX31856 breakouts]], a [[Load cell\|load cell]], a [[Pressure transducer\|pressure transducer]], power inputs, the LED panel header and the [[Board 1]] [[SYNC link Board 1 to box\|SYNC]] input |
| Source | [[Carrier KiCad handoff (kicad-carrier-handoff.md)\|SRC-001]] kicad-carrier-handoff.md (2026-10-30) s2; [[Box and Board 1 integration review\|SRC-004]] |
| Acceptance | Every function on the schematic; netlist matches v2 function-for-function (no function lost) |
| Verification method | Inspection (netlist diff) |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
