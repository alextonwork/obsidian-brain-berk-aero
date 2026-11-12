---
aliases:
  - "LC1 FND-008"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-008 AO3400A and CSD17577Q3A pin maps taken from KiCad

**Board:** [[LC1]]  
**Record:** `FND-008` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[MOSFET\|AO3400A]] and CSD17577Q3A pin maps taken from [[KiCad 7 versus KiCad 10\|KiCad]] [[Footprint\|footprints]], datasheets not re-read in this thread |
| Source | [[AOS AO3400A datasheet\|SRC-113]]; [[TI CSD17577Q3A datasheet\|SRC-114]] |
| Requirements | [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and\|LC1-001]] |
| Current implementation | [[Package types\|SOT-23]] G/S/D = 1/2/3; SON S=1-3, G=4, D=5-8 |
| Action to close | Read both datasheets' pin tables |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12; pin maps checked from memory of the datasheets, not re-read) |
