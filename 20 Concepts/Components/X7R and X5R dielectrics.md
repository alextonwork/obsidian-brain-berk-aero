---
aliases:
  - "X7R"
  - "X5R"
  - "Class 2 dielectric"
tags:
  - component
  - capacitor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# X7R and X5R dielectrics

> [!abstract] Definition
> Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High [[Dielectric constant|permittivity]], but lose capacitance with [[MLCC DC bias derating|DC bias]] and age logarithmically.

## How it works (3 layers of "how?")

- **How?** The code is (low temp)(high temp)(tolerance over that range).

  - **And how does that work?** The ±15 % is at zero bias: DC bias loss is extra.

    - **And how does that work?** Ageing loses a few % per decade-hour, reset by heating above the Curie point (soldering).

## Why it matters (3 layers of "why?")

- **Why?** They are the only way to get µF in small packages for [[Decoupling capacitor|decoupling]] and bulk.

  - **But why?** Every design rule here specifies X5R/X7R with a voltage rating chosen for DC bias.

    - **But why?** [[LC1]]'s small 100n/10n/47n parts are 50 V X7R: cheap, and the bias loss is negligible at 3.3-8.4 V.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Larger chips crack more (1210 rule of thumb)]]

## Related
- [[MLCC]]
- [[MLCC DC bias derating]]
- [[C0G dielectric]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
