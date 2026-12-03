---
aliases:
  - "thermoplastic"
  - "PLA"
  - "PETG"
  - "ABS plastic"
  - "creep"
tags:
  - concept
  - qa
  - material
  - mechanical
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Thermoplastics

> [!abstract] Definition
> Plastics whose molecular chains are not cross-linked, so they soften when heated and harden when cooled, again and again. 3D-printing filaments (PLA, PETG, ABS) and most enclosure plastics are thermoplastics.

## On our boards

![[edge_conn_lc1.png]]
**LC1 render (run 26).** The white JST XH connector housings along the edges are thermoplastic (nylon); the green board under them is a thermoset.

![[thermoplastic_vs_thermoset.gif]]
**GIF.** Heat a thermoplastic and its chains slide apart (it melts); cool it and they lock again. A thermoset's cross-links hold, so it does not melt.

## How it works (3 layers of "how?")

- **How?** The long chains are held together by weak forces, not chemical cross-links.

  - **And how does that work?** Above the plastic's glass transition the chains can slide, so it softens and can be melted and reshaped.

    - **And how does that work?** Under a steady load the chains slowly slide even at room temperature. That slow stretching is called creep.

## Why it matters (3 layers of "why?")

- **Why?** That is why 3D printing and [[Heat-set brass insert|heat-set inserts]] work: you melt the plastic locally.

  - **But why?** It is also why a printed chassis creeps, loses screw tightness, and softens in the sun or near a hot regulator (PLA softens around 55-60 °C, PETG about 80 °C, ABS about 105 °C).

    - **But why?** Compared with thermosets they can be reshaped, but are less stiff and less heat-tolerant ([[Flexible 3D-printed chassis]]).

## Sources
- https://www.instron.com/en/resources/blog/2014/april/thermoset-and-thermoplastic-composites-what-is-the-difference/
- https://en.wikipedia.org/wiki/Thermoset_polymer_matrix

## Related
- [[Rigid thermoset composite]]
- [[Flexible 3D-printed chassis]]
- [[Heat-set brass insert]]
- [[Snap-fit enclosure]]
- [[Glass transition temperature]]
