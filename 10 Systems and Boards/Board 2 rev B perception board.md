---
aliases:
  - "Board 2 rev B"
  - "Board 2b"
  - "Board 2 Jetson"
  - "Jetson perception board"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 2 rev B perception board

> [!abstract] What it is
> [[VTVL avionics system|VTVL]] "Board 2" rev B. The AI computer is a bought NVIDIA Jetson Orin Nano Super Developer Kit that sits beside this PCB ([[B2B DEC-251 The rev B PCB is a supervisor and perception-battery switch|DEC-251]], [[B2B DEC-252 Computer NVIDIA Jetson Orin Nano Super Developer Kit (8|DEC-252]]). The PCB is a supervisor and perception-battery switch board: an [[STM32G431]] runs the [[TF-Luna|lidar]] (TF02-Pro, [[B2B DEC-260 Lidar Benewake TF02-Pro (40 m) on the supervisor's USART2|DEC-260]]), is the CAN-FD link to [[Board 1]], and switches and measures the computer's own 4S LiPo. The camera and the thermal [[Prepreg and core|core]] plug into the computer, not into this board. 110 x 52 mm, 4 layers, same [[Board outline|outline]], holes and fab spec as rev A ([[B2B DEC-265 Same outline, holes, stackup and layout rules as rev A 110|DEC-265]]).

![[board2b_top_copper.png]]
*Top copper of rev B (render from the repo).*

> [!success] Status (2026-11-30)
> Gates 1-5 closed by the review thread under bro's delegation, for release REL_279b764 (REL_6a8212e is superseded, do not order). Nothing is ordered; ordering is bro's, with one [[JLC DFM|JLCDFM]] upload before paying. Gates 6-7 ([[Bring-up procedure|bring-up]], integration) not started. Rev A ([[Board 2 perception board]], release e9a55e2) stays valid as the test platform. Records read from branch claude/project-thread-287ypa until it merges.

## Battery path
J7 [[Arming plug|XT30]] (battery) -> F1 5 A fuse -> Q2 reverse-polarity P-FET -> R30 10 mOhm shunt -> Q3 high-side switch with [[Soft start|soft start]] -> J8 XT30 (computer) ([[B2B DEC-254 Battery path order J7 XT30PW-M, F1 5 A very fast fuse, Q2|DEC-254]]).
- **Why its own battery?** The kit can draw 25 W; Board 1's 5 V port gives about 9 W at most. A 3S pack falls to 9 V at empty, right at the kit's minimum, so 4S ([[B2B DEC-253 The computer runs from its own 4S LiPo (12.0-16.8 V, 17.4 V|DEC-253]]).
  - **Why does only the supervisor run from Board 1?** The MCU, [[CAN bus|CAN transceiver]] and lidar need about 0.43 A at 5 V ([[B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2|REQ-B2B-001]]); the two supplies share ground at one place, this board.
- **Why is the [[TVS diode|TVS]] after the reverse FET?** A TVS ahead of Q2 would conduct on a reversed pack and blow the fuse every time ([[B2B DEC-255 D7 SMAJ18A and the only capacitance ahead of the switch|DEC-255]]).
  - **Why no bulk capacitor at the battery plug?** A bulk capacitor at a battery connector rings to about twice the pack voltage on hot-plug ([[B2B DEC-255 D7 SMAJ18A and the only capacitance ahead of the switch|DEC-255]]).
- **Why is the computer rail OFF with no firmware?** Rev A's Pi switch was fail-on; a 25 W load on a LiPo should not start just because the pack is plugged in. JP1 forces it on for bench work only ([[B2B DEC-258 The computer rail is OFF with no firmware (470k pull-down|DEC-258]]).
- **Why measure current on the high side?** It keeps the computer's ground solid; the INA180 gives 0.5 V/A into the [[STM32G071RB|STM32]] ADC ([[B2B DEC-257 Battery current 10 mOhm 2512 shunt R30 on the high side|DEC-257]]).

## Where it differs from bro's list
No mechanical zoom (one fixed M12 lens, [[B2B DEC-261 Camera one global-shutter MIPI CSI camera with a fixed M12|DEC-261]]); sapphire window for the visible camera only, because sapphire blocks thermal IR ([[B2B DEC-262 Thermal IR FLIR Lepton 3.5 on a PureThermal USB board|DEC-262]]); the computer sends estimates and hazard flags over CAN-FD and Board 1 decides ([[B2B DEC-263 Bus to the flight computer the same CAN-FD link, connector|DEC-263]]). Bro can still overrule these.

## Gates
| Gate | What | State |
|---|---|---|
| 1 Requirements | [[B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2\|REQ-B2B-001]]..014 | BASELINED 2026-11-30 (review thread, delegated by bro) |
| 2 Architecture / parts | [[B2B DEC-251 The rev B PCB is a supervisor and perception-battery switch\|DEC-251]]..269 | ACCEPTED 2026-11-30 (review thread, delegated by bro); [[B2B DEC-264 Computer link J9 (JST-GH 7-pin) UART both ways, heartbeat\|DEC-264]] amended by review R1/R2. Bro can still overrule the departures from his list (top of design_decisions.md) |
| 3 Schematic | gen/design.py at 279b764; netlist check 0 mismatches; [[KiCad 7 versus KiCad 10\|KiCad 10]] [[DRC\|ERC]] in ci_runs.md | CLOSED 2026-11-30 (review thread, delegated by bro); its condition (R1/R2 values in [[Board generator pipeline\|design.py]] and the [[BOM]]) was met in 279b764 and re-checked by the review thread |
| 4 Layout | routed at 6a8212e; KiCad 10 DRC / parity and trace_check in ci_runs.md | CLOSED 2026-11-30 (review thread, delegated by bro). Copper has not changed since 6a8212e |
| 5 Release | Order files in `fab/REL_279b764/` (from CI run 46329899257, artifact 15337004140; [[Gerber files\|Gerber zip]] sha256 735460d8e3a34c89123e2a8b1b0b9b0740110642beadde6a15e680138105db42) | CLOSED 2026-11-30 for 279b764 (review thread, delegated by bro). SUPERSEDED, do not order: `REL_6a8212e`. Ordering stays with bro; one JLCDFM web upload before paying |
| 6 Build / bring-up | bench tests in verification_matrix.csv | not started |
| 7 Integration | Board 1 + rev B on CAN, [[SYNC link Board 1 to box\|SYNC]], FAULT_N; computer link | not started |

Records: [[MOC Board 2 rev B perception board]].

## Related
- [[VTVL avionics system]]
- [[Board 2 perception board]]
- [[Board 1]]
