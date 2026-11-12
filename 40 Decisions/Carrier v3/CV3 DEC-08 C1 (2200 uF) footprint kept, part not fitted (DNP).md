---
aliases:
  - "CV3 DEC-08"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-08 C1 (2200 uF) footprint kept, part not fitted (DNP)

**Board:** [[Carrier v3]]  
**Record:** `DEC-08` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | C1 ([[Hold-up capacitor\|2200 uF]]) footprint kept, part not fitted (DNP) |
| Why (source) | [[Teensy 4.1\|Teensy]] VIN = VUSB unless the pad is cut. 2200 uF on VIN loads the USB host at plug-in ([[CV3 FND-09 C1 (2200 uF hold-up, footprint only) sits on +5V, which is\|FND-09]]; Teensy [[Teensy VIN VUSB pad\|VIN/VUSB pad]]: [[PJRC Teensy 4.1 pinout cards\|DS-04]] PJRC pinout card, power design: [[Carrier schematic plan and review\|SRC-005]]). The footprint stays for later if the pad is cut and J3 is the only supply |
| Alternatives considered | Fit C1 (v2) |
| Status | PROPOSED |
