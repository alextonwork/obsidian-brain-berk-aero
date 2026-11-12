---
aliases:
  - "CV3 LR-40"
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

# CV3 LR-40 Derating shall be specified for each part type and analysed

**Board:** [[Carrier v3]]  
**Record:** `LR-40` in [01_references/LIBRARY_REVIEW.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/01_references/LIBRARY_REVIEW.md)

| Field | Value |
|---|---|
| Source / section | 8739.10 §5.3.1 |
| Rule (as written) | [[Derating]] shall be specified for each part type and analysed |
| Applies here | Cap voltage, resistor power, [[LDO]] [[Junction temperature\|junction temperature]]. Numbers: PROPOSED 50 % of rated voltage for caps (stricter than the EEE-INST-002 ceramic factor 0.60 quoted by the [[Board 1]] thread, [[NASA EEE-INST-002 parts selection and derating\|SRC-032]]); bro to confirm ([[CV3 UNK-007 Derating limits\|UNK-007]]) |
| Verification | `03_analysis/derating.md` |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-STD-8739.10 EEE parts assurance#Derating must be specified and analysed (5.3.1)]]

## Related
- [[NASA-STD-8739.10 EEE parts assurance]]
