---
aliases:
  - "stack-up"
  - "layer stack"
  - "4-layer stackup"
tags:
  - layout
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Stackup

> [!abstract] Definition
> The order, thickness and material of every copper and dielectric layer in a PCB.

![[board1_r35_layers.png]]

## How it works (3 layers of "how?")

- **How?** Copper layers are separated by [[Prepreg and core|core]] (cured [[FR-4|laminate]]) and prepreg (glass cloth with resin that bonds the layers).

  - **And how does that work?** Each dielectric has a thickness and a relative [[Dielectric constant|permittivity]] $\\varepsilon_r$.

    - **And how does that work?** These set trace impedance, plane-to-signal [[Clearance|spacing]] and capacitance between layers.

## Why it matters (3 layers of "why?")

- **Why?** Impedance calculations need the real thickness and εr ([[Microstrip impedance]]).

  - **But why?** A plane close under the signal layer gives tight return loops.

    - **But why?** So [[Board 1]] and [[LC1]] assume [[JLC04161H-7628 stackup|JLC04161H-7628]], and bro must pick it at order ([[B1 UNK-003 PCB stackup at the fab|B1 UNK-003]]).

## How we used it
Board 1: 4 layers 1.6 mm, JLC04161H-7628, 1 oz/1 oz. LC1: 4 layers, In1/In2 GND. [[Carrier v3]]: 2 layers, B.Cu as plane.

## Alternatives we did not choose
- [[4-layer carrier board]]

## Sources
- [[JLCPCB JLC04161H-7628 stackup data]]

## Related
- [[JLC04161H-7628 stackup]]
- [[Prepreg and core]]
- [[Dielectric constant]]
- [[Solid ground plane]]
