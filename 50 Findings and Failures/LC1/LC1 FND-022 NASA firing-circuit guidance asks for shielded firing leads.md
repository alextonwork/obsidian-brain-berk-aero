---
aliases:
  - "LC1 FND-022"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-022 NASA firing-circuit guidance asks for shielded firing leads

**Board:** [[LC1]]  
**Record:** `FND-022` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | safety |
| Finding | NASA firing-circuit guidance asks for shielded firing leads and a safety [[Shorting plug\|shorting plug]]; LC1 leads are twisted but unshielded and the pad terminals are not shorted when SAFE |
| Source | [[NASA LaRC pyro firing circuit design\|SRC-129]] sec 5.3.1, fn 2, 5.3.29, 5.3.34, 5.3.42; [[AFSPCMAN 91-710 Vol 3 range safety\|SRC-128]] 13.3.3.1; [[Berk launch controller paper design\|SRC-101]] [[LCP D53 POWER switch is not in the fire path; Fig. 1 corrected. One\|D53]]; [[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The\|DEC-014]] |
| Requirements | [[LC1 LC1-018 Fire output terminals have a bidirectional TVS and a\|LC1-018]] |
| Current implementation | J7 PAD LEADS |
| Action to close | No board change: four series inhibits (key, abort, [[eFuse]], low side) exceed the two-inhibit minimum ([[NASA LaRC pyro firing circuit design\|SRC-129]] 5.3.1). [[Static bleed]] 100k each side to GND is inside the 10k-100k range ([[AFSPCMAN 91-710 Vol 3 range safety\|SRC-128]] 13.3.1.6). Procedure (bro OK 2026-11-12): shorting clip on the [[igniter]] leads until the pad is cleared; twisted pair is acceptable for a short pigtail ([[NASA LaRC pyro firing circuit design\|SRC-129]] fn 2), shielded twisted pair for long runs ([[AFSPCMAN 91-710 Vol 3 range safety\|SRC-128]] 13.3.3.1); no-volts then resistance check before connecting ([[NASA LaRC pyro firing circuit design\|SRC-129]] 5.3.42) |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
