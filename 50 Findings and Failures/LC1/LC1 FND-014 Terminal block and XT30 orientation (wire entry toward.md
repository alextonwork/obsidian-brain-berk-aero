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
| Source | SRC-137 |
| Requirements | [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC\|LC1-014]] |
| Current implementation | J5 J6 J7 J1 |
| Action to close | CI renders run #24 (0bf9142) showed J5/J6/J7 wire entry facing INTO the board; [[LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180\|DEC-032]] rotates them 180 deg (pins 1/2 swapped, copper unchanged). J1 XT30 has no 3D model in the CI image: footprint body puts the mating face 0.67 mm from the left edge, pins 13 mm back. Re-render run #26 (6f85deb): wire entry faces the top edge, renders in 05_verification/renders/ |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12; renders CI #26 at 6f85deb, board checked identical copper vs f8acfba) |
