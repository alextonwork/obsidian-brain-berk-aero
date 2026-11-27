---
aliases:
  - "SW node"
  - "SW"
  - "switch-node"
tags:
  - power
  - layout
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Switch node

> [!abstract] Definition
> The node between a converter's switch(es) and its inductor (SW). It swings between ground and the input/output voltage at the [[Switching frequency|switching frequency]] with very fast edges.

## On our boards

![[swnode_board1_pcb.png]]
**Board 1 PCB.** BOOST_SW (green) kept short: a big, fast-switching copper area is an antenna.

![[swnode_board1_sch.png]]
**Board 1 schematic.**

![[swnode_board1_3d.png]]
**Board 1 3D.**

![[switch_node_boost.gif]]
**GIF.** Large $dV/dt$ on the SW node couples noise capacitively, so its copper area stays small.

## How it works (3 layers of "how?")

- **How?** Each edge moves the node by several volts in nanoseconds (high dv/dt).

  - **And how does that work?** Any copper on it acts as one plate of a capacitor to neighbouring traces: $i = C\,dv/dt$ is injected into them.

    - **And how does that work?** So the SW copper should be just big enough to carry the current, and nothing sensitive should run next to or under it.

## Why it matters (3 layers of "why?")

- **Why?** Too small and it overheats; too large and it radiates and couples.

  - **But why?** On [[Board 1]] the [[I2C]] lines leave the charger right past SW, so their coupling was estimated (about 0.1 pF, a few mV) and accepted with a scope check at [[Bring-up procedure|bring-up]] ([[B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass|B1 FND-017]]).

    - **But why?** The charger SW was moved to an In2 [[Copper pour|pour]] so the top layer could carry the [[PMID capacitor loop|PMID]] ground ([[BQ25622]] §11.1 step 5).

## The math
Coupled current: $i = C_c\,\frac{dV}{dt}$. With 0.1 pF and 5 V in 5 ns: $i = 0.1\,\text{pF}\times 1\,\text{V/ns} = 0.1$ mA, a short spike of a few mV on a pulled-up I2C line.

## How we used it
Board 1 boost SW 9 mm² on F.Cu; charger SW crosses on In2 (about 6 mm, 1.7-2.1 mm wide) with 3+4 [[Via|vias]] ([[B1 CHG-004 Charger PMID loop|B1 CHG-004]], [[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm|B1 FND-018]]).

## Sources
- [[TI SLVA773 Five steps to a good boost layout]]
- [[TI BQ25622 datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 2 inductor and switch node]]

## Related
- [[Hot loop]]
- [[Capacitive coupling]]
- [[Boost converter]]
- [[TI SLVA773 Five steps to a good boost layout]]
