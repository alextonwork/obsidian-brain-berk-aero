---
aliases:
  - "ISO netclass"
  - "ISO clearance"
tags:
  - layout
  - isolation
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Isolation clearance

> [!abstract] Definition
> Extra copper [[Clearance|spacing]] between two circuits that must never connect, such as [[Board 1]] ground and [[Static test measurement box|the box]] ground on [[Carrier v3|the carrier]].

## How it works (3 layers of "how?")

- **How?** B1_GND lives on its own island at J19 and the [[Optocoupler|opto]] LED side.

  - **And how does that work?** A custom [[DRC]] rule (ISO netclass) enforces ≥ 0.8 mm.

    - **And how does that work?** The opto bridges the gap with light, not copper.

## Why it matters (3 layers of "why?")

- **Why?** A contaminated or too-narrow gap could leak current and tie the grounds.

  - **But why?** Verified by geometry script: nearest carrier copper 0.80 mm (B.Cu), 1.50 mm (F.Cu).

    - **But why?** NASA-HDBK-4001A asks for hard [[Galvanic isolation|isolation]] ≥ 1 MΩ across such interfaces.

## Related
- [[Galvanic isolation]]
- [[Optocoupler]]
- [[Netclass]]
