---
aliases:
  - "LC1 DEC-013"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-013 4 layers In1 and In2 are solid GND, top and bottom have GND

**Board:** [[LC1]]  
**Record:** `DEC-013` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | 4 layers: In1 and In2 are solid GND, top and bottom have GND pours after routing. Buck input cap sits at VIN/GND of U3 |
| Why | Short [[Return current path\|return paths]] for the [[SPI]] cables and the buck [[Hot loop\|hot loop]] |
| Sources | [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]]; [[TI SCAA082A High speed layout guidelines\|SRC-013]]; [[TI TPS62177 buck datasheet\|SRC-103]] (layout) |
| Status | PROPOSED |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SCAA082A High speed layout guidelines#Do not split ground planes or route over a gap]]

## Related
- [[TI SCAA082A High speed layout guidelines]]
