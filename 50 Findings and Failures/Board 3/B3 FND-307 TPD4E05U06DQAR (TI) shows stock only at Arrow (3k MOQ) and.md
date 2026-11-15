---
aliases:
  - "B3 FND-307"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-307 TPD4E05U06DQAR (TI) shows stock only at Arrow (3k MOQ) and

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-307` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | TPD4E05U06DQAR (TI) shows stock only at Arrow (3k MOQ) and brokers; pin-compatible Tech Public part at LCSC C2827646 has 40k |
| Source | [[B3 SRC-307 Distributor stock snapshot (Octopart search, LCSC product\|SRC-307]] |
| Req_ids | [[B3 B3-011 Every BOM line in stock at an authorized distributor (bro\|B3-011]] |
| Current implementation | TI part number in [[BOM]] with the LCSC alternate noted |
| Action to close | bro picks TI (if a cut-tape source is found) or the LCSC alternate |
| Status | OPEN |
