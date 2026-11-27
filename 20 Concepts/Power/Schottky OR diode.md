---
aliases:
  - "diode-OR"
  - "D1"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Schottky OR diode

> [!abstract] Definition
> A [[Schottky diode]] in series with an alternative supply so that it can feed a rail without being back-fed (a "diode-OR").

## On our boards

![[schor_carrier_pcb.png]]
**Carrier v3 PCB.** D1 (Schottky) feeds +5V (green) and blocks back-feed into its source.

![[schor_carrier_3d.png]]
**Carrier v3 3D.**

![[schottky_or_carrier.gif]]
**GIF.** Whichever input is higher supplies the rail; a Schottky keeps the loss small.

## How it works (3 layers of "how?")

- **How?** Current flows only from anode to cathode.

  - **And how does that work?** Schottky drop is about 0.3-0.4 V, lower than a silicon diode.

    - **And how does that work?** The higher of two sources wins.

## Why it matters (3 layers of "why?")

- **Why?** Carrier J3 5 V IN goes through D1 to the [[Teensy 4.1|Teensy]] VIN so an external supply cannot back-drive J3.

  - **But why?** It does not fix the VIN/VUSB tie by itself: USB can still feed VIN.

    - **But why?** Its drop also heats; D1 is kept away from the thermocouple row.

## Related
- [[Teensy VIN VUSB pad]]
- [[Schottky diode]]
