---
aliases:
  - "B3 FND-304"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-304 AP2112 output capacitor requirement taken from the typical

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-304` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | AP2112 output capacitor requirement taken from the typical application (1 uF ceramic); datasheet not fetched |
| Source | [[B3 SRC-308 AP2112 600 mA LDO; KiCad symbol Regulator_LinearAP2112K-3.3\|SRC-308]] |
| Req_ids | [[B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)\|B3-004]] |
| Current implementation | 1 uF + 10 uF on each [[LDO]] output |
| Action to close | Confirm min/max output capacitance in the Diodes datasheet |
| Status | OPEN |
