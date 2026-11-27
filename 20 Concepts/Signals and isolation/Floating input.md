---
aliases:
  - "floating pin"
  - "floating pins"
  - "floating"
tags:
  - signals
  - debugging
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Floating input

> [!abstract] Definition
> A logic or ADC input that is connected to nothing (or to a high-impedance source that is off). Its voltage drifts with leakage and coupled noise, so it reads garbage.

## On our boards

![[float_board1_pcb.png]]
**Board 1 PCB.** R55 (100 kΩ) holds SYNC_MCU low while the Teensy pin is still an input.

![[float_board1_sch.png]]
**Board 1 schematic.**

![[float_board1_3d.png]]
**Board 1 3D.**

![[floating_input_drift.gif]]
**GIF.** With nothing driving it, the pin wanders across the threshold; a pull resistor fixes the level. LC1 puts 100 kΩ pull-downs on every ARM-domain gate.

## How it works (3 layers of "how?")

- **How?** A CMOS input is a capacitor to the gate oxide with almost no DC current.

  - **And how does that work?** With nothing driving it, picoamps of leakage and stray capacitance to nearby nets decide its voltage.

    - **And how does that work?** The [[ADS1220]] behaves the same way: an unconnected AIN or REFN pin drifts until the ADC reads at a rail.

## Why it matters (3 layers of "why?")

- **Why?** This was one of the bench debugging lessons: a floating signal or REFN pin makes the ADC read rail.

  - **But why?** It is also why the [[Load cell|load cell]]'s 5th shield wire is GND, not a signal.

    - **But why?** And on the [[LC1|launch controller]], it is why every gate has a pull-down ([[Pull-up resistor]]).

## How we used it
Prototype P2 debugging (load cell), ADS1220 wiring checks, LC1 pull-down rule.

## Related
- [[Pull-up resistor]]
- [[ADS1220]]
- [[Static test box prototype stages]]
