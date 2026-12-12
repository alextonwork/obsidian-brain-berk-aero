---
aliases:
  - "B2B VER-REQ-B2B-003"
tags:
  - verification
  - b2b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B VER-REQ-B2B-003 check of REQ-B2B-003 Battery path copper at the 5 A fuse

**Board:** [[Board 2 rev B perception board]]  
**Record:** `VER-[[B2B REQ-B2B-003 Switch a 9-17.4 V perception battery to the computer; carry|REQ-B2B-003]]` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B2B REQ-B2B-003 Switch a 9-17.4 V perception battery to the computer; carry\|REQ-B2B-003]] |
| Check | Battery path copper at the 5 A fuse rating (tools/trace_check, [[Trace current capacity\|IPC-2221]], 10 C rise) |
| Kind | executed (analysis, local run 2026-11-30) |
| Result | PASS: 0 flags; 3.0 mm trunk, 11.6 mOhm copper J7 to J8 plus 2 FETs and the shunt |
| Evidence | 02_design/trace_rules.json; ci_runs.md |
