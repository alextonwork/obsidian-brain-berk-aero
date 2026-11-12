---
aliases:
  - "LC1 FND-023"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-023 MLCC flexthermal cracking risk for large chips near edges

**Board:** [[LC1]]  
**Record:** `FND-023` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[MLCC]] flex/thermal cracking risk for large chips near edges, holes and screw terminals |
| Source | [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] p.31, p.63 sec 8.1 |
| Requirements | [[LC1 LC1-015 All SMD parts on top; THT parts hand-soldered\|LC1-015]] |
| Current implementation | C8 C9 C10 C12 C13 ([[Package types\|1206]]), C28 (1210) |
| Action to close | C28 is [[C0G dielectric\|C0G]] with flexible termination, 35 mm from edges. 1206 parts are >= 11 mm from an edge and >= 24 mm from holes and terminals. Hand-solder rules in 01_references/LIBRARY_REVIEW.md |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Larger chips crack more (1210 rule of thumb)]]

## Related
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
