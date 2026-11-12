---
aliases:
  - "CV3 FND-15"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-15 JLC DFM on r1 gerbers, run by bro 2026-11-08) 0

**Board:** [[Carrier v3]]  
**Record:** `FND-15` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | minor |
| Finding | ([[JLC DFM]] on r1 gerbers, run by bro 2026-11-08) 0 copper/drill/mask issues. [[Silkscreen\|Silk]]: 12 danger silk-to-pad, 13 danger silk-to-hole, 50 warnings line width 0.12 mm; 2 danger THT-to-SMD (U1 pins 4/5 to TP6, 1.9 mm edge gap) |
| Source / rule | JLC DFM |
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]] |
| v3 change | r2: 18 board labels 0.12 -> 0.15 mm; 8 labels/refs moved off [[Via\|vias]] (FAULT, 5V, ADC, TP4, J20, D4, R6, C9). Left as is (cosmetic, PROPOSED to accept): library silk on LEDs and test-point rings within 0.15 mm of their own [[Pad size\|pads]], 10 footprint outlines crossing vias (vias already tented; JLC clips silk at holes), TP6 1.9 mm from U1 (hand soldered, no wave) |
| Evidence | 05_verification/jlcdfm_r1_2026-11-08.pdf; jlcdfm_r2_2026-11-08.pdf; drc_v3.rpt |
| Evidence status | DFM + [[DRC]]. r2 result (bro, 2026-11-08): silk-to-hole danger 13 -> 4 (footprint outlines over [[Tented via\|tented vias]]); silk-to-pad 12/26 and line-width 50 warnings unchanged ([[KiCad 7 versus KiCad 10\|KiCad]] library outlines at 0.12 mm); THT-SMD 2 (TP6/U1). 0 copper, drill, [[Solder mask\|mask]] issues |
| Human acceptance | ACCEPTED as cosmetic (decision delegated by bro to Claude, 2026-11-08 21:08 UTC, cmsg ...TG6m5cpMd3NsyGKyekpDbk). No r3 |
