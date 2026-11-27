---
aliases:
  - "inrush"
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

# Inrush current

> [!abstract] Definition
> The current spike when a discharged capacitor is suddenly connected to a supply: $i = C\,dv/dt$, limited only by source and wiring resistance.

## On our boards

![[inrush_board1_pcb.png]]
**Board 1 PCB.** C14 (47 nF) on BOOST_SS sets how fast U9 (TPS61088) ramps its output.

![[inrush_board1_sch.png]]
**Board 1 schematic.**

![[inrush_board1_3d.png]]
**Board 1 3D.**

![[inrush_softstart_u9.gif]]
**GIF.** $I=C\,dV/dt$: a slower ramp means a smaller inrush into the output caps.

## How it works (3 layers of "how?")

- **How?** At plug-in the cap looks like a short.

  - **And how does that work?** The current is set by the source impedance and the cable: $I_{peak}\approx V/R_{path}$.

    - **And how does that work?** [[Soft start|Soft-start]] circuits ramp the voltage so $dv/dt$, and hence $i$, stays small.

## Why it matters (3 layers of "why?")

- **Why?** USB hosts limit inrush; a 2200 µF cap on the [[Teensy 4.1|Teensy]] VIN (= VUSB unless the pad is cut) would hit the laptop port with a big spike ([[CV3 FND-09 C1 (2200 uF hold-up, footprint only) sits on +5V, which is|CV3 FND-09]]).

  - **But why?** Large inrush can also trip a protection circuit or arc a connector.

    - **But why?** Hence soft start on the [[TPS61088]] (47 nF → 11 ms) and on the [[TPS2557]].

## The math
$$I = C\frac{dV}{dt}$$ TPS61088 soft start 11 ms to 5 V on 66 µF: $I = 66\,\mu F \times 5\,V/11\,ms \approx 30$ mA extra — negligible.

## Related
- [[Bulk capacitance]]
- [[Teensy VIN VUSB pad]]
- [[Soft start]]
