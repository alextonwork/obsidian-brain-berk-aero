---
aliases:
  - "power-budget"
tags:
  - power
  - analysis
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Power budget

> [!abstract] Definition
> A table of every load's typical and peak current on each rail, used to size regulators, switches, traces and batteries.

## On our boards

![[pbud_lc1_pcb.png]]
**LC1 PCB.** The V3V3 net (green) fanning out from U3 (TPS62177) to the consumers in the budget.

![[pbud_lc1_sch.png]]
**LC1 schematic.**

![[power_budget_lc1_peak.gif]]
**GIF.** Peak 3.3 V budget from spec/loads.yaml: lamps and buzzer dominate.

## How it works (3 layers of "how?")

- **How?** List each board/part with typ and peak current.

  - **And how does that work?** Sum per rail and convert to battery current with efficiency.

    - **And how does that work?** Compare against every limit in the chain (IC limits, [[BATFET|BATFET OCP]], inductor [[Inductor saturation|Isat]], trace capacity, battery C-rating).

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]]\'s 3.13 A estimated peak exactly equalled the boost design point (3.1 A) — no margin.

  - **But why?** The budget exposed the BATFET problem ([[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A|B1 FND-004]]).

    - **But why?** Because [[Board 2 perception board|Boards 2/3]] do not exist, it is an estimate to re-measure ([[B1 UNK-002 Board 23 real 5 V current|B1 UNK-002]]).

| Board | Typ | Peak |
|---|---|---|
| Board 1 | 0.17 A | 0.37 A |
| Board 2 | 0.82 A | 1.58 A |
| [[Board 3 gimbal board\|Board 3]] | 0.59 A | 1.19 A |
| **Total 5V_SYS** | **1.58 A** | **3.13 A** |

## Related
- [[BATFET]]
- [[Boost converter]]
- [[Energy budget]]
