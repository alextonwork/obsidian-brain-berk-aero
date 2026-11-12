---
aliases:
  - "LC1 FND-037"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-037 R-13 fire copper is 0.8 mm; Q4 source leg runs on In2 (0.5

**Board:** [[LC1]]  
**Record:** `FND-037` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | R-13: fire copper is 0.8 mm; Q4 source leg runs on In2 (0.5 oz inner on [[JLC04161H-7628 stackup\|JLC04161H-7628]]) |
| Source | SRC-131 R-13; [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | SHUNT_P Q4 leg |
| Action to close | [[LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a\|DEC-027]]: Q4 leg copied onto B.Cu (0.8 mm) in parallel with In2. Rest of the loop is outer 1 oz, fine for a 1 s pulse |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
