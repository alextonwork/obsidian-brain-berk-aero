---
aliases:
  - "B3B VER-B3B-004-2"
tags:
  - verification
  - b3b
type: verification
cssclasses:
  - bk-verification
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B VER-B3B-004-2 check of B3B-004 Q3 turn-on inrush (FND-B15)

**Board:** [[Board 3 rev B servo board]]  
**Record:** `VER-[[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a|B3B-004]]-2` in [05_verification/verification_matrix.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/05_verification/verification_matrix.csv)

| Field | Value |
|---|---|
| Req_id | [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Check | Q3 turn-on inrush ([[B3B FND-B15 Q3 turn-on the 10 nF gate cap sets the gate ramp, not the\|FND-B15]]) |
| Acceptance | VBAT dip at DRV_EN rising small enough not to reset logic or blow F1; VS_IN rises without ringing above 10 V |
| Implementation | scope VBAT and VS_IN at DRV_EN rising with servos unplugged and with 4 servos |
| Method | Bench |
| Evidence | - |
| Status | PROPOSED |
