---
aliases:
  - "LC1 FND-043"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-043 MSFC no pulses = 1 V for = 50 us on the EED during

**Board:** [[LC1]]  
**Record:** `FND-043` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | MSFC: no pulses >= 1 V for >= 50 us on the EED during switching (power on/off, arm). LC1 has not been measured; the continuity step at ARM (~1.5 V into an [[igniter]], 1.6 mA limited) is the [[LC1 FND-024 Continuity monitor open-circuit voltage at the pad\|FND-024]] deviation |
| Source | SRC-139 sec 3.9.1 p.15; [[LC1 FND-024 Continuity monitor open-circuit voltage at the pad\|FND-024]] |
| Requirements | [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire\|LC1-007]] |
| Current implementation | [[Dead bus fire path\|fire path]] |
| Action to close | Proposed bench test LC1-021: scope PAD_P-PAD_N on a 1 ohm dummy through power on/off, key, abort, USB plug/unplug, charger; anything other than the known continuity step is a finding |
| Status | OPEN (proposed test) |
