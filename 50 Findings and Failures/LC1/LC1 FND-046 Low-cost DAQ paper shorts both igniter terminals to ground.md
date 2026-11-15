---
aliases:
  - "LC1 FND-046"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-046 Low-cost DAQ paper shorts both igniter terminals to ground

**Board:** [[LC1]]  
**Record:** `FND-046` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Low-cost DAQ paper shorts both [[igniter]] terminals to ground with a de-energized relay when not firing; LC1 does not short the pad when SAFE |
| Source | SRC-146 p.5; [[LC1 FND-022 NASA firing-circuit guidance asks for shielded firing leads\|FND-022]] |
| Requirements | [[LC1 LC1-018 Fire output terminals have a bidirectional TVS and a\|LC1-018]] |
| Current implementation | J7 |
| Action to close | No board change: same question as [[LC1 FND-022 NASA firing-circuit guidance asks for shielded firing leads\|FND-022]], closed by the shorting-clip procedure; a shorting relay would also block the [[Continuity sense\|continuity check]]. Reaffirmed |
| Status | ANALYSIS DONE 2026-11-14, no board change |
