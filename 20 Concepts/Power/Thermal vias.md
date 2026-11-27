---
aliases:
  - "thermal via"
  - "via array"
tags:
  - thermal
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Thermal vias

> [!abstract] Definition
> An array of plated holes under a part's exposed pad that conducts heat into inner and bottom copper.

## On our boards

![[thvia_lc1_pcb.png]]
**LC1 PCB.** Via array under the U5 (TPS26636) exposed pad.

![[thvia_lc1_sch.png]]
**LC1 schematic.**

![[thvia_board1_pcb.png]]
**Board 1 PCB.** GND vias around U9 (TPS61088) carry heat into the In1 plane.

![[thvia_board1_3d.png]]
**Board 1 3D.**

![[thermal_vias_parallel.gif]]
**GIF.** $\theta_{total}\approx\theta_{via}/N$ (via estimate from $\theta=L/(kA)$ of the copper barrel).

## How it works (3 layers of "how?")

- **How?** Each plated barrel is a small copper tube.

  - **And how does that work?** Many in parallel lower the [[Thermal resistance|thermal resistance]] to the planes.

    - **And how does that work?** They also give the exposed pad a low-inductance ground.

## Why it matters (3 layers of "why?")

- **Why?** Power ICs dump most of their heat through the exposed pad.

  - **But why?** Without [[Via|vias]] the pad heats the top copper only.

    - **But why?** But a via with only one thermal spoke to the [[Copper pour|pour]] is "starved" — the [[KiCad 7 versus KiCad 10|KiCad 10]] [[DRC]] caught 4 on [[TPS2557|U12]]/U13 ([[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7|B1 FND-019]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[JPL PD-ED-1226 Thermal design practices#Limit junction temperature]]

## Related
- [[Thermal resistance]]
- [[Thermal relief]]
- [[Starved thermal relief]]
- [[JPL PD-ED-1226 Thermal design practices]]
