---
aliases:
  - "shared impedance"
  - "common-impedance coupling"
tags:
  - grounding
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Common impedance coupling

> [!abstract] Definition
> Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance becomes a voltage in the other.

## On our boards

![[cic_lc1_pcb.png]]
**LC1 PCB.** DEC-027: R34 taps R33 pad 1 by its own 0.2 mm track, so no fire current shares the sense copper.

![[cic_lc1_sch.png]]
**LC1 schematic.**

![[common_impedance_shunt.gif]]
**GIF.** $V_{err}=I\,R_{shared}$: 1 mΩ of shared copper is already a 10 % error on a 10 mΩ shunt.

## How it works (3 layers of "how?")

- **How?** Circuit A's [[Return current path|return current]] $I_A$ flows through a shared impedance $Z$.

  - **And how does that work?** That produces $V = I_A Z$ across the shared piece.

    - **And how does that work?** Circuit B's reference is on that same piece, so B sees $V$ added to its signal.

## Why it matters (3 layers of "why?")

- **Why?** It is the mechanism behind [[Ground loop]] errors and behind plane splits forcing return current through narrow necks ([[Plane splits]]).

  - **But why?** The cure is to not share: separate return paths by [[Placement by noise and function|placement]] over a solid plane, or isolate.

    - **But why?** That is why [[Carrier v3|carrier v3]] uses one solid GND with [[Analog and digital zoning|analog/digital zoning]], not split planes joined at a point that everyone shares.

## The math
$$V_B = I_A\,(R + j\omega L)$$ Example: a 1 nH via shared by a buck's 1 A, 10 ns edge: $V = L\,di/dt = 1\,\text{nH}\times 10^8\,\text{A/s} = 0.1$ V.

## How we used it
Carrier v3 [[CV3 DEC-03 One GND net, not split. Analog and digital are separated by|DEC-03]] (one GND, zoning), [[Board 1]] pyro current kept in its own block over In1, [[LC1]] [[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The|DEC-014]].

## Sources
- [[NASA-HDBK-4001A Electrical grounding architecture]]
- [[TI SCAA082A High speed layout guidelines]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Signal returns isolated from shields (5.2.3)]]

![[TI SLVA773 Five steps to a good boost layout#Step 5 signal ground to power ground at one point]]

## Related
- [[Ground loop]]
- [[Return current path]]
- [[Solid ground plane]]
- [[Analog and digital zoning]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
- [[TI SLVA773 Five steps to a good boost layout]]
