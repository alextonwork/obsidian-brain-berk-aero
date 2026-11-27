---
aliases:
  - "one via per amp"
tags:
  - layout
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Vias per amp

> [!abstract] Definition
> A rule of thumb (TI SLVA773): use about one standard via per amp when a high current changes layers.

## On our boards

![[vpa_lc1_pcb.png]]
**LC1 PCB.** FIRE netclass vias are 1.0 / 0.5 mm (DEC-012); several in parallel at each layer change.

![[vpa_lc1_sch.png]]
**LC1 schematic.**

![[via_current_estimate.gif]]
**GIF.** Rough sizing: count vias so each carries ≤ its estimate, then add margin.

## How it works (3 layers of "how?")

- **How?** A 0.3 mm [[Via|plated via]] has a few mΩ and limited current capacity.

  - **And how does that work?** Several in parallel share current and lower inductance.

    - **And how does that work?** [[Board 1]]: 5V_SYS 49 vias at 3.1 A peak, VSYS 10.

## Why it matters (3 layers of "why?")

- **Why?** A single via at 5 A would heat and could fuse.

  - **But why?** [[Via inductance]] adds to [[Hot loop|hot loops]].

    - **But why?** Cheap to add.

## Sources
- [[TI SLVA773 Five steps to a good boost layout]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 1 output capacitor first]]

## Related
- [[Via]]
- [[Power pours]]
- [[TI SLVA773 Five steps to a good boost layout]]
