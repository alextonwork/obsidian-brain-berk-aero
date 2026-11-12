---
aliases:
  - "LC1 DEC-032"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180

**Board:** [[LC1]]  
**Record:** `DEC-032` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | J5 (KEY NO), J6 ([[Key switch and ABORT\|ABORT]] NC) and J7 (PAD LEADS) rotated 180 deg about their pad midpoints so the wire entry faces the top board edge. Pin numbers 1/2 swapped in `design.py` with the rotation so every pad keeps the net its copper already had (J5: 1 KEY_SENSE, 2 FUSED; J6: 1 VINT, 2 KEY_SENSE; J7: 1 PAD_N, 2 PAD_P). [[LC1 DEC-025 KEY_SENSE (key NO to abort NC, carries all fire current) is\|DEC-025]] / [[LC1 FND-025 R-01 all fire current ran through 9.6 mm of 0.2 mm track on\|FND-025]] quote the new pin numbers with a note. J7 and [[LCP D3 One hardware count timer (74HC4060, Q14) gives COUNT_OK\|D3]] reference text moved clear of the new J7 [[Board outline\|outline]] |
| Why | [[LC1 FND-014 Terminal block and XT30 orientation (wire entry toward\|FND-014]]: the CI 3D renders (run #24, iso views from both long edges) showed the wire openings facing into the board and the solid back toward the edge, so the wires would have had to cross the board. The terminals are non-polar (key contact, abort contact, [[igniter]] leads), so the pin swap changes no function. Body now sits 2.2 to 12.0 mm from the edge (was 1.6 to 11.4). Local [[DRC]]: no new courtyard, clearance or unconnected items; silk_edge 6 to 3 |
| Sources | SRC-137 (3D model / footprint); [[ECSS-Q-ST-70-61C High reliability assembly\|SRC-015]] (THT terminal assembly, background) |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
