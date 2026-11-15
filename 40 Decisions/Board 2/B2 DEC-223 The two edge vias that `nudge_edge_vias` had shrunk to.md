---
aliases:
  - "B2 DEC-223"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-223 The two edge vias that `nudge_edge_vias` had shrunk to

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-223` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The two edge [[Via\|vias]] that `nudge_edge_vias` had shrunk to 0.5/0.2 mm (GND and LID_MUX, design y 51.17) are 0.6/0.3 mm like the other 104, centred at design y 51.1975 between the LID_TX track (0.2025 mm gap) and the 0.5 mm edge line (0.5025 mm gap); `gen/via03.py` |
| Why | Library lesson [[B2 SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]] sec. C3 (SDG #273, 23:00-23:27): holes under 0.3 mm can add cost; independent review 2026-11-14: JLC multilayer free tier is a 0.3 mm hole. [[KiCad 7 versus KiCad 10\|KiCad 7]] local [[DRC]]: 0 copper errors (only library-path items). Copper change after [[Gate status\|Gate 5]], so Gate 5 must be re-closed by the review thread |
| Sources | [[B2 SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]], [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] (8.4 l), [[B2 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] |
| Status | ACCEPTED 2026-11-14 (review thread, delegated by bro; its pcbnew diff vs 00e1a00: only the 2 vias and 3 segment ends changed; 0.2025 mm to LID_TX, copper-to-edge 0.5525 mm, hole-to-edge 0.7025 mm) |
