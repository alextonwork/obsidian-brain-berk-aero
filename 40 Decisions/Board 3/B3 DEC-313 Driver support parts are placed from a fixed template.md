---
aliases:
  - "B3 DEC-313"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-313 Driver support parts are placed from a fixed template

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-313` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Driver support parts are placed from a fixed template around each [[TMC2300]]: VS 100 nF between the A1 and B1 phase traces, each 1.5 Ω sense resistor between its two phase traces, 10 µF VS bulk outboard of R_BRB, 1V8 100 nF to the right of the driver, VIO 100 nF under the logic side, every pad 1 facing the driver. The GND pins (9, 14, and 5/6 when strapped low) get a locked 0.2 mm stub straight onto the exposed pad. GND leaves the 0.4 mm PWR [[Netclass\|net class]]. A 0.4 mm [[Keepout rule area\|keepout]] strip runs along the board edge for tracks and [[Via\|vias]] |
| Why | Pass 1 with greedy [[Placement by noise and function\|placement]] left 44 unconnected: no escape path at 0.4 mm pitch, and a 0.4 mm GND class cannot leave 0.4 / 0.5 mm-pitch [[Pad size\|pads]] with 0.2 mm clearance. The stub keeps 0.2 mm to the neighbouring pins. The edge strip enforces the 0.3 mm copper-to-edge rule that [[Freerouting]] does not see |
| Sources | [[B3 SRC-301 TMC2300 datasheet (low-voltage stepper driver)\|SRC-301]] sec. 20.3 (layout: caps at pins, sense resistor GND not shared); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 2.3 ([[Return current path\|return path]]); [[TI SLVA773 Five steps to a good boost layout\|SRC-004]] step 1 ([[Hot loop\|hot loop]] first) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
