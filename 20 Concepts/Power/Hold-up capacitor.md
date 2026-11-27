---
aliases:
  - "hold-up cap"
  - "2200 uF"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Hold-up capacitor

> [!abstract] Definition
> A large capacitor meant to keep a system alive briefly through a supply drop (e.g. while writing a file before shutdown).

## On our boards

![[holdup_carrier_pcb.png]]
**Carrier v3 PCB.** C1 (2200 µF, footprint fitted but DNP) on +5V (green) after D1 (Schottky): a hold-up option.

![[holdup_carrier_3d.png]]
**Carrier v3 3D.**

![[holdup_carrier_c1.gif]]
**GIF.** The diode stops the cap back-feeding the source; the cap rides through short dropouts.

## How it works (3 layers of "how?")

- **How?** It stores $E = \\tfrac12 CV^2$.

  - **And how does that work?** When the input drops, the load drains it.

    - **And how does that work?** Runtime $t \\approx C\\,\\Delta V / I$.

## Why it matters (3 layers of "why?")

- **Why?** The main design wanted 2200 µF low-ESR to finish SD writes on power loss.

  - **But why?** On [[Carrier v3|the carrier]] it sits on the USB-tied VIN, so fitting it would hurt the laptop port.

    - **But why?** So C1 is a footprint only (DNP) until the VIN pad is cut and J3 is the only supply.

## The math
$t = \frac{C\Delta V}{I} = \frac{2200\,\mu F\times 1\,V}{0.3\,A}\approx 7$ ms of hold-up for a 1 V droop at 0.3 A.

## Related
- [[Inrush current]]
- [[Bulk capacitance]]
- [[CV3 DEC-08 C1 (2200 uF) footprint kept, part not fitted (DNP)]]
