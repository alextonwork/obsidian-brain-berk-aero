---
aliases:
  - "soft termination"
  - "flex termination"
  - "flex-term"
  - "flexible termination"
  - "flexible-termination variant"
  - "soft-termination MLCC"
  - "flex-term MLCC"
tags:
  - concept
  - qa
  - component
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Flexible-termination MLCC

> [!abstract] Definition
> An MLCC variant whose end caps include a soft, conductive polymer layer (silver-filled epoxy) between the base metal and the nickel/tin plating, so the [[MLCC terminations|termination]] can give a little when the board bends.

## On our boards

![[mlcc_crack_board1_pcb.png]]
**Board 1 PCB.** C47 (10 µF 25 V X5R capacitor, 1206) near the pyro terminals: the first candidate for a flex-term part.

![[flex_term_vs_standard.gif]]
**GIF.** Same board bend: the standard part cracks at the termination; the flex-term part's polymer layer gives instead.

## How it works (3 layers of "how?")

- **How?** A normal end cap is all metal, so board strain goes straight into the ceramic at the termination edge.

  - **And how does that work?** In a flex-term part the polymer layer deforms or peels first and soaks up that strain.

    - **And how does that work?** If it is overstressed, the polymer layer separates (usually an open or loss of capacitance) before the ceramic cracks (a possible short).

## Why it matters (3 layers of "why?")

- **Why?** It tolerates much more board bending than a standard part, which is why it is the standard fix for big MLCCs near edges, holes or connectors.

  - **But why?** It turns the worst failure (short across a rail) into a milder one (open).

    - **But why?** Costs: slightly higher resistance, higher price, and a smaller range of values.

## How we used it
Candidate for [[Board 1]] C47 (10 µF 25 V X5R capacitor, 1206) on the armed 12 V pyro net, where a short would be dangerous, and for any big MLCC that ends up near an edge or mounting hole.

## Related
- [[MLCC terminations]]
- [[Floating-electrode MLCC]]
- [[Avionics MLCC crack mitigation]]
- [[MLCC cracking]]
- [[Flex crack]]
