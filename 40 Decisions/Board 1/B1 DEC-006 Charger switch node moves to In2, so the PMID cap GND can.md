---
aliases:
  - "B1 DEC-006"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-006 Charger switch node moves to In2, so the PMID cap GND can

**Board:** [[Board 1]]  
**Record:** `DEC-006` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Charger [[Switch node\|switch node]] moves to In2, so the [[PMID capacitor loop\|PMID]] cap GND can join pin 15 on F.Cu. |
| Why | Datasheet §11.1 steps 1 and 5, Fig. 11-2/11-3. |
| Sources | [[TI BQ25622 datasheet\|SRC-002]], [[Bhargava 2011 Buck converter EMI reduction by layout\|SRC-005]], [[TI BQ25620 BQ25622 EVM user guide\|SRC-020]] |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]], [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]] |
| Status | AI-proposed, implemented in [[B1 CHG-004 Charger PMID loop\|CHG-004]] (r33). Not reviewed. |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Bhargava 2011 Buck converter EMI reduction by layout#Flat loop over a ground plane radiates least]]

## Related
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
