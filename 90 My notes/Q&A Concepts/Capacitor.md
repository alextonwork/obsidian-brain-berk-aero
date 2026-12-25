---
aliases:
  - "capacitors"
  - "capacitance"
tags:
  - concept
  - qa
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Capacitor

> [!abstract] Definition
> A part that stores energy in the **electric field** between two conductors separated by an insulator: $E = \tfrac12 CV^2$.

## On our boards

![[mlcc_board1_3d.png]]
**Board 1 3D.** The brown chips are [[MLCC]] ceramic capacitors, including C17, C18, C19 (22 µF capacitors on the 5 V rail).

![[holdup_carrier_pcb.png]]
**Carrier v3 PCB.** C1 (2200 µF hold-up capacitor, footprint only, not fitted).

![[capacitor_charging.gif]]
**GIF.** Voltage rises on an RC curve; energy follows voltage squared.

## How it works (3 layers of "how?")

- **How?** Opposite charges collect on the two plates, $Q = CV$.

  - **And how does that work?** The charges create an electric field across the dielectric, which holds the energy.

    - **And how does that work?** For parallel plates $C = \varepsilon_0\varepsilon_r A/d$: more area, a thinner gap or a higher [[Dielectric constant]] gives more capacitance.

## Why it matters (3 layers of "why?")

- **Why?** It can give and take charge very quickly.

  - **But why?** No chemical reaction has to happen; charge only moves on and off the plates.

    - **But why?** That makes it right for [[Decoupling capacitor|decoupling]] and [[Bulk capacitance]], but poor for long runtime compared with a [[Power bank]].

## Sources
- [Battery University: the role of the supercapacitor](https://batteryuniversity.com/article/whats-the-role-of-the-supercapacitor)

## Related
- [[Power bank]]
- [[MLCC]]
- [[Hold-up capacitor]]
