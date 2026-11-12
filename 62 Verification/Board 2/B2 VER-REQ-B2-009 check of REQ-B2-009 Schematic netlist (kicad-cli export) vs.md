---
aliases:
  - "B2 VER-REQ-B2-009"
tags:
  - verification
  - b2
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 perception board]]"
---

# B2 VER-REQ-B2-009 check of REQ-B2-009 Schematic netlist (kicad-cli export) vs

**Board:** [[Board 2 perception board]]  
**Record:** `VER-[[B2 REQ-B2-009 DRCERC clean in KiCad 10.0.8 (CI) and JLC capability|REQ-B2-009]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2 REQ-B2-009 DRCERC clean in KiCad 10.0.8 (CI) and JLC capability\|REQ-B2-009]] |
| Check | Schematic netlist ([[DRC\|kicad-cli]] export) vs [[Board generator pipeline\|design.py]] |
| Kind | executed (CI-local [[KiCad 7 versus KiCad 10\|KiCad 7]]) |
| Result | PASS: 50 nets 0 mismatches |
| Evidence | gen/check_net.py |
