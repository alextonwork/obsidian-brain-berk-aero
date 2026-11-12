---
aliases:
  - "LC1 LC1-006"
tags:
  - requirement
  - lc1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[LC1]]"
---

# LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A

**Board:** [[LC1]]  
**Record:** `LC1-006` in [00_requirements/requirements.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Fire current limited to about 4.8 A; [[All-fire and no-fire current\|all-fire]] budget 2.0 A met at 6.8 V cold, 2.6 ohm loop |
| Source | spec [[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM\|D23]]/[[LCP D27 Headline fire current is the countdown-abort corner (6.8 V\|D27]] ([[Berk launch controller paper design\|SRC-101]]), [[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP\|DEC-002]] |
| Acceptance | ILIM 4.81 A +/-7 %; loop current >= 2.0 A in worst corner |
| Verification method | Analysis + test ([[Dummy load\|dummy load]]) |
| Status | BASELINE (review thread, delegated by bro, 2026-11-12) |
