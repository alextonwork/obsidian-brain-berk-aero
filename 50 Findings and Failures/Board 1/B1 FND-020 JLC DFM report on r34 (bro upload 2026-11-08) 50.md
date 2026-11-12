---
aliases:
  - "B1 FND-020"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50

**Board:** [[Board 1]]  
**Record:** `FND-020` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Audit item | - |
| Finding | [[JLC DFM]] report on r34 (bro upload 2026-11-08): 50 [[Silkscreen\|silk]]-to-pad/hole dangers (labels overlapping), same-net [[Via\|vias]] 0.025-0.09 mm from [[Pad size\|pads]], 0.6 mm USB-C slots, 0.04 mm pad-spacing flag |
| Source / rule | JLCDFM report (bro upload) |
| Requirements | - |
| Change made | [[B1 CHG-006 JLC DFM cleanup\|CHG-006]] (done, r35): 15 vias moved; 43 labels moved, 16 hidden on silk (kept on F.Fab); 7 boxed-in vias left (GND@C28.2, CHG_BTST@C2.1/U8.1, CHG_SW@C2.2 x2, 5V_B2@TP12, PYRO1_MID@R42) as residuals, all tented; USB slot left (stock HRO footprint) |
| Evidence | 06_releases/CHANGES.md [[B1 CHG-006 JLC DFM cleanup\|CHG-006]]; rework/scripts/chg006*.py |
| Evidence status | executed in [[KiCad 7 versus KiCad 10\|KiCad 7]]: [[DRC]] 0 errors, silk on pad 0, parity 0; JLC DFM re-run on r35 pending |
| Human acceptance | accepted by bro 2026-11-08 ("accept vias"); JLC DFM on r35 reviewed: remaining dangers same-net or cosmetic |
