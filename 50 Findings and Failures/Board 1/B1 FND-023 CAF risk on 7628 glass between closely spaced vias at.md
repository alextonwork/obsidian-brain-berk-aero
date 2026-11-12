---
aliases:
  - "B1 FND-023"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-023 CAF risk on 7628 glass between closely spaced vias at

**Board:** [[Board 1]]  
**Record:** `FND-023` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info |
| Audit item | - |
| Finding | [[Conductive anodic filament\|CAF]] risk on [[JLC04161H-7628 stackup\|7628]] glass between closely spaced [[Via\|vias]] at different bias |
| Source / rule | [[Sood Building reliable PCBs lessons learned\|SRC-022]], [[Sood PCB quality metrics that drive reliability\|SRC-023]] |
| Requirements | - |
| Change made | board max ~13 V on pyro nets, hole [[Clearance\|spacing]] >= [[DRC]]; accepted as low risk |
| Evidence | - |
| Evidence status | analysis only |
| Human acceptance | accepted as low risk (2026-11-12, review thread under bro's delegation) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Sood PCB quality metrics that drive reliability#CAF and 7628 glass]]

## Related
- [[Sood PCB quality metrics that drive reliability]]
