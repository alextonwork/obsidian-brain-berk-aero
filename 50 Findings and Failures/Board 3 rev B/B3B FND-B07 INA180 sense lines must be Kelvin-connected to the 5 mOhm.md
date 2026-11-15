---
aliases:
  - "B3B FND-B07"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B07 INA180 sense lines must be Kelvin-connected to the 5 mOhm

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B07` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | INA180 sense lines must be Kelvin-connected to the 5 mOhm shunt, or the copper in series reads as extra resistance (~5-10 % high) |
| Source | [[B3B SRC-318 INA180 current-sense amplifier, gain 50 VV\|SRC-318]] |
| Req_ids | [[B3B B3B-006 Measure the servo battery voltage, the servo supply current\|B3B-006]] |
| Current implementation | Fixed in layout 2026-11-14: U8 sits above R6 and two hand-drawn 0.25 mm tracks run from pins 3/4 to the inner corners of the shunt [[Pad size\|pads]] (power_copper.py, [[B3B DEC-321 High-current copper is drawn by hand\|DEC-321]]) |
| Action to close | Review thread to confirm; firmware still calibrates the gain once with a known load |
| Status | CLOSED (2026-11-14, review thread, delegated by bro): no VS_IN via within 2.0 mm of U8 pin 4 on 66277e5, Kelvin track intact; gain calibration stays firmware item B3B-FW-06 |
