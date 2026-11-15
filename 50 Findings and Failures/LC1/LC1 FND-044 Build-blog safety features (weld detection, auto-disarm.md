---
aliases:
  - "LC1 FND-044"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-044 Build-blog safety features (weld detection, auto-disarm

**Board:** [[LC1]]  
**Record:** `FND-044` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Build-blog safety features (weld detection, auto-disarm, fire as a held level, armed-continuity tone, no silent refusals, terminal error) checked against LC1 |
| Source | SRC-143 p.11-12; SRC-144 Custom Launch Controller; SRC-142 p.5,p.8; SRC-138 item 3 |
| Requirements | [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and\|LC1-001]]..008 |
| Current implementation | readbacks HSEN_R, LSGATE_R, FP_ADC, FM_ADC, SHUNT_ADC, FLT_R; PRESSED in LS AND gate; [[Status lamps\|HOT lamp]] from [[Hardware sequencer\|HS_EN]] |
| Action to close | No board change: the hardware already gives each inhibit a readback (TB 23-01 item 3), the fire is a held level in hardware (PRESSED in U10), and the key is in series with the fire supply. Firmware rows FW-07..FW-11 added |
| Status | ANALYSIS DONE 2026-11-14, no board change |
