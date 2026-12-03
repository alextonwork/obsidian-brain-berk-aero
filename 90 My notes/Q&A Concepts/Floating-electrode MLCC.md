---
aliases:
  - "fail-open MLCC"
  - "fail-open capacitor"
  - "open-mode MLCC"
  - "floating electrode"
  - "fail-open / floating-electrode MLCC"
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

# Floating-electrode MLCC

> [!abstract] Definition
> An MLCC built as two capacitors in series inside one chip: electrodes from each end overlap a "floating" electrode in the middle instead of each other. A crack near one end usually breaks only one half, so the part fails open (or loses capacitance) instead of shorting.

## On our boards

![[mlcc_crack_board1_3d.png]]
**Board 1 3D.** C47 (10 µF 25 V X5R capacitor, 1206), on the armed 12 V pyro net, where a short is the hazard.

![[floating_electrode.gif]]
**GIF.** Standard MLCC: a crack bridges plates of both ends (short). Floating-electrode MLCC: the crack only crosses one series half, so the part fails open.

## How it works (3 layers of "how?")

- **How?** The electrodes from the left and right ends never overlap each other.

  - **And how does that work?** Each overlaps a middle electrode that connects to neither end, making two capacitors in series.

    - **And how does that work?** A flex crack starts at one termination and usually crosses only that half, so a direct short between the ends is unlikely.

## Why it matters (3 layers of "why?")

- **Why?** Safe choice for caps directly across a battery or power rail, where a short could start a fire.

  - **But why?** Often combined with a flexible termination for the best protection ("fail-open" parts).

    - **But why?** Cost: two caps in series give less capacitance for the same size, so the part is bigger or lower in value.

## The math
Two equal halves in series: $$C = \frac{C_1 C_2}{C_1 + C_2} = \frac{C_1}{2}$$

## How we used it
Worth considering for MLCCs straight across [[Board 1]]'s armed 12 V pyro net and battery input, where a short is the hazard.

## Related
- [[Flexible-termination MLCC]]
- [[Avionics MLCC crack mitigation]]
- [[MLCC]]
- [[MLCC cracking]]
- [[Flex crack]]
