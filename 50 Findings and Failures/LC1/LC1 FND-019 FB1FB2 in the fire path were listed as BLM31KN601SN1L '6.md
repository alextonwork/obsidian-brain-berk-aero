---
aliases:
  - "LC1 FND-019"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-019 FB1FB2 in the fire path were listed as BLM31KN601SN1L '6

**Board:** [[LC1]]  
**Record:** `FND-019` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[Ferrite bead\|FB1]]/FB2 in the [[Dead bus fire path\|fire path]] were listed as BLM31KN601SN1L '6 A'; Murata rates that part 2.9 A at 85 C, below the 4.81 A [[eFuse]] limit |
| Source | [[Murata BLM31KN ferrite bead spec\|SRC-124]]; [[Murata BLM31SN ferrite bead spec\|SRC-123]]; [[TI TPS2663x eFuse datasheet\|SRC-102]] ILIM |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]], [[LC1 LC1-018 Fire output terminals have a bidirectional TVS and a\|LC1-018]] |
| Current implementation | FB1 FB2 |
| Action to close | Replaced by BLM31SN500SN1L, 12 A at 85 C, 1.6 mOhm ([[LC1 DEC-019 FB1FB2 (fire leads) changed from BLM31KN601SN1L to\|DEC-019]]) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
