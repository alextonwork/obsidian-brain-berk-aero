---
aliases:
  - "B1 DEC-002"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-002 CAN transceiver is TJA1051T3 instead of TCAN1042V

**Board:** [[Board 1]]  
**Record:** `DEC-002` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[CAN bus\|CAN transceiver]] is TJA1051T/3 instead of TCAN1042V. |
| Why | It has VIO for 3.3 V logic and is in the stock [[KiCad 7 versus KiCad 10\|KiCad]] library. |
| Sources | [[VTVL Avionics architecture and interface spec\|SRC-001]] handoff |
| Requirements | [[B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1\|CAN-001]] |
| Status | AI-proposed. Used since rev A. |
