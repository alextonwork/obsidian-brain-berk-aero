---
aliases:
  - "LC1 FND-002"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-002 BQ25886 exposed pad assumed 2.6 x 2.6 mm (KiCad QFN-24 4x4

**Board:** [[LC1]]  
**Record:** `FND-002` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[BQ25886]] exposed pad assumed 2.6 x 2.6 mm ([[KiCad 7 versus KiCad 10\|KiCad]] [[Package types\|QFN]]-24 4x4 EP2.6 footprint) |
| Source | [[TI BQ25886 datasheet\|SRC-105]] mechanical drawing |
| Requirements | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| Current implementation | [[Footprint]] QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm |
| Action to close | TI RGE0024 example land pattern shows 2.7 x 2.7 mm exposed pad; KiCad footprint uses 2.6 x 2.6 mm (0.05 mm per side smaller, still solderable). Keep or enlarge: bro's call |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
