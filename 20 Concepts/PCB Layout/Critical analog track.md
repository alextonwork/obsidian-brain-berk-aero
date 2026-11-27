---
aliases:
  - "highly critical analog"
  - "critical tracks"
tags:
  - layout
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Critical analog track

> [!abstract] Definition
> A trace carrying a low-amplitude, high-resolution analog signal. ECSS 70-12C calls these "highly critical": [[Solid ground plane|ground plane]], minimum length, one layer, minimal [[Via|vias]], and priority in [[Placement by noise and function|placement]].

## On our boards

![[critan_carrier_pcb.png]]
**Carrier v3 PCB.** LC_SIG+ (green) and LC_SIG- (magenta) run as a close pair from J8 (load-cell terminal) to the ADC socket, with C8 (10 nF C0G) across them.

![[critan_carrier_3d.png]]
**Carrier v3 3D.**

![[critical_analog_noise_counts.gif]]
**GIF.** At gain 128 one count is about 2.3 nV, so microvolts of pickup are hundreds of counts.

## How it works (3 layers of "how?")

- **How?** [[Load cell]] full scale ≈ 2 mV/V × 3.3 V = 6.6 mV.

  - **And how does that work?** Keep the + and − traces together as a pair so both pick up the same noise ([[Common-mode voltage|common mode]], rejected by the ADC).

    - **And how does that work?** Place the ADC next to the connector so the pair is millimetres long.

## Why it matters (3 layers of "why?")

- **Why?** At [[Programmable gain amplifier|gain 128]], 24-bit, one count is about 3 nV input-referred: µV of pickup is ruinous.

  - **But why?** [[Carrier v2]]: 106/102 mm, two layers, vias ([[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the|CV3 FND-01]]). v3: 9.5/9.5 mm, F.Cu, 0 vias.

    - **But why?** The proposed limit is ≤ 25 mm, one layer, no vias ([[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+|CV3 THR-002]]).

## How we used it
[[Geometry checks script|checks.py]] M1/M2 measure length, layers, vias and length not over plane.

## Alternatives we did not choose
- [[Long shielded pair to the ADS1220]]

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Highly critical signals (13.13.2.3)]]

## Figures
![[carrier_v3_routing_plot.png]]

## Related
- [[Load cell]]
- [[Differential signal]]
- [[Analog and digital zoning]]
- [[Geometry checks script]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
