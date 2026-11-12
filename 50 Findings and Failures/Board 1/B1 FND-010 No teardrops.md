---
aliases:
  - "B1 FND-010"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-010 No teardrops

**Board:** [[Board 1]]  
**Record:** `FND-010` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should |
| Audit item | - |
| Finding | No teardrops |
| Source / rule | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] |
| Requirements | - |
| Change made | [[B1 CHG-001 Teardrops\|CHG-001]] (done): 473 teardrop [[Copper pour\|zones]]; regenerated after [[B1 CHG-004 Charger PMID loop\|CHG-004]]: 472 |
| Evidence | audit/REWORK doc; rework/scripts/teardrops.py; [[DRC]] 0 |
| Evidence status | DRC executed; [[KiCad 7 versus KiCad 10\|KiCad 10]] load not seen ([[B1 UNK-010 KiCad 10 shows the scripted teardrops\|UNK-010]]) |
| Human acceptance | fix accepted (2026-11-12, review thread under bro's delegation) |
