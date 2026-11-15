---
aliases:
  - "B3B VER-B3B-001"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-001 check of B3B-001 Netlist parity

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)|B3B-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)\|B3B-001]] |
| Check | Netlist parity |
| Acceptance | [[Board generator pipeline\|check_net.py]] 0 mismatches |
| Implementation | board3b/gen/check_net.py |
| Method | Script |
| Evidence | local run 2026-11-14: 87 design nets / 0 mismatches |
| Status | EXECUTED (local) |
