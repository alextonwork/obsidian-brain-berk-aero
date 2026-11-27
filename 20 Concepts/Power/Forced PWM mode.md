---
aliases:
  - "forced PWM"
  - "MODE = GND"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Forced PWM mode

> [!abstract] Definition
> A converter mode that keeps switching at a fixed frequency even at light load (versus "PFM/auto" modes that skip pulses to save power).

## On our boards

![[fpwm_board1_pcb.png]]
**Board 1 PCB.** R11 (56.2 kΩ) on BOOST_ILIM; its value note uses the datasheet FPWM current-limit equation.

![[fpwm_board1_sch.png]]
**Board 1 schematic.** U9 (TPS61088) ILIM and FSW resistors.

![[fpwm_board1_3d.png]]
**Board 1 3D.**

![[fpwm_vs_pfm.gif]]
**GIF.** FPWM gives a fixed switching frequency (predictable noise) at the cost of light-load efficiency.

## How it works (3 layers of "how?")

- **How?** MODE pin tied to GND on the [[TPS61088]].

  - **And how does that work?** The converter runs continuous at 600 kHz at all loads.

    - **And how does that work?** Ripple frequency is therefore fixed and predictable.

## Why it matters (3 layers of "why?")

- **Why?** A fixed frequency is easier to filter and keeps noise out of the sensor and radio bands.

  - **But why?** Pulse-skipping makes noise at unpredictable low frequencies that can alias into measurements.

    - **But why?** The cost is a few mA more quiescent current, irrelevant on a 3 A rail.

## Related
- [[Boost converter]]
- [[Switching frequency]]
