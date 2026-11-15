---
aliases:
  - "B3 VER-B3-001"
tags:
  - verification
  - b3
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 VER-B3-001 check of B3-001 Netlist parity

**Board:** [[Board 3 gimbal board]]  
**Record:** `VER-[[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)|B3-001]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]] |
| Check | Netlist parity |
| Acceptance | [[Board generator pipeline\|check_net.py]] 0 mismatches |
| Implementation | board3/gen/check_net.py |
| Method | Script |
| Evidence | see ci_runs.md |
| Status | PENDING |
