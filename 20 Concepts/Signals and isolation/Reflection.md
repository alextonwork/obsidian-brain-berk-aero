---
aliases:
  - "reflections"
  - "reflection coefficient"
  - "impedance mismatch"
tags:
  - rf
  - signal-integrity
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Reflection

> [!abstract] Definition
> When a fast edge on a transmission line meets a change of impedance, part of it bounces back. The size and sign are set by the reflection coefficient.

## On our boards

![[refl_board1_pcb.png]]
**Board 1 PCB.** FND-007: the GPS feed went from 18 mm at ~68 Ω to 6.1 mm at 51 Ω.

![[refl_board1_3d.png]]
**Board 1 3D.**

![[reflection_coefficient.gif]]
**GIF.** 68 Ω on a 50 Ω system reflects ~2.3 % of the power; 51 Ω is ~0.01 %.

## How it works (3 layers of "how?")

- **How?** Every trace or cable has a characteristic impedance $Z_0$ set by its geometry ([[Microstrip impedance]]).

  - **And how does that work?** An edge travels at $v \approx c/\sqrt{\varepsilon_{eff}}$; at a mismatch $\Gamma = (Z_L - Z_0)/(Z_L+Z_0)$ of it returns.

    - **And how does that work?** It matters only when the line is long compared with the edge's rise distance ([[Electrical length]]).

## Why it matters (3 layers of "why?")

- **Why?** GPS at 1.575 GHz has a wavelength of about 10 cm on [[FR-4]], so even a few cm of mismatched trace matters.

  - **But why?** CAN at 1 Mbit needs termination because cables are metres long.

    - **But why?** Short [[SPI]] at a few MHz does not care.

## How we used it
[[GPS antenna feed|GPS feed]] redesigned to 51 Ω ([[B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm|B1 FND-007]]); CAN termination at the bus ends.

## Related
- [[Microstrip impedance]]
- [[Electrical length]]
- [[CAN bus termination]]
- [[GPS antenna feed]]
