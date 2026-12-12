---
aliases:
  - "B2B DEC-251"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-251 The rev B PCB is a supervisor and perception-battery switch

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-251` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The rev B PCB is a supervisor and perception-battery switch board. The AI computer, cameras and thermal [[Prepreg and core\|core]] are bought modules connected by cables. Nothing faster than 1 Mbit/s CAN runs on this PCB |
| Why | A custom Jetson carrier needs a 260-pin SO-DIMM connector, 6 or more layers with controlled impedance, MIPI CSI and USB 3 routing. That is a different class of board from the five built so far and would be the first of its kind to debug. The NASA small-satellite lessons say to avoid non-standard stackups and to prototype hard sub-circuits before committing a full board. A bought carrier is tested hardware, and the socketed-computer vibration risk leaves the PCB |
| Sources | [[B2B SRC-265 Detailed Design and Analysis Electrical Board Layout best\|SRC-265]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]], [[B2B SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]], [[NASA SpaceCube life cycle analysis (physics of failure)\|SRC-012]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
