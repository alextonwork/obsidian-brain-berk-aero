---
aliases:
  - "pressure sensor"
  - "pressure"
tags:
  - sensor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Pressure transducer

> [!abstract] Definition
> A 5 V-powered sensor with a 0.5-4.5 V [[Ratiometric measurement|ratiometric]] output for 0-80 psi (per the parts sheet; exact model and range not verified). It measures chamber or feed pressure in the [[Static test measurement box|static test box]].

## On our boards

![[press2_carrier_pcb.png]]
**Carrier v3 PCB.** PRESS_SIG (green) from J11 to J13, which sends it to the A0 divider or to ADS1220 #2.

![[press2_carrier_3d.png]]
**Carrier v3 3D.**

![[pressure_transducer_divider.gif]]
**GIF.** The divider scales 4.5 V to 3.0 V for the 3.3 V Teensy input; the dividers sit at the Teensy end (DEC-07).

## How it works (3 layers of "how?")

- **How?** A piezoresistive bridge on a diaphragm feeds an internal amplifier.

  - **And how does that work?** Output is 10 % to 90 % of supply over the range, so it reads about 0.44-0.5 V at zero.

    - **And how does that work?** The box reads it through a 7.5k/15k divider on A0 and corrects for the 5 V supply via A1.

## Why it matters (3 layers of "why?")

- **Why?** Pressure confirms motor behaviour alongside thrust.

  - **But why?** The 0.5 V offset lets the system tell "zero pressure" from "broken wire" (0 V).

    - **But why?** [[Tare and calibration|Software zero]] removes the offset; a second calibration point against a gauge is still to do.

## The math
$$P = \frac{V_{out}/V_{s} - 0.1}{0.8} P_{FS}$$ Bench: supply 5.045 V, zero 0.443 V (−1.2 psi offset), noise ±0.04 psi.

## How we used it
Prototype P4 working (A0/A1 = pins 14/15). Carrier J11/J12/J13 select supply and A0 vs [[ADS1220|ADS1220 #2]] path.

## Sources
- [[Walfront pressure transducer manual]]
- [[Carrier KiCad handoff (kicad-carrier-handoff.md)]]

## Related
- [[Voltage divider]]
- [[Ratiometric measurement]]
- [[Anti-alias filter]]
- [[Tare and calibration]]
