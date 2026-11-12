---
aliases:
  - "CV3 FND-03"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND

**Board:** [[Carrier v3]]  
**Record:** `FND-03` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | Both layers carry ~1.5 m of track each, so neither [[Copper pour\|GND pour]] is a continuous plane: [[SPI\|SPI1]] clock SCK1 is 40 of 41 mm not over an unbroken plane, SCK0 91 of 186 mm |
| Source / rule | [[CV3 LR-23 Use ground planes; route clock signals over unbroken\|LR-23]], [[CV3 LR-24 Analog and digital planes may be combined if splitting\|LR-24]] |
| Requirements | [[CV3 THR-003 Zero-load noise on the PCB is no worse than on the\|THR-003]] |
| v3 change | B.Cu kept as a near-solid [[Solid ground plane\|GND plane]]; signals on F.Cu; B.Cu only for short crossings outside the analog zone |
| Evidence | v2_checks.json M2 |
| Evidence status | analysis |
| Human acceptance | accepted (2026-11-12, review thread, delegated by bro) |
