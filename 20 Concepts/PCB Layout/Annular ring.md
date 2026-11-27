---
aliases:
  - "annular rings"
  - "ring"
tags:
  - fab
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Annular ring

> [!abstract] Definition
> The copper ring left around a drilled hole: $(D_{pad} - D_{hole})/2$.

## On our boards

![[ring_carrier_pcb.png]]
**Carrier v3 PCB.** J8 (load-cell terminal): through-hole pads with a generous ring for hand soldering.

![[ring_carrier_3d.png]]
**Carrier v3 3D.**

![[ring_board1_pcb.png]]
**Board 1 PCB.** Small vias near U9 (TPS61088): ring 0.125-0.15 mm.

![[ring_board1_3d.png]]
**Board 1 3D.**

![[annular_ring_formula.gif]]
**GIF.** $\text{ring}=(D_{pad}-D_{hole})/2$: a bigger hole needs a bigger pad for the same ring.

## How it works (3 layers of "how?")

- **How?** Drills wander a little and the layers misregister.

  - **And how does that work?** A bigger ring tolerates more wander before the hole breaks out of the pad.

    - **And how does that work?** ECSS 70-12C 7.5.3: component pad hole + ≥ 0.8 mm, via pad hole + ≥ 0.6 mm.

## Why it matters (3 layers of "why?")

- **Why?** Breakout weakens the joint and can crack the plating connection.

  - **But why?** NASA Sood: thin annular rings are a known failure mechanism.

    - **But why?** [[Carrier v3]] raised [[NPTH and PTH|PTH]] [[Pad size|pads]] 1.7 → 1.8 mm and [[Via|vias]] 0.6 → 0.9 mm pad ([[CV3 FND-05 26 vias are 0.6 mm pad 0.3 mm drill (+0.3); LR-06 asks for|CV3 FND-05]], [[CV3 FND-06 All 2.54 mm socketheader pads are 1.7 mm on a 1.0 mm hole|CV3 FND-06]]).

## The math
$$AR = \frac{D_{pad}-D_{hole}}{2}$$ [[Carrier v2]] via 0.6/0.3 → 0.15 mm ring; v3 0.9/0.3 → 0.3 mm.

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[Sood Building reliable PCBs lessons learned]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Pad size for component holes (7.5.3d)]]

![[ECSS-Q-ST-70-12C Design rules for PCBs#Pad size for vias (7.5.3f)]]

## Related
- [[Via]]
- [[Pad size]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
