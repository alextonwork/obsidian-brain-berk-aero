---
aliases:
  - "chassis ground"
  - "shield ground"
  - "single-point ground"
tags:
  - grounding
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Chassis bond

> [!abstract] Definition
> A deliberate connection between a circuit's ground and the metal enclosure or frame (chassis). It sets where the enclosure's potential sits and gives fault and RF currents a defined path.

## On our boards

![[chassis_carrier_pcb.png]]
**Carrier v3 PCB.** SHIELD (green) and CHASSIS (magenta): J20 bonds the shield to GND or to the tray through H3.

![[chassis_carrier_3d.png]]
**Carrier v3 3D.**

![[chassis_bond_j20.gif]]
**GIF.** The jumper lets the shield drain to the enclosure without forcing a second ground path.

## How it works (3 layers of "how?")

- **How?** Pick one point where circuit ground meets the chassis.

  - **And how does that work?** Cable shields terminate to chassis at the entry point, at one end, so shield currents stay out of the signal ground.

    - **And how does that work?** Everything else is insulated from the chassis so no loop forms.

## Why it matters (3 layers of "why?")

- **Why?** NASA-HDBK-4001A frames grounding as an architecture: decide where each return goes, deliberately.

  - **But why?** The [[Pelican case integration|Pelican case]] is plastic, so there is no chassis to bond; shields end at [[Static test measurement box|the box]] end only.

    - **But why?** If a metal base plate is added for the two boards, it must bond at one point, or it will join the grounds the [[Optocoupler|opto]] was meant to separate.

## How we used it
Shield grounded at the box end only; no chassis bond (plastic case). Flagged for any future metal base plate.

## Sources
- [[NASA-HDBK-4001A Electrical grounding architecture]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Signal returns isolated from shields (5.2.3)]]

![[NASA-HDBK-4001A Electrical grounding architecture#Pigtail shield terminations]]

## Related
- [[Ground loop]]
- [[Pelican case integration]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
