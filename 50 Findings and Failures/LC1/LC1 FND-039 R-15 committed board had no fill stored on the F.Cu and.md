---
aliases:
  - "LC1 FND-039"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-039 R-15 committed board had no fill stored on the F.Cu and

**Board:** [[LC1]]  
**Record:** `FND-039` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-15: committed board had no fill stored on the F.Cu and B.Cu GND pours |
| Source | SRC-131 R-15 |
| Requirements | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| Current implementation | [[Copper pour\|zones]] |
| Action to close | CI release step refills zones on its copy before exporting (tools/kicad_release, [[DRC\|kicad-cli]] pcb drc --refill-zones), so run #17 [[Gerber files\|Gerbers]] had the pours. The committed board is now saved filled as well |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
