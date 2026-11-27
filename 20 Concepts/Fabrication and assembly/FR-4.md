---
aliases:
  - "FR4"
  - "laminate"
tags:
  - fab
  - material
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# FR-4

> [!abstract] Definition
> The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C.

## On our boards

![[fr4_board1_pcb.png]]
**Board 1 PCB.** The whole 74 x 140 mm board is 4 layers of FR-4, 1.6 mm thick (JLC04161H-7628 stackup).

![[fr4_board1_3d.png]]
**Board 1 3D.** Green solder mask over FR-4.

![[fr4_modulus_vs_temperature.gif]]
**GIF.** FR-4 softens quickly above its glass transition $T_g$; keep reflow time above it short.

## How it works (3 layers of "how?")

- **How?** Glass cloth (style [[JLC04161H-7628 stackup|7628]], 2116, 1080...) is impregnated with resin.

  - **And how does that work?** Cured sheets are cores; partly cured sheets are [[Prepreg and core|prepreg]], used to bond layers.

    - **And how does that work?** Its [[Dielectric constant|dielectric constant]] sets impedance; its glass weave sets [[Conductive anodic filament|CAF]] and skew risk.

## Why it matters (3 layers of "why?")

- **Why?** Cheap, strong and good enough to a few GHz.

  - **But why?** Its $\varepsilon_r$ (4.4 used for JLC 7628 prepreg) sets the GPS [[Track width|trace width]].

    - **But why?** Its thermal conductivity is poor (~0.3 W/m·K), so copper and [[Via|vias]] do the heat spreading.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Sood PCB quality metrics that drive reliability#CAF and 7628 glass]]

## Related
- [[Prepreg and core]]
- [[Dielectric constant]]
- [[JLC04161H-7628 stackup]]
- [[Conductive anodic filament]]
- [[Sood PCB quality metrics that drive reliability]]
