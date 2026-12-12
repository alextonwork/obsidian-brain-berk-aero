---
aliases:
  - "B1 FND-022"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-022 Assembly can crack MLCCs (board flex, thermal shock) and

**Board:** [[Board 1]]  
**Record:** `FND-022` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should (process) |
| Audit item | - |
| Finding | Assembly can crack [[MLCC\|MLCCs]] ([[Board flex\|board flex]], thermal shock) and flux residue drives [[Electrochemical migration\|electrochemical migration]]; bro hand-assembles on a hot plate |
| Source / rule | [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] sec. 8.1, [[Teverovsky Cracking failures in ceramic capacitors and screening\|SRC-025]], [[Sood Building reliable PCBs lessons learned\|SRC-022]] (ECM) |
| Requirements | [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]],[[B1 PYRO-004 FET self-test 330k pull-up from PYRO_ARMED_12V to FET\|PYRO-004]] |
| Change made | assembly rules for [[Bring-up procedure\|bring-up]]: preheat with the board, cool naturally (no fan, <=2-3 C/s), iron <=30 W on the pad not the cap, no board flex (standoffs, no prying), clean flux with IPA after soldering |
| Evidence | - |
| Evidence status | not executed (process) |
| Human acceptance | adopted as assembly rules (2026-11-12, review thread under bro's delegation) |

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Hand-soldering rules for MLCCs (8.1)]]

## Related
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
