---
aliases:
  - "LC1 DEC-021"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-021 Placement the bulk caps on U2 SYS, PMID, VBUS and REGN, U3

**Board:** [[LC1]]  
**Record:** `DEC-021` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Placement by noise and function\|Placement]]: the [[Bulk capacitance\|bulk caps]] on U2 SYS, [[PMID capacitor loop\|PMID]], VBUS and REGN, U3 input and output, and U5 [[Key switch and ABORT\|VINT]] are placed right after their IC and aimed at that IC's own pins ([[Board generator pipeline\|gen_pcb.py]] HOT_NETS). Result: SYS caps 3.1 and 4.8 mm, PMID 3.8 mm, U3 output 3.1 mm (was 10.9), U5 VINT 5.2 mm (was 13.8), centre to nearest pin |
| Why | The boost output loop and the buck input loop carry pulsed current. Their capacitors must be the first parts placed, close to the IC, with short and wide connections |
| Sources | [[TI SLVA773 Five steps to a good boost layout\|SRC-004]] step 1 p.1, step 3 p.3; [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]]; [[TI BQ25886 datasheet\|SRC-105]] layout section |
| Status | PROPOSED |
