---
aliases:
  - "B3 FND-305"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-305 DNP boost parts (MT3608, SRN4018-220M, SS34) not checked

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-305` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | DNP boost parts ([[MT3608]], SRN4018-220M, SS34) not checked against datasheets: switch [[Current limiting\|current limit]], L1 [[Inductor saturation\|saturation current]], FB 0.6 V |
| Source | [[B3 SRC-309 MT3608 boost; KiCad symbol Regulator_SwitchingMT3608\|SRC-309]] |
| Req_ids | [[B3 B3-009 Keep a footprint-only option to raise motor voltage to 8 V\|B3-009]] |
| Current implementation | DNP [[Footprint\|footprints]] only |
| Action to close | Check before fitting the boost; not needed for the 5 V baseline |
| Status | OPEN |
