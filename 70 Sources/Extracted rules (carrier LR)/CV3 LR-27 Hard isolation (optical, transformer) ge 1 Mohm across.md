---
aliases:
  - "CV3 LR-27"
tags:
  - rule
  - library-rule
  - cv3
type: rule
cssclasses:
  - bk-rule
boards:
  - "[[Carrier v3]]"
---

# CV3 LR-27 Hard isolation (optical, transformer) ge 1 Mohm across

**Board:** [[Carrier v3]]  
**Record:** `LR-27` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | HDBK-4001A §5.3, Table 3 |
| Rule (as written) | Hard [[Galvanic isolation\|isolation]] (optical, transformer) ≥ 1 MΩ across interfaces |
| Applies here | [[SYNC link Board 1 to box\|SYNC]] [[Optocoupler\|opto]] (done in v2), [[Ethernet\|Ethernet magnetics]] (PJRC kit) |
| Verification | Test 3 in the integration list |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Related
- [[NASA-HDBK-4001A Electrical grounding architecture]]
