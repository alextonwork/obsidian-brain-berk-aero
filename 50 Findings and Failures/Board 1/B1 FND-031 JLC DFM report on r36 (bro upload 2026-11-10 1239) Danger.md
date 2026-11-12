---
aliases:
  - "B1 FND-031"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-031 JLC DFM report on r36 (bro upload 2026-11-10 1239) Danger

**Board:** [[Board 1]]  
**Record:** `FND-031` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info (fab) |
| Audit item | - |
| Finding | [[JLC DFM]] report on r36 (bro upload 2026-11-10 12:39): Danger rows = pad [[Clearance\|spacing]] 0.04 mm (5), tht-to-smd 1.31 mm (17), [[Same-net via to pad spacing\|via-to-pad]] 0.02 mm (10), [[Solder mask dam\|mask bridge]] 0.01 mm (3), [[Solder mask\|mask]] opening exposing trace 0.04 mm (1), [[Silkscreen\|silk]]-to-pad 0.08 mm (8), silk-to-hole 0 mm (50), slot width 0.6 mm (4). No danger on [[Track width\|trace width]]/spacing, copper-to-edge, [[Annular ring\|annular ring]], unconnected items or drill connectivity |
| Source / rule | JLCDFM report (bro upload), 05_verification/jlcdfm_r36_2026-11-10.pdf; [[GSFC-STD-8001 QA requirements for PCBs\|SRC-007]] (fab package check) |
| Requirements | [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout\|MECH-001]] |
| Change made | no board change proposed. Own geometry check of r36: every pad pair and mask-opening pair closer than 0.06 mm is the same net (USB-C A/B pad pairs and multi-shape [[Pad size\|pads]] inside stock [[Footprint\|footprints]] U8/U9/U12/U13); every via within 0.1 mm of a pad is on the same net as that pad (0 different-net hits; includes the 7 residual [[Via\|vias]] of [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50\|FND-020]]); silk crosses 30 via holes (tented) and 0 pad holes, none from the [[B1 CHG-009 Silkscreen labels\|CHG-009]] labels; 0.6 mm slots are the stock HRO USB-C footprint ([[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50\|FND-020]]); tht-to-smd is an assembly-access rule, board is hand-assembled |
| Evidence | rework/scripts/dfm_r36_gap_check.py |
| Evidence status | executed: JLC DFM upload by bro (PCB DFM only, SMT DFM not run); geometry check in [[KiCad 7 versus KiCad 10\|KiCad 7]] pcbnew by Claude. Not checked item by item against JLC viewer coordinates (report has no coordinates) |
| Human acceptance | accepted, no board change (2026-11-12, review thread under bro's delegation); same classes as [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50\|FND-020]] |
