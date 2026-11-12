---
aliases:
  - "B1 FND-016"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has

**Board:** [[Board 1]]  
**Record:** `FND-016` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | process |
| Audit item | - |
| Finding | Pyro/recovery is a hazardous function; failure behavior has not been approved by an experienced reviewer |
| Source / rule | workflow Gate 2 safety boundary |
| Requirements | [[B1 SYS-002 Pyro control stays on Board 1 and is never reachable over\|SYS-002]],[[B1 PYRO-001 Two pyro channels powered from a separate 3S HV pack via\|PYRO-001]]..006 |
| Change made | none |
| Evidence | [[Gate status\|GATE_STATUS.md]] |
| Evidence status | OPEN (blocked by [[B1 UNK-009 Who is the experienced reviewer for the pyrorecovery\|UNK-009]]) |
| Human acceptance | NOT ACCEPTED. Stays OPEN: delegation of gates (bro 2026-11-12) does not make the AI reviewer the experienced human reviewer the safety boundary asks for. Live pyro stays blocked; [[Dummy load\|dummy loads]] only |
