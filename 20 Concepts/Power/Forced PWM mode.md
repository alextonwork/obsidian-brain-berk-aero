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
