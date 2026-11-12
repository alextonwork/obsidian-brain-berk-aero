---
aliases:
  - "LC1 FND-025"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-025 R-01 all fire current ran through 9.6 mm of 0.2 mm track on

**Board:** [[LC1]]  
**Record:** `FND-025` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | safety |
| Finding | R-01: all fire current ran through 9.6 mm of 0.2 mm track on KEY_SENSE (J5.2 to J6.1 via R21 pad; J5.1 to J6.2 after the [[LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180\|DEC-032]] pin renumbering); about 27 mOhm and a fusing estimate near 2 A for 1 s |
| Source | SRC-131 R-01; [[TI TPS2663x eFuse datasheet\|SRC-102]] ILIM; [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] |
| Requirements | [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch\|LC1-005]] |
| Current implementation | J5 J6 R21 KEY_SENSE |
| Action to close | [[LC1 DEC-025 KEY_SENSE (key NO to abort NC, carries all fire current) is\|DEC-025]]: J5.1 to J6.2 (pin numbers since [[LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180\|DEC-032]]; J5.2 to J6.1 before) is now one 1.5 mm F.Cu track (about 3.6 mOhm calculated); R21 is a 0.6 mm branch. New [[DRC]] rule 'FIRE min width' (0.6 mm, fine-pitch stubs exempt) catches a repeat: tested by thinning KEY_SENSE on a copy, [[KiCad 7 versus KiCad 10\|KiCad]] flagged it |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |

## What this means
The [[Dead bus fire path|fire path]] is only as strong as its thinnest copper. A generated board can pass DRC with a 0.2 mm neck in a 5 A path, so the review solved the net as a resistor network between its real terminals. See [[Key switch and ABORT]].
