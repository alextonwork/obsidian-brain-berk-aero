---
aliases:
  - "B2 DEC-219"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-219 Project rule `kicadvtvl_board2.kicad_dru` on In2.Cu only

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-219` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Project rule `kicad/vtvl_board2.kicad_dru`: on In2.Cu only, THT GND [[Pad size\|pads]] need 1 resolved thermal spoke ([[KiCad 7 versus KiCad 10\|KiCad]] default 2) |
| Why | J3 pad 6 has Pi [[I2C]]/SYNC tracks on In2 within 1.2-1.4 mm, leaving one spoke there (CI run 43181204929, KiCad 10 [[Starved thermal relief\|starved_thermal]]). In1 is the unbroken [[Solid ground plane\|GND plane]] and the pad has full spokes there and on F/B, so the electrical bond is not reduced. A solid connection would make the socket pin hard to hand-solder with the 30 W iron (FND-022 assembly rules). For bro to accept, or ask for the In2 tracks to be rerouted instead |
| Sources | [[TI SCAA082A High speed layout guidelines\|SRC-013]] (sec. 3, [[Return current path\|return path]]), [[B2 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
