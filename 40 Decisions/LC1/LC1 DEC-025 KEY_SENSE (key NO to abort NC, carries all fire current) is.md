---
aliases:
  - "LC1 DEC-025"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-025 KEY_SENSE (key NO to abort NC, carries all fire current) is

**Board:** [[LC1]]  
**Record:** `DEC-025` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | KEY_SENSE (key NO to abort NC, carries all fire current) is one 1.5 mm F.Cu track straight from J5 pin 1 to J6 pin 2 (pin numbers since [[LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180\|DEC-032]]; J5 pin 2 to J6 pin 1 when written). R21 (100k sense) is a 0.6 mm branch off it. New `.kicad_dru` rule "FIRE min width": every FIRE net-class track at least 0.6 mm, except pin stubs inside U5/U2/Q1/Q2/[[LCP D6 ABORT press-and-release test at every arming instead of\|D6]] ([[LC1 DEC-015 Fine-pitch fire pins (U5 0.65 mm, Q1Q2 SON, Q4Q5 SOT-23)\|DEC-015]]) and SHUNT_P (Kelvin sense, [[LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a\|DEC-027]]) |
| Why | Review R-01: the router had joined J5.2 and J6.1 (old numbering) only through R21's pad and 9.6 mm of 0.2 mm track (27 mOhm, likely to fuse on a 1 s pulse). [[DRC]] missed it because the board minimum is 0.15 mm. The rule was tested on a copy with KEY_SENSE thinned to 0.3 mm: DRC reports it |
| Sources | SRC-131 R-01; [[TI TPS2663x eFuse datasheet\|SRC-102]] (ILIM 4.81 A); [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] (conductor width rules) |
| Status | PROPOSED |
