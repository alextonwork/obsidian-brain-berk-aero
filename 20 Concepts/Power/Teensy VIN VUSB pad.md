---
aliases:
  - "VIN/VUSB pad"
  - "VUSB-VIN pad"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Teensy VIN VUSB pad

> [!abstract] Definition
> On the [[Teensy 4.1]], VIN and VUSB are joined by a small cuttable pad. Unless it is cut, whatever is on VIN is also on the USB 5 V line.

## On our boards

![[vusb_board1_pcb.png]]
**Board 1 PCB.** A1 (Teensy 4.1) VIN pin on 5V_SYS (green).

![[vusb_board1_sch.png]]
**Board 1 schematic.**

![[vusb_board1_3d.png]]
**Board 1 3D.**

![[teensy_vin_vusb.gif]]
**GIF.** FND-030: do not plug the Teensy USB while 5V_SYS is powered unless the VUSB-VIN pad is cut.

## How it works (3 layers of "how?")

- **How?** USB 5 V enters at VUSB and flows to VIN through the pad.

  - **And how does that work?** If the board also drives VIN ([[Board 1]] boost, carrier J3), the two 5 V sources are tied.

    - **And how does that work?** Current can flow back into the PC\'s USB port or between supplies.

## Why it matters (3 layers of "why?")

- **Why?** Board 1: do not plug the Teensy USB while 5V_SYS is on unless the pad is cut ([[B1 FND-030 Three use notes that were not written down (1) do not plug|B1 FND-030]]).

  - **But why?** Carrier: USB bank and J3 never both at once unless cut ([[CV3 PWR-001 Power USB bank via Teensy USB (prototype) or J3 5V IN via|CV3 PWR-001]]); also why C1 2200 µF stays DNP.

    - **But why?** Test day: no USB to either Teensy anyway ([[Pelican case integration]]).

## Sources
- [[PJRC Teensy 4.1 pinout cards]]

## Related
- [[Teensy 4.1]]
- [[Inrush current]]
- [[Schottky OR diode]]
