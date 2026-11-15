---
aliases:
  - "B1 FND-037"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-037 Pyro lessons in SRC-033 (C1C3) two-stage arm+fire, gate

**Board:** [[Board 1]]  
**Record:** `FND-037` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | info |
| Audit item | - |
| Finding | Pyro lessons in SRC-033 (C1/C3): two-stage arm+fire, gate [[Pull-up resistor\|pull-downs]], [[Continuity sense\|continuity sense]], separate pyro battery, logic-level FETs |
| Source / rule | SRC-033 sec. C1 (pyro) and C3 (FET gate drive); [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] |
| Requirements | [[B1 PYRO-001 Two pyro channels powered from a separate 3S HV pack via\|PYRO-001]],[[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a\|PYRO-002]] |
| Change made | already in design (Q_ARM + Q_FIRE, 100k pull-downs, PYRO*_CONT, PYRO_ARMED_SENSE, J_PYRO_BATT1, J_PYRO_ARM1, [[MOSFET\|AO3400A]]). Does not close [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has\|FND-016]] / Gate 2 |
| Evidence | b1_4_pyro.kicad_sch |
| Evidence status | inspection-supported |
| Human acceptance | accepted as information only (2026-11-14, review thread, delegated by bro); [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has\|FND-016]] / Gate 2 stays OPEN |

## What this means
This only confirms the pyro circuit already follows the usual two-stage arm/fire pattern ([[Pyro channel]]); it does not replace the human pyro review, which stays open ([[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has|FND-016]]).
