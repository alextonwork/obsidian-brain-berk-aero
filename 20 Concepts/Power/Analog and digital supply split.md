---
aliases:
  - "3V3_A"
  - "+5VA"
  - "analog rail"
tags:
  - power
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Analog and digital supply split

> [!abstract] Definition
> Feeding sensitive analog parts from a filtered branch of a rail ([[Board 1]] 3V3_A via a ferrite) or from a separate low-noise regulator (carrier +5VA via [[LP2985]]), instead of the same copper as digital loads.

## On our boards

![[adsplit2_board1_pcb.png]]
**Board 1 PCB.** 3V3_D (green) feeds FB1 (600 Ω bead), whose output 3V3_A (magenta) supplies the sensors.

![[adsplit2_board1_sch.png]]
**Board 1 schematic.** FB1 (ferrite bead) splits the digital and analog 3.3 V rails.

![[adsplit2_board1_3d.png]]
**Board 1 3D.**

![[ferrite_split_impedance.gif]]
**GIF.** The bead is near 0 Ω at DC and blocks MHz noise from the digital side.

## How it works (3 layers of "how?")

- **How?** A [[Ferrite bead|ferrite bead]] plus capacitors forms a low-pass filter for MHz noise.

  - **And how does that work?** A separate [[LDO]] gives an independent clean rail.

    - **And how does that work?** Ground stays one net; only the supply is split.

## Why it matters (3 layers of "why?")

- **Why?** Digital loads (MCU, SD card, radio) pull fast current spikes that ripple a shared rail.

  - **But why?** Sensors and ADC references turn that ripple into measurement noise.

    - **But why?** The main design keeps SD current spikes off the analog rail.

## Related
- [[Ferrite bead]]
- [[LDO]]
- [[Analog and digital zoning]]
