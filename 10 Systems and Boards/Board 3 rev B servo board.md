---
aliases:
  - "Board 3 rev B"
  - "Board 3b"
  - "Board 3 servo"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 3 rev B servo board

> [!abstract] What it is
> [[VTVL avionics system|VTVL]] "Board 3" rev B, the servo version that replaces the stepper [[Board 3 gimbal board]] (rev A). An [[STM32G431]] drives four standard hobby servos with one hardware timer channel each (PWM1..4 on TIM1-TIM4 CH1, buffered to 5 V), keeps the four remote [[AS5048A]] encoders, and takes CAN-FD and MOTOR_EN from [[Board 1]]. The servos run from their own 2S LiPo through an [[Arming plug|XT30]] plug, a fuse, a reverse-blocking PFET and a buck to 6 V; nothing for the servos comes from Board 1's 5 V port ([[B3B B3B-002 Power the servos from their own 2S LiPo through an XT30|B3B-002]]). 158 x 36 mm, 4 layers ([[JLC04161H-7628 stackup|JLC04161H-7628]]), all parts on top.

> [!success] Status (2026-11-14)
> Gates 1-5 closed by the review thread under bro's delegation, for board commit 66277e5. Ordering is bro's and is held until the airframe is final. Before ordering: pick the servo (stall current at 6 V of 3 A or less, [[B3B UNK-B01 Servo model|UNK-B01]]), confirm the vane torque with Hunter/David, and get the [[Mounting holes|mounting holes]] placed ([[B3B UNK-B03 Mounting holes|UNK-B03]], [[B3B FND-B13 B3B-R6 tube fit only checked as width; headroom for the|FND-B13]]). Records read from branch claude/project-thread-ixy8w2 until it merges.

## Why rev B exists
- **Why servos instead of steppers?** The rev A micro steppers hold about 0.05 N m; the MIT four-vane rig needed about 0.68 N m per vane on a smaller motor ([[B3 FND-308 Actuator torque may be far too low for jet vanes|FND-308]]). Standard servos give that class of torque from a stock part.
  - **Why their own battery?** Four stalled servos can pull several amps, more than Board 1's load-switched 5 V port allows for Board 3, so a servo fault cannot brown out the flight computer.
    - **Why a reverse-blocking FET on the XT30?** A reversed pack then shows as "nothing powers up", not damage ([[B3B UNK-B05 XT30 polarity|UNK-B05]]).
- **Why 2S only?** A 3S pack would conduct the SMBJ10A and exceed the buck's input range ([[B3B UNK-B02 Servo battery|UNK-B02]]).
- **Why keep the encoders and the MOTOR_EN veto?** Same reasons as rev A: Board 1 can stop the actuators without trusting Board 3 firmware, and the encoders report the real vane angle.

## Gates
| Gate | State | What exists | What's missing |
|---|---|---|---|
| 1 Requirements | **Closed** (2026-11-14, review thread, delegated by bro) | `00_requirements/requirements.csv` [[B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)\|B3B-001]]..014, unknowns [[B3B UNK-B01 Servo model\|UNK-B01]]..B05 | [[B3B B3B-011 Fit inside the 2 in airframe tube with every connector\|B3B-011]] rewording (review R6) to be confirmed; servo model ([[B3B UNK-B01 Servo model\|UNK-B01]]) open, not blocking |
| 2 Architecture and failure behavior | **Closed** (2026-11-14, review thread, delegated by bro) | [[B3B DEC-301 carried from rev A) Schematic and PCB generated from\|DEC-301]], 303, 306..309 (carried), [[B3B DEC-315 Servo power comes from a separate 2S LiPo (6.6-8.4 V, LiHV\|DEC-315]]..321 (new); `03_analysis/power_budget.md`; findings [[B3B FND-B01 Buck switch-node neck between the input-capacitor pads is\|FND-B01]]..B08 | None for the gate. No pyro on this board, so FND-016 (human pyro review) does not apply |
| 3 Schematic by block | **Closed** (2026-11-14, review thread, delegated by bro) | Generated schematic, netlist parity 0 mismatches (local); [[KiCad 7 versus KiCad 10\|KiCad 10]] [[DRC\|ERC]] in CI | CI run #1: ERC 0 errors; [[B3B FND-B05 STM32G431 ADC and timer pin functions for the new rev B\|FND-B05]] ([[STM32G431\|STM32]] pins) |
| 4 [[Placement by noise and function\|Placement]] and stackup | **Closed** (2026-11-14, review thread, delegated by bro, re-check of 66277e5) | 158 x 36 mm, 4L JLC04161H-7628, all parts top ([[B3B DEC-320 Layout 158 x 36 mm, 4 layers (JLC04161H-7628), all parts on\|DEC-320]], [[B3B DEC-321 High-current copper is drawn by hand\|DEC-321]]) | Not blocking: mounting holes ([[B3B UNK-B03 Mounting holes\|UNK-B03]]; ordering before they are placed risks another spin), 2 in bore and headroom ([[B3B FND-B13 B3B-R6 tube fit only checked as width; headroom for the\|FND-B13]], Hunter) |
| 5 Physical design | **Closed for board commit 66277e5** (2026-11-14, review thread, delegated by bro) | CI run #2 (KiCad 10.0.8, 43653001323, board 66277e5): 0 DRC errors, 0 unconnected, 0 parity errors, 0 ERC; [[Continuous integration\|jlc_precheck]] findings [[Silkscreen\|silk]]-only, explained in `05_verification/ci_runs.md` | Not blocking: one [[JLC DFM\|JLCDFM]] upload at order time; BM06B-GHS-TBT from DigiKey; order file `fab/vtvl_board3b_gerbers_drill_UNAPPROVED.zip` sha256 2db1ba48...4bdb8a7. Ordering is bro's, held until the airframe is final |
| 6 Release and [[Bring-up procedure\|bring-up]] | Not started | - | Release ID; bench bring-up |
| 7 Verification | Not started | `05_verification/verification_matrix.csv` (proposed tests) | Approved verification plan |

Records: [[MOC Board 3 rev B servo board]].

## Related
- [[VTVL avionics system]]
- [[Board 3 gimbal board]]
- [[Board 1]]
