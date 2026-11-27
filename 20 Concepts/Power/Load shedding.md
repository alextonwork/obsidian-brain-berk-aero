---
aliases:
  - "load-shed"
  - "low-battery shed"
tags:
  - power
  - firmware
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Load shedding

> [!abstract] Definition
> Turning off non-essential loads when the battery runs low, to keep the essential ones (and the battery current) within limits.

## On our boards

![[shed_board1_pcb.png]]
**Board 1 PCB.** LSW1_EN/LSW2_EN from A1 (Teensy 4.1) switch the Board 2/3 ports, so firmware can shed them.

![[shed_board1_sch.png]]
**Board 1 schematic.** EN pins with R20 (100k) pull-downs.

![[shed_board1_3d.png]]
**Board 1 3D.**

![[load_shedding_ports.gif]]
**GIF.** Turning off non-critical loads first keeps the flight computer alive longer.

## How it works (3 layers of "how?")

- **How?** Firmware reads the cell voltage.

  - **And how does that work?** Below a threshold it disables the [[TPS2557]] ports for [[Board 2 perception board|Boards 2/3]].

    - **And how does that work?** [[Board 1]] keeps the radio and safety functions.

## Why it matters (3 layers of "why?")

- **Why?** Below 3.5 V the battery current at the 3.13 A peak exceeds about 5 A, approaching the 6 A [[BATFET]] trip.

  - **But why?** A trip would brown out everything, including pyro control.

    - **But why?** Shedding is cheaper than a bigger battery. Still open in firmware ([[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A|B1 FND-004]]).

## Related
- [[BATFET]]
- [[Load switch]]
- [[Firmware must-dos for Board 1]]
