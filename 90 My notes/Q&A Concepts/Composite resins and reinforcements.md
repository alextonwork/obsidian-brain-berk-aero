---
aliases:
  - "laminate grades"
  - "G-10"
  - "G-11"
  - "G-7"
  - "GPO-3"
  - "epoxy resin"
  - "phenolic"
  - "glass fiber"
  - "carbon fiber"
  - "resins and reinforcements"
  - "Common resins and reinforcements"
tags:
  - concept
  - qa
  - material
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Composite resins and reinforcements

> [!abstract] Definition
> The two halves of a composite: the **resin** (matrix) and the **reinforcement** (fibers or sheets). Which ones you combine sets the strength, heat resistance and electrical behaviour.

## On our boards

![[fr4_board1_3d.png]]
**Board 1 3D.** Glass fiber + epoxy (FR-4): the most common resin and reinforcement pairing.

![[resins_reinforcements.gif]]
**GIF.** Pick a resin and a reinforcement and you get a laminate grade: glass + epoxy = FR-4 / G-10, glass + silicone = G-7, glass + polyester = GPO-3.

## How it works (3 layers of "how?")

- **How?** Resins: epoxy (strong adhesive and structural workhorse), polyester and vinyl ester (low cost, easy to mold), phenolic (chemical and moisture resistance, electrical insulation), silicone (high heat stability).

  - **And how does that work?** Reinforcements: glass fiber (most common, strong in tension, low cost), carbon fiber (best strength for its weight), aramid, mica, and cloth or paper laminates.

    - **And how does that work?** Laminate grades combine the two: FR-4 and G-10 are glass-epoxy (FR-4 adds flame retardant), G-11 is a higher-temperature glass-epoxy, G-7 is glass-silicone, and GPO-3 is glass-polyester.

## Why it matters (3 layers of "why?")

- **Why?** FR-4 is the PCB default because glass-epoxy balances strength, insulation, cost and flame rating.

  - **But why?** G-10 / FR-4 sheet also makes good spacers, stiffener bars and insulating mounting plates ([[PCB stiffening]]).

    - **But why?** Carbon fiber conducts electricity, so it cannot be a PCB substrate, and boards mounted on carbon-fiber structure need insulating standoffs.

## Sources
- https://www.atlasfibre.com/designing-with-thermoset-composites/
- https://thegundcompany.com/materials/thermoset-rigid-composites/
- https://en.wikipedia.org/wiki/Thermoset_polymer_matrix
- https://www.instron.com/en/resources/blog/2014/april/thermoset-and-thermoplastic-composites-what-is-the-difference/

## Related
- [[Rigid thermoset composite]]
- [[FR-4]]
- [[Cure cycle]]
- [[Thermoplastics]]
- [[PCB stiffening]]
