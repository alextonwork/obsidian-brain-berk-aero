---
aliases:
  - "CAN"
  - "TJA1051T/3"
  - "TJA1051"
  - "CAN_H"
  - "CAN_L"
  - "CAN transceiver"
tags:
  - bus
  - interface
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# CAN bus

> [!abstract] Definition
> **Controller Area Network**: a two-wire [[Differential signal|differential]], multi-drop bus where every node can transmit, and collisions are resolved bit by bit without losing the winning message (arbitration). [[Board 1]] uses it to talk to [[Board 2 perception board|Boards 2 and 3]].

## On our boards

![[can_board1_pcb.png]]
**Board 1 PCB.** CAN_H (green) and CAN_L (magenta) from U10 (TJA1051T/3) to J_SIG1 (Board 2) and J_SIG2 (Board 3).

![[can_board1_sch.png]]
**Board 1 schematic.**

![[can_board1_3d.png]]
**Board 1 3D.**

![[can_bus_dominant_recessive.gif]]
**GIF.** A dominant 0 always wins arbitration, so the lowest ID wins without corrupting the frame.

## How it works (3 layers of "how?")

- **How?** Two wires, CAN_H and CAN_L. A dominant bit drives them apart (about 3.5 V and 1.5 V); a recessive bit lets them float together at about 2.5 V.

  - **And how does that work?** Each node's transceiver (Board 1: TJA1051T/3) converts the MCU's TX/RX logic to that differential pair. Because any node driving dominant overrides recessive, the node sending the lower ID wins arbitration while others back off.

    - **And how does that work?** The bus is a single line terminated at **both physical ends** with 120 Ω ([[CAN bus termination]]); the termination absorbs [[Reflection|reflections]] and sets the recessive state.

## Why it matters (3 layers of "why?")

- **Why?** The [[VTVL avionics system|VTVL]] vehicle has three boards that must share sensor data and commands reliably in a noisy, vibrating environment.

  - **But why?** Differential signalling rejects common-mode noise from the [[Boost converter|boost converter]] and pyro currents ([[Common-mode voltage]]).

    - **But why?** CAN has built-in [[CRC32|CRC]], acknowledgement and error confinement, so a failing node takes itself off the bus instead of jamming it.

## The math
Bit time at 1 Mbit/s = 1 µs. The signal travels about 0.2 m/ns in cable, so a 30 cm bus is 1.5 ns: far below the bit time, which is why a 2.3 mm CAN_H/CAN_L length mismatch on Board 1 is irrelevant ([[Electrical length]]).

## How we used it
- Board 1 U10 TJA1051T/3, placed next to J_SIG1/J_SIG2. CAN_H/CAN_L 34/37 mm on F.Cu, no [[Via|vias]].
- Board 1 is mid-bus, so it has **no** termination; Boards 2/3 must each carry 120 Ω.
- Same transceiver as the CAN Pal bench modules ([[B1 DEC-002 CAN transceiver is TJA1051T3 instead of TCAN1042V|DEC-002]]).

## How it fails if done wrong
- Missing termination → reflections → bit errors at 1 Mbit.
- Termination on Board 1 as well as the ends → three 120 Ω in parallel = 40 Ω, too heavy a load for the drivers.
- Stubs too long → reflections.

## Sources
- [[VTVL Avionics architecture and interface spec]]
- [[TI SCAA082A High speed layout guidelines]]

## Related
- [[CAN bus termination]]
- [[Differential signal]]
- [[Common-mode voltage]]
- [[Board 2 perception board]]
- [[Board 3 gimbal board]]
