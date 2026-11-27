---
aliases:
  - "bulk cap"
  - "bulk caps"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Bulk capacitance

> [!abstract] Definition
> Larger capacitors (µF to mF) on a rail that hold up the voltage during slower load steps and supply the low-frequency part of a converter's ripple current.

## On our boards

![[bulk_board1_pcb.png]]
**Board 1 PCB.** Bulk on 5V_SYS: C17/C18/C19 (3 × 22 µF X5R) at 1.8/4.1/6.4 mm from U9 VOUT.

![[bulk_board1_sch.png]]
**Board 1 schematic.** Output bulk caps.

![[bulk_board1_3d.png]]
**Board 1 3D.**

![[bulk_cap_droop.gif]]
**GIF.** $\Delta V\approx I\,\Delta t/C$: tripling C cuts the droop to a third (ceramic DC-bias derating ignored).

## How it works (3 layers of "how?")

- **How?** They store charge $Q = CV$ and give it back when the load steps up.

  - **And how does that work?** For a step $\Delta I$ lasting until the regulator responds ($\Delta t$), the [[Battery sag|sag]] is $\Delta V = \Delta I\,\Delta t / C$.

    - **And how does that work?** They also slow down how fast a rail can rise at plug-in, which is the inrush problem ([[Inrush current]]).

## Why it matters (3 layers of "why?")

- **Why?** Too little and the rail dips on every radio transmit or SD write.

  - **But why?** Too much on a USB-fed rail and the USB host sees a big inrush at plug-in.

    - **But why?** That trade-off is why [[Carrier v3|the carrier]]\'s 2200 µF C1 stayed DNP ([[CV3 DEC-08 C1 (2200 uF) footprint kept, part not fitted (DNP)|CV3 DEC-08]]).

## The math
$$\Delta V = \frac{\Delta I\,\Delta t}{C}$$ e.g. 0.5 A step for 50 µs on 47 µF: $\Delta V = 0.5\times 50\,\mu s / 47\,\mu F \approx 0.53$ V.

## Related
- [[Decoupling capacitor]]
- [[Inrush current]]
- [[Hold-up capacitor]]
