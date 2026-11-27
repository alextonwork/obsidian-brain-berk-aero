---
aliases:
  - "differential pair"
  - "differential"
tags:
  - signals
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Differential signal

> [!abstract] Definition
> A signal carried as the difference between two wires, so noise that hits both equally ([[Common-mode voltage|common mode]]) cancels.

## On our boards

![[diff_board1_pcb.png]]
**Board 1 PCB.** CAN_H (green, 36 mm) and CAN_L (magenta, 38 mm) leave U10 (TJA1051T/3) as a pair.

![[diff_board1_3d.png]]
**Board 1 3D.**

![[differential_can_noise.gif]]
**GIF.** Dominant bit: CAN_H ≈ 3.5 V, CAN_L ≈ 1.5 V. Common noise shifts both; the receiver reads only $V_H-V_L$ (illustrative noise).

## How it works (3 layers of "how?")

- **How?** Two conductors close together see the same interference.

  - **And how does that work?** A differential receiver (ADC input, [[CAN bus|CAN transceiver]], INA) subtracts them.

    - **And how does that work?** Rejection ratio (CMRR) tells how well.

## Why it matters (3 layers of "why?")

- **Why?** [[Load cell]] AIN1-AIN2, CAN_H-CAN_L, [[Instrumentation amplifier|INA333]] [[Continuity sense|continuity sense]] all rely on it.

  - **But why?** Routing the pair together keeps the noise equal.

    - **But why?** Mismatch in length at low speed hardly matters (CAN 2.3 mm mismatch irrelevant at 1 Mbit/s).

## Related
- [[Common-mode voltage]]
- [[CAN bus]]
- [[Critical analog track]]
- [[Instrumentation amplifier]]
