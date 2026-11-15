---
aliases:
  - "B3B DEC-321"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-321 High-current copper is drawn by hand

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-321` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | High-current copper is drawn by hand (`gen/power_copper.py`), not routed: F.Cu polygons for BAT_RAW, BAT_F, VBAT (plus a skirt carrying D2, C9, C10), VBAT_SW, VS_IN (centre and under each buck), VSA, VSB; In2 split planes VS_IN, VBAT, VSA, VSB and V3V3 under the logic; In1 is unbroken GND. 0.6/0.3 mm [[GND stitching vias\|stitching vias]] (~1 A each) between F.Cu and In2: 13 on VBAT, 12 + 24 on VS_IN, 12 per rail. Current-carrying [[Pad size\|pads]] (J4–J8, F1, Q2, Q3, R6, L1, L2) connect solid, not through [[Thermal relief\|thermal spokes]]. Each buck: input caps straddle the [[Switch node\|switch node]], SW leaves the pin at 0.34 mm (pin width) and widens to 1.0 mm between the input-cap pads, GND and AGND pins go straight out to their own In1 [[Via\|vias]]. Small pads on the plane nets (dividers, [[Decoupling capacitor\|decoupling]]) get their own via into their In2 plane before routing. Hand-drawn 0.25 mm sense tracks: INA180 pins 3/4 run straight to the inner corners of the shunt pads (Kelvin), and each buck's R_top/CFF node runs to its inductor output pad. Router-only keepouts cover the F.Cu polygons so no foreign track can split them. The router keeps 0.3 mm from every polygon |
| Why | [[Freerouting]] lays tracks only and would neck a 6 A path to 0.2 mm. ECSS limits track rise to 10 °C (shall) / 5 °C (should); the polygons are sized for the 6.2 A continuous battery current (03_analysis/power_budget.md). Smallest input [[Hot loop\|hot loop]] and a short switch node are TI's and Bhargava's first layout rules for a buck |
| Sources | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] §13.6.2 a/b, Annex D; [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] sec. 10.1–10.2 (layout guidelines and example); [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]] (buck EMI vs layout); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 2.3 ([[Return current path\|return paths]]) |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
