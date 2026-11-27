---
aliases:
  - "PMID loop"
  - "PMID"
tags:
  - power
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# PMID capacitor loop

> [!abstract] Definition
> In the [[BQ25622]], PMID is the node between the input blocking FET and the high-side switch. The PMID capacitor and the IC's GND pin form the charger's highest-di/dt loop.

![[board1_charger_after.png]]

## On our boards

![[pmid_board1_pcb.png]]
**Board 1 PCB.** CHG_PMID (green) caps C4/C5 return to U8 (BQ25622) pin 15 on F.Cu after DEC-006.

![[pmid_board1_sch.png]]
**Board 1 schematic.** PMID decoupling.

![[pmid_board1_3d.png]]
**Board 1 3D.**

![[pmid_loop_fnd012.gif]]
**GIF.** The PMID cap is the input hot-loop cap of the charger buck; its ground must reach the IC without vias (datasheet §11.1).

## How it works (3 layers of "how?")

- **How?** TI §11.1 step 1: put the PMID caps closest, with their ground "close to the GND pin using the shortest copper trace or [[Solid ground plane|GND plane]] on the same layer as the IC".

  - **And how does that work?** On r32 the SW [[Copper pour|pour]] on F.Cu blocked that top-layer path, so the loop went through In1 (two layer changes).

    - **And how does that work?** CHG-004 moved SW to In2 and joined the 100 nF C5 GND pad to pin 15 on F.Cu: C5 PMID 1.63 mm and GND 1.91 mm from the pins, 0 layer changes.

## Why it matters (3 layers of "why?")

- **Why?** Layer changes add [[Via inductance|via inductance]] into the fastest loop.

  - **But why?** The 100 nF part sits closest because it handles the highest-frequency current; the 10 µF behind it handles the bulk.

    - **But why?** This was a must-fix found only when the TI and Bhargava documents were read closely ([[B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer|B1 FND-012]]).

## Sources
- [[TI BQ25622 datasheet]]
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
- [[TI BQ25620 BQ25622 EVM user guide]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Bhargava 2011 Buck converter EMI reduction by layout#Flat loop over a ground plane radiates least]]

## Figures
![[board1_charger_before.png]]

## Related
- [[Hot loop]]
- [[Power path charger]]
- [[B1 DEC-006 Charger switch node moves to In2, so the PMID cap GND can]]
- [[Via inductance]]
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
