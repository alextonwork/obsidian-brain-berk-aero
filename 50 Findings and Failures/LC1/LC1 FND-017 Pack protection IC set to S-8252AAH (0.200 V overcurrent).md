---
aliases:
  - "LC1 FND-017"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-017 Pack protection IC set to S-8252AAH (0.200 V overcurrent)

**Board:** [[LC1]]  
**Record:** `FND-017` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | [[S-8252\|Pack protection IC]] set to S-8252AAH (0.200 V overcurrent) to match the [[LC paper design\|paper design]] [[LCP D38 Keep one IRLHS6342 and the S-8252AAH (0.200 V)\|D38]]; orderability of the AAH rank and the trip current with 2x [[MOSFET\|CSD17577Q3A]] in series not yet checked |
| Source | [[ABLIC S-8252 datasheet\|SRC-104]] product list; [[TI CSD17577Q3A datasheet\|SRC-114]] RDS(on); [[Berk launch controller paper design\|SRC-101]] [[LCP D38 Keep one IRLHS6342 and the S-8252AAH (0.200 V)\|D38]] |
| Requirements | [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V\|LC1-017]] |
| Current implementation | U1 S-8252AAH-M6T1U |
| Action to close | S-8252AAH-M6T1U in stock (Mouser 3,596, 2026-11-12). Trip about 0.200 V / (2 x 6.4 mOhm) = 15.6 A using the headline RDS(on); recheck at the actual gate drive |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
