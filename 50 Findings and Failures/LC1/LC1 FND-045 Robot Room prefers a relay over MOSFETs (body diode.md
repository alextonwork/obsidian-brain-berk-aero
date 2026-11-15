---
aliases:
  - "LC1 FND-045"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-045 Robot Room prefers a relay over MOSFETs (body diode

**Board:** [[LC1]]  
**Record:** `FND-045` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Robot Room prefers a relay over [[MOSFET\|MOSFETs]] (body diode conducts if the source is reversed) and holds MCU supply with 330 uF during the fire |
| Source | SRC-142 p.2-3, p.8 |
| Requirements | [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A\|LC1-006]] |
| Current implementation | Q4-Q7, [[LCP D22 Lamps run at 5 mA from high-efficiency 2 mA-class LEDs\|D22]], [[LCP D3 One hardware count timer (74HC4060, Q14) gives COUNT_OK\|D3]], J1 |
| Action to close | No board change: pack is on a polarized [[Arming plug\|XT30]] with the [[S-8252]]/CSD17577 pack switch; an external voltage on the pad leads is clamped by [[LCP D22 Lamps run at 5 mA from high-efficiency 2 mA-class LEDs\|D22]] PMEG4030ER and [[LCP D3 One hardware count timer (74HC4060, Q14) gives COUNT_OK\|D3]] [[TVS diode\|SMBJ10CA]]; an MCU brown-out drops FIRE_CMD/FIRE_REQ (100k [[Pull-up resistor\|pull-downs]]) and stops the fire, the safe direction. Its 200 ms pulse lighting 0.72 ohm Estes [[igniter\|igniters]] supports, but does not close, [[LC1 FND-030 R-06 with MODE open, TPS26636 limits for 129-202 ms then\|FND-030]] |
| Status | ANALYSIS DONE 2026-11-14, no board change |
