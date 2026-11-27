---
aliases:
  - "netclasses"
  - "net class"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Netclass

> [!abstract] Definition
> A named set of nets that share routing rules ([[Track width|track width]], clearance, via size).

## On our boards

![[netcls_board1_pcb.png]]
**Board 1 PCB.** PYRO_ARMED_12V (green, HiCurrent class) and 5V_SYS (magenta, Power class) get wider default tracks than signals.

![[netcls_board1_3d.png]]
**Board 1 3D.**

![[netclass_board1_widths.gif]]
**GIF.** The three Board 1 netclasses and their track widths (clearance 0.15/0.15/0.20 mm).

## How it works (3 layers of "how?")

- **How?** Assign nets to a class in the project.

  - **And how does that work?** The router and [[DRC]] use that class\'s rules.

    - **And how does that work?** Custom [[Custom design rules|.kicad_dru]] rules can add conditions.

## Why it matters (3 layers of "why?")

- **Why?** Fire/pyro nets need wide tracks; ISO nets need extra clearance.

  - **But why?** [[LC1]]: FIRE 0.8 mm / 0.2 mm / 1.0-0.5 [[Via|vias]], PWR 0.5 mm, default 0.2 ([[LC1 DEC-012 Net classes FIRE 0.8 mm 0.2 mm clearance 1.0-0.5 mm vias|LC1 DEC-012]]).

    - **But why?** Carrier: [[Isolation clearance|ISO netclass]] keeps B1_GND ≥ 0.8 mm from box copper. [[Board 1]]: HiCurrent for pyro.

## How it fails if done wrong
pcbnew SaveBoard overwrites the .kicad_pro and drops netclasses, so LC1 write_project() runs after every save.

## Related
- [[Clearance]]
- [[Custom design rules]]
- [[Isolation clearance]]
