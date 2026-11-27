---
aliases:
  - "starved thermal"
  - "starved thermals"
  - "starved_thermal"
tags:
  - layout
  - drc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Starved thermal relief

> [!abstract] Definition
> A [[Thermal relief|thermal relief]] where fewer spokes than required actually connect, because other copper blocks the rest.

## On our boards

![[starved_thermal_spokes.gif]]
**GIF.** Neighbouring copper cuts off spokes; with fewer than 2 left, Board 1 DRC (min_resolved_spokes = 2) reports a starved thermal.

![[starved_carrier_pcb.png]]
**Carrier v3 PCB.** THT pins of J8 (load-cell terminal): where a pour meets them, spokes carry the connection. The repo CLAUDE.md notes `min_resolved_spokes 1` syntax in the .kicad_dru.

![[starved_carrier_3d.png]]
**Carrier v3 3D.**

## How it works (3 layers of "how?")

- **How?** Tracks or [[Clearance|clearances]] cut the [[Copper pour|pour]] around the pad.

  - **And how does that work?** The fill can only reach the pad on one side.

    - **And how does that work?** [[KiCad 7 versus KiCad 10|KiCad]] [[DRC]] flags it as starved_thermal.

## Why it matters (3 layers of "why?")

- **Why?** One thin spoke is a high-resistance, unreliable ground.

  - **But why?** [[Carrier v2]] accepted 2; v3 had 7 and fixed them by spoke angle and short stubs ([[CV3 FND-07 Two starved thermal reliefs (J6.8, U1.2) were accepted in|CV3 FND-07]], [[CV3 FND-13 found by KiCad DRC on v3) 7 starved thermal reliefs on|CV3 FND-13]]).

    - **But why?** [[Board 1]]: KiCad 10 found 4 on [[TPS2557|U12]]/U13 exposed-pad [[Via|vias]] that KiCad 7 missed ([[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7|B1 FND-019]]).

## Related
- [[Thermal relief]]
- [[KiCad 7 versus KiCad 10]]
