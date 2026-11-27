---
aliases:
  - "ratiometric"
  - "ratio-metric"
tags:
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Ratiometric measurement

> [!abstract] Definition
> Measuring a sensor against the **same** voltage that powers it, so supply changes cancel out of the result.

## On our boards

![[ratio_carrier_pcb.png]]
**Carrier v3 PCB.** AVDD_SEL (green) is both the load-cell excitation on J8 and the ADC supply chosen on J4.

![[ratio_carrier_3d.png]]
**Carrier v3 3D.**

![[ratiometric_load_cell.gif]]
**GIF.** $\text{code}\propto V_{out}/V_{ref}=k$: supply ripple shows up in both and divides out (when the ADC reference is AVDD).

## How it works (3 layers of "how?")

- **How?** The [[Load cell|load cell]] is excited by AVDD_SEL, and the [[ADS1220]] uses the same AVDD_SEL as its reference (REFP0), with REFN0 = GND.

  - **And how does that work?** The ADC result is $V_{in}/V_{ref}$; both scale with excitation, so the ratio does not.

    - **And how does that work?** The pressure path does the same thing in firmware: A1 reads the 5 V rail through a divider and [[Static test measurement box|the box]] divides A0 by it.

## Why it matters (3 layers of "why?")

- **Why?** A 1 % supply wobble would otherwise be a 1 % thrust error.

  - **But why?** It removes the need for a precision reference for the bridge.

    - **But why?** It is why the excitation and reference share a star point at J4.

## The math
$$\text{code} = 2^{23}\cdot\frac{G\,V_{out}}{V_{ref}} = 2^{23}\cdot\frac{G\,S\,V_{ex}\,F/F_{FS}}{V_{ex}} = 2^{23} G S \frac{F}{F_{FS}}$$ $V_{ex}$ cancels.

## How we used it
Carrier THR-001 (REFP0 = excitation), PRS-001 (A1 rail check). Bench firmware registers `3E C4 40 00`: AIN1-AIN2, [[Programmable gain amplifier|gain 128]], 1000 SPS, external REFP0/REFN0.

## How it fails if done wrong
Reference taken from a different rail than the excitation → supply noise appears 1:1 in the thrust reading.

## Sources
- [[TI ADS1220 datasheet]]
- [[Carrier KiCad handoff (kicad-carrier-handoff.md)]]

## Related
- [[Load cell]]
- [[ADS1220]]
- [[Pressure transducer]]
