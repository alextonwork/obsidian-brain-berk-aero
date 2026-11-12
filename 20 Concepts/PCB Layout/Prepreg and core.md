---
aliases:
  - "prepreg"
  - "core"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Prepreg and core

> [!abstract] Definition
> The two dielectric materials in a multilayer PCB. **Core** is fully cured [[FR-4|laminate]] with copper on both sides; **prepreg** is resin-impregnated glass cloth that is cured during lamination to bond layers.

## How it works (3 layers of "how?")

- **How?** Glass weave styles ([[JLC04161H-7628 stackup|7628]], 2116, 1080...) differ in thickness and resin content.

  - **And how does that work?** Resin content changes the effective εr.

    - **And how does that work?** Lamination presses cores and prepreg together under heat.

## Why it matters (3 layers of "why?")

- **Why?** The prepreg under the top layer sets [[Microstrip impedance|microstrip impedance]].

  - **But why?** Coarse weaves leave resin-poor gaps that can host [[Conductive anodic filament|CAF]].

    - **But why?** Fabs publish their stackups so designers can calculate.

## Related
- [[Stackup]]
- [[Dielectric constant]]
- [[Conductive anodic filament]]
- [[FR-4]]
