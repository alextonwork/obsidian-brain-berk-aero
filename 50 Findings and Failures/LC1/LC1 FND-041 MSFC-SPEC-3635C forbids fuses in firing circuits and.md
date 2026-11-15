---
aliases:
  - "LC1 FND-041"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-041 MSFC-SPEC-3635C forbids fuses in firing circuits and

**Board:** [[LC1]]  
**Record:** `FND-041` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | disclose |
| Finding | MSFC-SPEC-3635C forbids fuses in firing circuits and watchdogs that disable firing; LC1 has F1 (8 A) in the [[Dead bus fire path\|fire path]] and [[Window watchdog\|TPS3430]] gating [[Hardware sequencer\|HS_EN]]/LS_GATE |
| Source | SRC-139 sec 3.9.2 p.17-18; SRC-138 items 1-3 |
| Requirements | [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and\|LC1-001]]..006 |
| Current implementation | F1, [[TLV62569\|U11]] |
| Action to close | Proposed: no change. Both rules protect flight fail-to-fire reliability; on a ground static fire a fail-to-fire is the safe outcome (wait, safe, re-approach) and F1/U11 are protections against inadvertent or runaway fire. Needs a deviation decision by bro / review thread; Claude does not approve it. Review thread 2026-11-14: tie any deviation to a written misfire procedure: a fuse blow, [[eFuse]] latch or watchdog cut mid-pulse can leave a heated, unfired [[igniter]], so treat every failed fire as a hangfire (key off, wait, shorting clip on before approach). Filed under Gate 2 / [[LC1 FND-016 Independent reviewer must check fire-path failure behavior\|FND-016]] for the human pyro reviewer, not for an AI thread to accept |
| Status | OPEN (Gate 2 / [[LC1 FND-016 Independent reviewer must check fire-path failure behavior\|FND-016]]: human reviewer decides) |
