---
aliases:
  - "B2B DEC-253"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-253 The computer runs from its own 4S LiPo (12.0-16.8 V, 17.4 V

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-253` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The computer runs from its own 4S LiPo (12.0-16.8 V, 17.4 V [[LiHV cell\|LiHV]]) through this board. The supervisor MCU, [[CAN bus\|CAN transceiver]] and [[TF-Luna\|lidar]] run from [[Board 1]]'s 5 V (J1) only. The two supplies share ground at one place, this board |
| Why | The kit can draw 25 W; Board 1's 5 V port gives 9 W at most (1.80 A min limit). A 3S pack falls to 9.0 V at empty, right at the kit's 9 V minimum, so 4S. With the supervisor on Board 1's 5 V, the lidar altitude and the CAN link stay alive when the perception battery is flat or the computer hangs. One [[Ground loop\|ground tie]] on this board keeps computer [[Return current path\|return current]] out of Board 1's ground wires |
| Sources | [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] (5.2.3) |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
