---
aliases:
  - "LC1 FND-014"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-014 Terminal block and XT30 orientation (wire entry toward

**Board:** [[LC1]]  
**Record:** `FND-014` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Terminal block and [[Arming plug\|XT30]] orientation (wire entry toward board edge) not yet checked in 3D |
| Source | none |
| Requirements | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| Current implementation | Placed on top edge |
| Action to close | Check in [[KiCad 7 versus KiCad 10\|KiCad]] 3D view / CI render |
| Status | OPEN |
