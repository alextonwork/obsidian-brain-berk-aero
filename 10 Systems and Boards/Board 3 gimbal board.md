---
aliases:
  - "Board 3"
  - "Board 3 gimbal"
  - "Board 3 rev A"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 3 gimbal board

> [!abstract] What it is
> [[VTVL avionics system|VTVL]] "Board 3", gimbal. An [[STM32G431]] drives four [[TMC2300]] stepper drivers (STEP/DIR, UART config) for four [[GW12T-10BY stepper]] motors that move the vanes, and reads four remote [[AS5048A]] magnetic encoders over [[SPI]]. CAN-FD and MOTOR_EN come from [[Board 1]]. 90 x 56 mm, 4 layers (In1 GND, In2 VMOT), 123 placed parts.

> [!danger] Superseded 2026-11-14: do not order
> bro chose the servo version on 2026-11-14 ([[Board 3 rev B servo board]]). The GW12T-10BY steppers hold about 0.05 N m, roughly ten times less than the ~0.68 N m per vane of the cited MIT jet-vane rig ([[B3 FND-308 Actuator torque may be far too low for jet vanes|FND-308]]). Their magnets could also disturb the Board 1 magnetometer ([[B3 FND-309 Stepper motors carry permanent magnets. The Hoverjet team|FND-309]]). This rev A stays on file for reference.

> [!note] Earlier status (2026-11-12)
> Gates 1-5 had been closed by the review thread under bro's delegation (board content c18dcc5) before the torque problem was found.

## How it connects
| Conn | Pins | Mates with |
|---|---|---|
| J1 Micro-Fit 2x2 | 1,2 = 5V; 3,4 = GND | Board 1 J_PWR2 |
| J2 JST-GH 8p | 1 [[CAN bus\|CAN_H]], 2 CAN_L, 3 GND, 4 [[SYNC link Board 1 to box\|SYNC]], 5 FAULT_N, 6 MOTOR_EN | Board 1 J_SIG2 |
| J4-J7 PicoBlade 4p | 1 B2, 2 B1, 3 A1, 4 A2 | Motors 1-4 |
| J8-J11 JST-GH 6p | 1 3V3_ENC, 2 SCK, 3 GND, 4 MISO, 5 MOSI, 6 CSn | Encoders 1-4 |
| J3 2x5 1.27 mm | SWD | ST-Link |

## Why it is built this way
- **Why does Board 1 keep a hardware veto over the motors?** The driver enable is MOTOR_EN from Board 1 AND the MCU's own enable, in one [[74LVC1G08]] ([[B3 DEC-303 Driver enable = MOTOR_EN (from Board 1, 100k pull-down|DEC-303]]).
  - **Why AND both?** A Board 3 crash or reset also drops the enable, and Board 1 can stop the motors without trusting Board 3 firmware.
    - **Why is it safe to float the outputs?** The worm gear self-locks, so the vanes hold position with the drivers off.
- **Why 5 V motors with a DNP boost?** The steppers are rated for 5 V; the [[MT3608]] boost (8 V) is only fitted if bench tests show skipped steps ([[B3 DEC-304 Steppers run from 5 V (VMOT = 5V_IN through a fitted 0 ohm|DEC-304]]). Never fit R1 and R2 together.
- **Why a separate 3.3 V regulator for the encoders?** A shorted encoder lead then cannot brown out the MCU ([[B3 DEC-306 Encoders four remote AS5048A in 3.3 V mode (VDD3V tied to|DEC-306]]).
- **Why one step timer per motor?** Each motor gets its own hardware timer channel, so step pulses never jitter from software ([[B3 DEC-302 MCU STM32G431CBT6 (LQFP-48, same die as the WeAct G431|DEC-302]]).

## Effect on Board 1
Board 1 allows 1.19 A for Board 3 (limit R23 = 68.1k, 1.39 A min). Worst-case Board 3 draw is 1.29 A, accepted with a firmware current cap ([[B3 FND-301 Worst-tolerance peak 5V_IN load 1.29 A (all four motors|FND-301]]).

## Gates
| Gate | State | What exists | What's missing |
|---|---|---|---|
| 1 Requirements | **Closed 2026-11-12** (review thread, bro's delegation) | `00_requirements/requirements.csv` [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]]..012, unknowns [[B3 UNK-301 Remote encoder boards (which AS5048A board and its\|UNK-301]]..305 | Baseline accepted at 1ffd466 |
| 2 Architecture and failure behavior | **Closed 2026-11-12** (review thread, bro's delegation) | [[B3 DEC-301 The KiCad schematic and PCB are generated from\|DEC-301]]..313 accepted; [[B3 FND-301 Worst-tolerance peak 5V_IN load 1.29 A (all four motors\|FND-301]] accepted with a firmware current cap (IRUN about 110 mA, zero standstill, no simultaneous start), tracked by the review thread | - |
| 3 Schematic by block | **Closed 2026-11-12** (review thread, bro's delegation) | Generated schematic, netlist parity, [[KiCad 7 versus KiCad 10\|KiCad 10]] [[DRC\|ERC]] 0; [[B3 FND-302 STM32G431 pin functions taken from the KiCad symbol (ST\|FND-302]] closed (TMC2300 Rev 1.08 pin table matches) | [[B3 FND-303 TMC2300 datasheet read only as search-engine text extracts\|FND-303]] ([[STM32G431\|STM32]] pins vs DS12589) still tracked |
| 4 [[Placement by noise and function\|Placement]] and stackup | **Closed 2026-11-12** (review thread, bro's delegation) | 90 x 56 mm, 4L [[JLC04161H-7628 stackup\|JLC04161H-7628]], all parts top ([[B3 DEC-305 4-layer JLC04161H-7628 (same as Board 1) In1 solid GND with\|DEC-305]], [[B3 DEC-312 Layout 90 x 56 mm, M3 holes in the corners. Power and the\|DEC-312]]) | - |
| 5 Physical design | **Closed 2026-11-12 for f3f508f** (review thread, bro's delegation; board content of c18dcc5, CI run 43201647107) | Routed; review findings B3-01 (power path, [[B3 DEC-314 Motor supply path sized for current (review finding B3-01)\|DEC-314]]) and B3-02 (R1/R2 [[Reference designator\|refs]]) closed; KiCad 10 gate PASS; `fab/` [[Gerber files\|Gerbers]] rebuilt at c18dcc5 | Order after PR #10 is merged; bro places it. One [[JLC DFM\|JLCDFM]] upload at order time. [[B3 FND-307 TPD4E05U06DQAR (TI) shows stock only at Arrow (3k MOQ) and\|FND-307]] ([[TPD4E05U06]] source) at order time |
| 6 Release and [[Bring-up procedure\|bring-up]] | Not started | - | Release ID; bench bring-up |
| 7 Verification | Not started | `05_verification/verification_matrix.csv` (proposed tests) | Approved verification plan |

Records: [[MOC Board 3 gimbal board]].

## Related
- [[VTVL avionics system]]
- [[Load switch]]
- [[Board 2 perception board]]
- [[Board 3 rev B servo board]]
