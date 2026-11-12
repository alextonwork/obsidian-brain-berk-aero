---
aliases:
  - "Board 2"
  - "Boards 2/3"
  - "Boards 2 and 3"
  - "Board 2 perception"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 2 perception board

> [!abstract] What it is
> [[VTVL avionics system|VTVL]] "Board 2", perception. A Raspberry Pi Zero 2 WH (face-down on a 2x20 socket) runs the [[OV5647]] camera and the AMG8833 thermal camera; an STM32G431 supervisor reads the TF-Luna lidar, talks CAN-FD to [[Board 1]], takes [[SYNC link Board 1 to box|SYNC]], drives FAULT_N and can power-cycle the Pi. 110 x 52 mm, 4 layers, same fab spec as Board 1 ([[JLC04161H-7628 stackup|JLC04161H-7628]], [[ENIG]]).

> [!success] Status (2026-11-12)
> Cleared for fabrication: gates 1-5 closed by the review thread under bro's delegation. Order once avionics-board PR #6 is merged, from the [[Gerber files|Gerbers]] of CI run 43193280153. Bro places the order. Bench [[Bring-up procedure|bring-up]] (gate 6) and integration with Board 1 (gate 7) have not started.

![[board2_top_render.png]]

## How it connects
| Conn | Part | Pins | Mates with |
|---|---|---|---|
| J1 | Micro-Fit 3.0 2x2 | 1,2 = 5V_IN; 3,4 = GND | Board 1 J_PWR1 (5V_B2), 1:1 cable |
| J2 | JST-GH 8p | 1 [[CAN bus\|CAN_H]], 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N | Board 1 J_SIG1 |
| J3 | 2x20 socket | Pi header | [[Raspberry Pi Zero 2 W]] |
| J4 | JST-SH 4p (Qwiic) | GND, 3V3 (Pi), [[I2C\|SDA]], SCL | [[AMG8833]] |
| J5 | JST-GH 6p | +5V, RXD, TXD, GND, -, MUX | [[TF-Luna]] lidar |
| J6 | 1x7 2.54 mm | SWD + debug UART | ST-Link |

## Why it is built this way
- **Why a separate [[STM32G071RB|STM32]] supervisor next to the Pi?** The Pi boots in tens of seconds and can hang; the [[STM32G431]] is up in milliseconds, owns CAN to Board 1 and can cut the Pi's power through [[TPS22918]] ([[B2 DEC-203 Pi 5 V through TPS22918 (U2) with QOD to VOUT through 100|DEC-203]]).
  - **Why is the Pi ON by default?** The switch's ON pin is pulled up, so a blank or crashed supervisor never blocks the Pi.
    - **Why does that matter?** Bring-up can start with the Pi alone, and a supervisor bug cannot blind the vehicle.
- **Why does Board 2 terminate the CAN bus?** Board 1 sits mid-bus, so the two ends (Boards 2 and 3) carry the 120 Ohm, split as 2 x 60.4 Ohm with 4.7 nF ([[B2 DEC-207 TJA1051T3 (VCC 5 V, VIO 3.3 V, S = GND), split termination|DEC-207]], [[CAN bus termination]]).
- **Why an 8 MHz crystal?** FDCAN needs an accurate clock; the internal RC is not good enough ([[B2 DEC-206 8 MHz HSE crystal (X50328MSB2GI, CL 20 pF, 2x 30 pF C0G)|DEC-206]]).
- **Why FDCAN on PA11/PA12, not PB8/PB9 like the bench boards?** PB8 is BOOT0; firmware must change the pin mux ([[B2 DEC-205 FDCAN1 on PA11 (RX) PA12 (TX), not PB8PB9; PB8-BOOT0 held|DEC-205]]).

## Effect on Board 1
Its estimated peak current set the J_PWR1 limit R21 = 53.6k on Board 1 ([[B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =|DEC-003]]); the budget is 1.48 A against a 1.58 A design peak ([[B2 VER-REQ-B2-002 check of REQ-B2-002 Power budget Pi 1.2 A (UNK-201) +|power budget check]]).

## Gates
| Gate | What | State |
|---|---|---|
| 1 Requirements | [[B2 REQ-B2-001 Run from Board 1 J_PWR1 5V_B2 (4.75-5.25 V) through a 11\|REQ-B2-001]]..010 | BASELINED 2026-11-12 (review thread, delegated by bro) |
| 2 Architecture / parts | [[B2 DEC-201 J1 = Molex Micro-Fit 3.0 43045-0400 2x2, pins 12 = 5V_IN\|DEC-201]]..222 | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
| 3 Schematic | gen/design.py at e7cff47; netlist check PASS; [[KiCad 7 versus KiCad 10\|KiCad 10]] [[DRC\|ERC]] 0 | CLOSED for e7cff47 (review thread, delegated by bro) |
| 4 Layout | routed at e7cff47; KiCad 10 CI DRC 0, unconnected 0, parity 0 (ci_runs.md) | CLOSED for e7cff47 (review thread, delegated by bro) |
| 5 Release | CI review-package Gerbers from run 43193280153 (ed6565a: adds the Berk Aero logo on B.SilkS, DEC-222) | CLOSED for 00e1a00 / board content of ed6565a (review thread, delegated by bro). Order the Gerbers from CI run 43193280153 (artifact 13931033997), not the e7cff47 set. Board may be ordered once PR #6 is merged; bro places the order. One [[JLC DFM\|JLCDFM]] upload is recommended, not a gate condition |
| 6 Build / bring-up | bench tests in verification_matrix.csv | not started |
| 7 Integration | Board 1 + Board 2 on CAN, SYNC, FAULT_N | not started |

Records: [[MOC Board 2 perception board]].

## Related
- [[VTVL avionics system]]
- [[CAN bus termination]]
- [[Board 3 gimbal board]]
