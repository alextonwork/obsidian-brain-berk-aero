---
aliases:
  - "RTV staking"
  - "strain relief"
  - "stake"
tags:
  - assembly
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Staking

> [!abstract] Definition
> Bonding heavy or tall parts and wires to the board with RTV or epoxy so vibration loads go through the adhesive, not the solder joints.

## On our boards

![[staking_board1_pcb.png]]
**Board 1 PCB.** A1 (Teensy 4.1) and BZ1 (buzzer) are the heavy parts; staking sends vibration load through adhesive, not the solder.

![[staking_board1_3d.png]]
**Board 1 3D.**

![[staking_force_vs_g.gif]]
**GIF.** Joint load grows linearly with part mass and vibration level; parts above about 5 g get staked.

## How it works (3 layers of "how?")

- **How?** Apply adhesive between the part body and the board, or around a wire at the board edge.

  - **And how does that work?** It stiffens the mass-spring system and raises its resonance.

    - **And how does that work?** Strain relief keeps cable pull off the [[Pad size|pads]].

## Why it matters (3 layers of "why?")

- **Why?** ECSS-Q-ST-70-61 calls for staking parts above a mass threshold.

  - **But why?** The NASA SpaceCube analysis shows solder-joint fatigue is driven by [[Board flex|board flex]] near heavy parts.

    - **But why?** A [[VTVL avionics system|VTVL]] vehicle and a static fire stand both vibrate hard; [[Board 1]]'s [[Teensy 4.1|Teensy]] and radio sit in friction sockets that would walk out (FND-015).

## How we used it
Board 1: stake [[Arming plug|XT30]] pigtails, screw terminals, L1/L_BOOST1; plan a socket hold-down for the Teensy and radio.

## Sources
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[NASA SpaceCube life cycle analysis (physics of failure)]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-61C High reliability assembly#Parts over 5 g must be supported]]

![[NASA SpaceCube life cycle analysis (physics of failure)#Conclusion]]

## Related
- [[Solder joint fatigue]]
- [[Hand soldering]]
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[NASA SpaceCube life cycle analysis (physics of failure)]]
