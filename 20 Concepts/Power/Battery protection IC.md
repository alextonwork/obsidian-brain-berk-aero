---
aliases:
  - "pack protection"
  - "S-8252 protection"
tags:
  - power
  - battery
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Battery protection IC

> [!abstract] Definition
> A small IC on a lithium pack that watches each cell and the pack current, and opens two [[Back-to-back MOSFETs|back-to-back MOSFETs]] on over-charge, over-discharge or over-current.

## On our boards

![[prot_lc1_pcb.png]]
**LC1 PCB.** U1 (S-8252) senses the pack through R3 (2 kΩ) on VM and drives PROT_DO/PROT_CO.

![[prot_lc1_sch.png]]
**LC1 schematic.** U1 (S-8252) with R1/R2 (470 Ω) and C1/C2 (100 nF) supply filters.

![[s8252_overcurrent.gif]]
**GIF.** $I_{trip}=V_{OCD}/R_{FETs}=0.200/0.0086\approx23$ A (paper-design FET values; LC1 uses CSD17577Q3A).

## How it works (3 layers of "how?")

- **How?** It measures each cell voltage (2 cells for [[S-8252]]) and the voltage across the FETs (as a current sense).

  - **And how does that work?** Thresholds trip the charge FET (over-charge) or discharge FET (over-discharge, over-current, short).

    - **And how does that work?** Back-to-back FETs with a common drain can block current in either direction.

## Why it matters (3 layers of "why?")

- **Why?** The pack is the largest energy store on [[LC1]]; a short must be cut at the pack.

  - **But why?** The trip current is $V_{trip}/R_{DS(on),total}$, so it depends on the FETs chosen.

    - **But why?** S-8252AAH with 0.200 V and 2 × [[MOSFET|CSD17577Q3A]] gives roughly 15.6 A, far above the 4.8 A [[eFuse]] limit, so it only acts on real shorts ([[LC1 FND-017 Pack protection IC set to S-8252AAH (0.200 V overcurrent)|LC1 FND-017]]).

## The math
$$I_{trip} = \frac{V_{OC}}{2R_{DS(on)}} = \frac{0.200}{2\times 6.4\,m\Omega}\approx 15.6\ \text{A}$$

## Sources
- [[ABLIC S-8252 datasheet]]
- [[TI CSD17577Q3A datasheet]]

## Related
- [[Current limiting]]
- [[S-8252]]
- [[Back-to-back MOSFETs]]
