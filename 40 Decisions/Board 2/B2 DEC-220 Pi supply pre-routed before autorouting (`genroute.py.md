---
aliases:
  - "B2 DEC-220"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-220 Pi supply pre-routed before autorouting (`genroute.py

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-220` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Pi supply pre-routed before [[Autorouter blind spots\|autorouting]] (`gen/route.py power_trunks`): 5V_IN 2.0 mm on B.Cu from J1 pins 1+2 to three 0.8/0.4 mm [[Via\|vias]] beside U2, 0.6-0.8 mm F.Cu into U2 pin 1; 5V_PI 1.2 mm F.Cu from U2 pin 6 to J3 pin 4, J3 pins 2 and 4 joined with 1.2 mm |
| Why | Independent review B2-01/B2-02: the routed path was 122 mOhm and pin 2 hung off a 0.2 mm inner track. Now ~17 mOhm J1-U2 and ~2-3 mOhm U2-J3 (reviewer's solver). In1 stays an unbroken [[Solid ground plane\|GND plane]] under the B.Cu trunk, so no signal loses its [[Return current path\|return path]]. `kicad/vtvl_board2.kicad_dru` rule '5V supply min width' (0.6 mm) stops a later re-route from bringing a thin neck back |
| Sources | [[TI SCAA082A High speed layout guidelines\|SRC-013]] (sec. 3, return path), [[B2 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]], [[B2 SRC-205 TPS22918 5.5 V 2 A 52 mOhm load switch datasheet\|SRC-205]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
