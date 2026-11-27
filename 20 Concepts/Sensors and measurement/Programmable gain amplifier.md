---
aliases:
  - "PGA"
  - "gain 128"
tags:
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Programmable gain amplifier

> [!abstract] Definition
> An amplifier inside an ADC whose gain is set by a register ([[ADS1220]]: 1 to 128), used to stretch a small signal over the ADC's full range.

## On our boards

![[pga_carrier_pcb.png]]
**Carrier v3 PCB.** The load-cell pair enters ADS1220 #1 (J6), whose PGA sets the gain.

![[pga_carrier_3d.png]]
**Carrier v3 3D.**

![[pga_range_vs_gain.gif]]
**GIF.** Gain shrinks the input range so a mV signal spans more codes, until noise or headroom limits it.

## How it works (3 layers of "how?")

- **How?** A [[Differential signal|differential]] input stage amplifies $V_{AIN1}-V_{AIN2}$ by G.

  - **And how does that work?** At G = 128 a ±19.5 mV input fills the ±2.5 V (or ±3.3 V) range.

    - **And how does that work?** The PGA needs its inputs to stay inside a [[Common-mode voltage|common-mode]] window set by the rails minus headroom (THR-001 checks 1.65 V ± 0.1 V).

## Why it matters (3 layers of "why?")

- **Why?** The [[Load cell|load cell]] gives only millivolts.

  - **But why?** Gain before the converter keeps quantisation noise small relative to the signal.

    - **But why?** Exceeding the PGA common-mode range gives silently wrong readings, so the requirement includes a bench check.

## The math
Full-scale input $= \pm V_{ref}/G$. At $V_{ref} = 3.3$ V, $G=128$: $\pm 25.8$ mV. LSB $= 2V_{ref}/(G\cdot 2^{24}) \approx 3.1$ nV.

## Related
- [[ADS1220]]
- [[Load cell]]
- [[Common-mode voltage]]
