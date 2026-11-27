---
aliases:
  - "thermal reliefs"
  - "thermal spokes"
tags:
  - layout
  - assembly
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Thermal relief

> [!abstract] Definition
> Connecting a pad to a [[Copper pour|copper pour]] through a few thin spokes instead of solid copper.

## On our boards

![[thermal_board1_pcb.png]]
**Board 1 PCB.** GND pours use "thru-hole only" thermals: THT pins like A1 (Teensy 4.1) GND get 0.3 mm spokes, SMD pads join solid.

![[thermal_board1_3d.png]]
**Board 1 3D.**

![[thermal_relief_spokes.gif]]
**GIF.** Spokes limit heat flow into the plane so the joint reaches solder temperature.

## How it works (3 layers of "how?")

- **How?** Usually 2-4 spokes of fixed width.

  - **And how does that work?** The spokes slow heat flowing from the pad into the plane.

    - **And how does that work?** So a [[Hand soldering|soldering iron]] can bring the pad up to temperature.

## Why it matters (3 layers of "why?")

- **Why?** A through-hole pad solid to a big plane is very hard to hand-solder (cold joints).

  - **But why?** SMD [[Pad size|pads]] are reflowed, so solid connection gives better ground and heat ([[CV3 DEC-11 Zone fill thermal relief on through-hole pads only, solid|CV3 DEC-11]]).

    - **But why?** ECSS 70-12C 14.3.3j asks for thermal relief on [[NPTH and PTH|PTH]] to planes.

## How we used it
[[Board 1]] and carrier: SMD solid, THT thermal relief.

## Alternatives we did not choose
- [[Thermal relief everywhere]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Track width into a through-hole pad (14.3.5a)]]

## Related
- [[Starved thermal relief]]
- [[Copper pour]]
- [[Hand soldering]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
