---
aliases:
  - "CAF"
tags:
  - reliability
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Conductive anodic filament

> [!abstract] Definition
> **CAF**: copper filaments that grow inside the [[FR-4|laminate]] along glass fibres between two conductors at different voltages (usually closely spaced [[Via|vias]]), eventually shorting them.

## On our boards

![[caf_board1_pcb.png]]
**Board 1 PCB.** Closest via pair on different nets: hole-wall gap 0.47 mm (JLC rule: via hole-to-hole $\ge 0.2$ mm). Both nets highlighted.

![[caf_filament_growth.gif]]
**GIF.** A CAF filament grows along a glass fibre from cathode via to anode via under bias and humidity until it shorts them.

## How it works (3 layers of "how?")

- **How?** Drilling cracks the resin-glass bond, leaving a path along a fibre.

  - **And how does that work?** Moisture and bias drive copper ions from the anode along that path.

    - **And how does that work?** The filament grows until it bridges to the cathode.

## Why it matters (3 layers of "why?")

- **Why?** Coarse glass weaves like [[JLC04161H-7628 stackup|7628]] have bigger fibre bundles and more risk.

  - **But why?** Risk scales with voltage and inverse [[Clearance|spacing]].

    - **But why?** [[Board 1]] max is about 13 V on the pyro nets with hole spacing ≥ [[DRC]], so it was accepted as low risk ([[B1 FND-023 CAF risk on 7628 glass between closely spaced vias at|FND-023]]).

## Sources
- [[Sood Building reliable PCBs lessons learned]]
- [[Sood PCB quality metrics that drive reliability]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Sood PCB quality metrics that drive reliability#CAF and 7628 glass]]

## Related
- [[Electrochemical migration]]
- [[FR-4]]
- [[JLC04161H-7628 stackup]]
- [[Sood PCB quality metrics that drive reliability]]
