---
aliases:
  - "LC1 FND-012"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-012 NFPA 1127 full text not read; launch-control rules taken

**Board:** [[LC1]]  
**Record:** `FND-012` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | [[Range safety codes\|NFPA 1127]] full text not read; launch-control rules taken from NAR code summaries only |
| Source | [[NAR safety codes\|SRC-111]]; [[NFPA 1127 Code for High Power Rocketry\|SRC-112]] |
| Requirements | [[LC1 LC1-009 Countdown dial sets the launch countdown; no position gives\|LC1-009]] |
| Current implementation | Countdown floor 10 s (exceeds NAR 5 s) |
| Action to close | NFPA 1127 / NAR HPR code (via Perplexity, nfpa.org + nar.org): interlock in series with launch switch, launch switch returns to OFF, 5 s countdown, 60 s misfire wait. LC1 exceeds all four (key + [[Key switch and ABORT\|ABORT]] in series, [[Dead-man LAUNCH button\|dead-man]] LAUNCH, 10 s minimum dial, 60 s lockout). Continuity [[Current limiting\|current limit]] and section numbers still not found; full text not read |
| Status | OPEN |
