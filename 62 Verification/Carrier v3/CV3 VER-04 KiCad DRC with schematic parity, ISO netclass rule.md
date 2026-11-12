---
aliases:
  - "CV3 VER-04"
tags:
  - verification
  - cv3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Carrier v3]]"
---

# CV3 VER-04 KiCad DRC with schematic parity, ISO netclass rule

**Board:** [[Carrier v3]]  
**Record:** `VER-04` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Requirements | [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented\|FAB-001]], [[CV3 SYNC-001 Board 1 SYNC input J19 JST-GH 2-pin - PC817C - Teensy pin 7\|SYNC-001]] |
| Check | [[KiCad 7 versus KiCad 10\|KiCad]] [[DRC]] with schematic parity, [[Isolation clearance\|ISO netclass]] rule |
| Method | analysis (kicad-cli 10.0.8) |
| Who | Claude |
| Evidence | 05_verification/drc_v3.rpt; drc_v3_bro_gui_2026-11-08.rpt |
| Result | 0 errors, 0 unconnected, 15 lib mismatch + 3 extra footprint warnings (same as Claude run) |
| Status | EXECUTED by Claude and re-run by bro in KiCad 2026-11-08 12:25; not yet reviewed/accepted |
