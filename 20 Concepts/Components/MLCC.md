---
aliases:
  - "MLCCs"
  - "ceramic capacitor"
  - "ceramic capacitors"
  - "ceramic cap"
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

# MLCC

> [!abstract] Definition
> **Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default [[Decoupling capacitor|decoupling]] and bulk capacitor on all three boards.

## How it works (3 layers of "how?")

- **How?** Capacitance $C = \varepsilon_0\varepsilon_r N A/d$ grows with layer count and [[Dielectric constant|permittivity]].

  - **And how does that work?** Class 1 dielectrics ([[C0G dielectric|C0G]]) are stable; Class 2 ([[X7R and X5R dielectrics|X5R]], X7R) give much more capacitance but lose it with voltage, temperature and age.

    - **And how does that work?** Very low ESR/ESL makes them ideal for fast decoupling.

## Why it matters (3 layers of "why?")

- **Why?** Small, cheap and fast, which switching converters need.

  - **But why?** But Class 2 parts lose a large fraction of capacitance at DC bias ([[MLCC DC bias derating]]) and crack under flex ([[MLCC cracking]]).

    - **But why?** So every MLCC needs a voltage, dielectric and size chosen deliberately, which [[Board 1]] originally lacked (FND-013).

## The math
$$C = \frac{\varepsilon_0 \varepsilon_r N A}{d}$$ Thinner layers $d$ give more C but higher field $E = V/d$, which is exactly what drives DC-bias loss and breakdown.

## How we used it
All boards. Board 1: no MLCC 1210 or larger (cracking rule); biggest are [[Package types|1206]] boost caps. [[LC1]]: every ceramic at ≤ 50 % of rating ([[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|DEC-022]]); C28 is a 1210 C0G (stability over crack size).

## Sources
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
- [[KEMET C0G MLCC catalog]]

## Related
- [[MLCC DC bias derating]]
- [[MLCC cracking]]
- [[C0G dielectric]]
- [[X7R and X5R dielectrics]]
- [[Decoupling capacitor]]
- [[Derating]]
