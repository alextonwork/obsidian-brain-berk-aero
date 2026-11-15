---
aliases:
  - "VTVL"
  - "VTVL testbed"
  - "VTVL avionics"
tags:
  - system
type: system
cssclasses:
  - bk-system
---

# VTVL avionics system

> [!abstract] What it is
> The avionics for a civilian vertical-takeoff, vertical-landing (VTVL) rocket testbed: three boards on one CAN-FD bus and one 5 V power bus, all fed from [[Board 1]].

```mermaid
flowchart TB
  B1[Board 1 flight computer<br>Teensy 4.1, IMU, baro, mag, GPS, radio, pyro, power]
  B2[Board 2 perception<br>Pi Zero 2 W + STM32G431]
  B3[Board 3 gimbal<br>STM32G431 + 4x TMC2300]
  B1 == CAN-FD 1 Mbit/s + SYNC + FAULT_N ==> B2
  B1 == CAN-FD + MOTOR_EN ==> B3
  B1 -- 5V_SYS via load switch J_PWR1 --> B2
  B1 -- 5V_SYS via load switch J_PWR2 --> B3
  B1 -. 433 MHz FSK .-> GS[Ground station LilyGO LoRa32]
  B1 -- SYNC opto J_BOX1 --> BOX[Static test box]
```

## Boards
- [[Board 1]]: designed, routed, r36 ready for bro's order decision.
- [[Board 2 perception board]]: designed and cleared for fabrication on 2026-11-12 (gates 1-5 closed by the review thread under bro's delegation); waiting for bro to order.
- [[Board 3 rev B servo board]]: servo version, gates 1-5 closed 2026-11-14; order held until the airframe is final. The stepper [[Board 3 gimbal board]] (rev A) is superseded, do not order.

## Why one flight computer powers and commands the others
- **Why centralise power on Board 1?** One battery, one charger, one boost: fewer packs to manage on test day.
  - **Why the [[Load switch|load switches]] then?** If Board 2 or 3 shorts, its port current-limits and Board 1 stays up ([[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch|PWR-004]]).
    - **Why does Board 1 staying up matter?** It owns the radio and the [[Pyro channel|pyro channels]], so it is the board that must survive to report and to stay safe.
- **Why can pyro never be commanded over CAN?** So a bug or a babbling node on the bus cannot fire a charge ([[B1 SYS-002 Pyro control stays on Board 1 and is never reachable over|SYS-002]]).

## Diagram
![[Berk Aero hardware map.excalidraw]]

## Related
- [[Board 1]]
- [[CAN bus]]
- [[Pyro channel]]
