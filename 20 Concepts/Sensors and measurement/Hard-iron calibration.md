---
aliases:
  - "hard iron"
  - "soft-iron calibration"
tags:
  - calibration
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Hard-iron calibration

> [!abstract] Definition
> Removing a constant magnetic offset (from magnets, steel or steady currents on the board) from a magnetometer by rotating it through all orientations and finding the centre of the measured sphere.

## On our boards

![[hardiron_board1_pcb.png]]
**Board 1 PCB.** U5 (MMC5983MA): nearby steel and steady currents add a fixed offset that calibration removes.

![[hardiron_board1_sch.png]]
**Board 1 schematic.**

![[hardiron_board1_3d.png]]
**Board 1 3D.**

![[hard_iron_offset.gif]]
**GIF.** Rotate the board; the readings trace a sphere whose centre is the hard-iron offset.

## How it works (3 layers of "how?")

- **How?** Rotate the installed board through many orientations.

  - **And how does that work?** Readings trace a sphere (or ellipsoid, with soft-iron) offset from the origin.

    - **And how does that work?** Fit the sphere; subtract its centre.

## Why it matters (3 layers of "why?")

- **Why?** The buzzer magnet and steady 5 V currents add fixed offsets.

  - **But why?** A field that *changes* with load (pyro, ports) is not fixed by hard-iron calibration, which is why FND-027 is a limitation.

    - **But why?** So calibrate with the board installed and loads running.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#DC ground currents upset magnetometers]]

## Related
- [[Magnetometer]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
