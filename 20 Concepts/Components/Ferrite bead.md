---
aliases:
  - "ferrite"
  - "ferrite beads"
  - "FB1"
  - "BLM31SN500"
tags:
  - component
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Ferrite bead

> [!abstract] Definition
> A ferrite sleeve or chip that acts as a frequency-dependent resistor: near zero at DC, hundreds of ohms (mostly resistive) at tens to hundreds of MHz. Used to keep HF noise off a branch.

## On our boards

![[ferrite_board1_pcb.png]]
**Board 1 PCB.** FB1 (600 Ω ferrite bead) between 3V3_D (green) and 3V3_A (magenta).

![[ferrite_board1_sch.png]]
**Board 1 schematic.** FB1 feeds the analog rail 3V3_A from 3V3_D.

![[ferrite_board1_3d.png]]
**Board 1 3D.** FB1 (0603) next to TP10.

![[ferrite_lc1_pcb.png]]
**LC1 PCB.** FB1 and FB2 (12 A ferrite beads) in the pad lead path; FIRE_P/PAD_P and FIRE_N/PAD_N highlighted.

![[ferrite_lc1_sch.png]]
**LC1 schematic.** FB1/FB2 (12 A beads) block RF pickup on the igniter leads.

![[ferrite_bead_impedance.gif]]
**GIF.** $|Z|$ of a 600 Ω @ 100 MHz bead: near 0 Ω at 600 kHz (boost switching), ~600 Ω at 100 MHz where noise is turned to heat.

## How it works (3 layers of "how?")

- **How?** Current makes flux in the ferrite; at high frequency the ferrite's losses turn that flux into heat.

  - **And how does that work?** So it dissipates noise rather than reflecting it like an inductor.

    - **And how does that work?** Its impedance falls with DC current as the ferrite saturates; datasheets give curves.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] feeds [[Analog and digital supply split|3V3_A]] for sensors from 3V3_D through a ferrite.

  - **But why?** [[LC1]] FB1/FB2 sit in the fire leads to keep fast edges and RF off the long [[igniter]] wires.

    - **But why?** The rated current must cover the worst case: the BLM31KN601 is only 2.9 A at 85 °C, below the 4.81 A [[eFuse]] limit, so it was changed to BLM31SN500 (12 A, 1.6 mΩ).

## Sources
- [[Murata BLM31SN ferrite bead spec]]
- [[Murata BLM31KN ferrite bead spec]]

## Related
- [[Analog and digital supply split]]
- [[Derating]]
