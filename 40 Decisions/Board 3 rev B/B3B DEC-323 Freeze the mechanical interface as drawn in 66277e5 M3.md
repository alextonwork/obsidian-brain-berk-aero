---
aliases:
  - "B3B DEC-323"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-323 Freeze the mechanical interface as drawn in 66277e5 M3

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-323` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-15 |
| Decision | Freeze the mechanical interface as drawn in 66277e5: [[Mounting holes\|M3 holes]] H1-H4 at (21.0, 3.6), (21.0, 32.4), (154.4, 3.6), (154.4, 32.4) mm; 42.9 mm bore assumed; the airframe mount is designed to the board (`HUNTER_MECH_NOTE.md`, board top surface ~8 mm below the tube centreline for plug headroom). Servo model left open within limits: 6 V, stall ≤ 3 A |
| Why | Bro, 2026-11-15 (project chat): "As for [[Board 2 perception board\|board 2]] and 3, I think hunter can just work around it if we tell him that's how the circuits will be. Make sure all are ready to order." No board change, so the [[Gerber files\|Gerbers]] and their sha256 are unchanged |
| Sources | [[NASA SpaceCube life cycle analysis (physics of failure)\|SRC-012]], [[ECSS-Q-ST-70-61C High reliability assembly\|SRC-015]] (staking of heavy parts, in the note); geometry from the board file; chord/headroom arithmetic in HUNTER_MECH_NOTE.md (estimated connector heights, not measured) |
| Status | DECIDED by bro (2026-11-15, project chat) |
