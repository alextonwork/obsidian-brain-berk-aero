---
aliases:
  - "CV3 FND-09"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-09 C1 (2200 uF hold-up, footprint only) sits on +5V, which is

**Board:** [[Carrier v3]]  
**Record:** `FND-09` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | note |
| Finding | C1 ([[Hold-up capacitor\|2200 uF]] hold-up, footprint only) sits on +5V, which is [[Teensy 4.1\|Teensy]] VIN = VUSB unless the pad is cut. If fitted while USB is plugged in, the laptop port sees a 2200 uF inrush |
| Source / rule | engineering judgement (USB hosts limit inrush; not looked up) |
| Requirements | [[CV3 PWR-001 Power USB bank via Teensy USB (prototype) or J3 5V IN via\|PWR-001]] |
| v3 change | Kept DNP; silkscreen note; flag in [[Bring-up procedure\|bring-up]] |
| Evidence | - |
| Evidence status | note |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
