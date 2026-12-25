---
aliases:
  - "power banks"
  - "portable charger"
  - "battery bank"
tags:
  - concept
  - qa
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Power bank

> [!abstract] Definition
> A portable **battery**, not a big capacitor: lithium-ion or lithium-polymer cells that store energy chemically, plus circuits for charging, protection and a regulated USB output.

## On our boards

We have no power bank on a board. The closest relatives are the 2S Li-ion pack and the hold-up capacitor.

![[pack2s_lc1_pcb.png]]
**LC1 PCB.** J1 (XT30 battery connector) brings in the [[Li-ion 2S pack]]; F1 (8 A fuse) protects it.

![[holdup_carrier_3d.png]]
**Carrier v3 3D.** C1 (2200 µF [[Hold-up capacitor]], footprint only, not fitted): the capacitor side of the comparison.

![[power_bank_vs_capacitor_discharge.gif]]
**GIF (illustrative).** A Li-ion cell holds a fairly flat voltage; a capacitor's voltage falls in a straight line at constant current.

## How it works (3 layers of "how?")

- **How?** Cells store charge through chemical reactions, with lithium ions moving between two electrodes.

  - **And how does that work?** A [[Boost converter]] raises the cell's roughly 3.7 V to 5 V or more for USB.

    - **And how does that work?** A charger circuit fills the cell using [[Battery charging CC-CV]], and a [[Battery protection IC]] cuts it off outside safe limits.

## Why it matters (3 layers of "why?")

- **Why?** A battery holds far more energy than a capacitor.

  - **But why?** A 10,000 mAh (3.7 V) power bank is about 37 Wh, or 133 kJ. C1 at 5 V holds $\tfrac12 CV^2 = 27.5$ mJ, millions of times less.

    - **But why?** Capacitors charge and discharge much faster, so boards use them for short bursts and batteries for runtime.

## Sources
- [Battery University: the role of the supercapacitor](https://batteryuniversity.com/article/whats-the-role-of-the-supercapacitor)

## Related
- [[Capacitor]]
- [[Li-ion 2S pack]]
- [[Boost converter]]
