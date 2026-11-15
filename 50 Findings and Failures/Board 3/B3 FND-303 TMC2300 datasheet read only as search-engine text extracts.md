---
aliases:
  - "B3 FND-303"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-303 TMC2300 datasheet read only as search-engine text extracts

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-303` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[TMC2300]] datasheet read only as search-engine text extracts (pin table and package table read in full; figures not seen) |
| Source | [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] |
| Req_ids | [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]] |
| Current implementation | Custom symbol b3:TMC2300 + [[KiCad 7 versus KiCad 10\|KiCad]] VQFN-20 EP1.7 footprint |
| Action to close | bro (or the review thread) opens the PDF once and confirms the pin table 2.2 and EP size 1.7 mm against custom_syms.py |
| Status | OPEN |
