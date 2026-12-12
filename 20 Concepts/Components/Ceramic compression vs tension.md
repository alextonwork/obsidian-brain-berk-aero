---
aliases:
  - "strong in compression"
  - "weak in tension"
  - "brittle ceramic"
  - "compressive vs tensile strength"
tags:
  - component
  - reliability
  - mechanical
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Ceramic compression vs tension

> [!abstract] Definition
> Ceramics like the BaTiO₃ inside an [[MLCC]] are brittle: they hold up well when squeezed (compression) but break easily when pulled apart (tension). Rule of thumb: about **10×** stronger in compression.

## Visual

![[ceramic_compression_vs_tension.gif]]
**GIF.** Squeezing pushes flaws shut; pulling opens them and they grow into cracks. $\sigma_{comp} \approx 10\,\sigma_{tens}$.

## How it works (3 layers of "how?")

- **How?** Every ceramic body has tiny built-in flaws: pores, grain boundaries, micro-cracks from firing.

  - **And how does that work?** Pulling (tension) opens a flaw and concentrates stress at its tip, so it grows into a crack with nothing to stop it. Squeezing (compression) pushes flaws shut instead.

    - **And how does that work?** Metals survive this by bending (yielding) first. Ceramic cannot yield, so it goes straight from fine to broken.

## Why it matters (3 layers of "why?")

- **Why?** A bent board stretches on the outside of the curve and squeezes on the inside ([[Board flex]]).

  - **But why?** A capacitor on the outside of the curve gets pulled, which is the load ceramic handles worst.

    - **But why?** So [[Flex crack|flex cracks]] come from the stretched side, and the layout rules aim to keep MLCCs from ever being pulled hard ([[MLCC placement for board flex]]).

## The math
$$\sigma_{comp} \approx 10\,\sigma_{tens}$$ Technical ceramics typically have compressive strength in the thousands of MPa and tensile strength in the low hundreds. The exact ratio depends on the material; 10× is the rule of thumb.

## How we used it
This is why [[Board 1]] bans MLCCs 1210 and larger, and why the assembly rules say never pry or flex the board.

## Related
- [[MLCC cracking]]
- [[MLCC]]
- [[Board flex]]
- [[MLCC terminations]]
