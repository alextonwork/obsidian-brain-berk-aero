---
aliases:
  - "derate"
  - "derating rule"
  - "voltage derating"
  - "stress ratio"
tags:
  - reliability
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Derating

> [!abstract] Definition
> Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 requires a derating rule for every part type; NASA EEE-INST-002 gives the numbers.

## On our boards

![[derating_board1_pcb.png]]
**Board 1 PCB.** Voltage derating on C47 (10 µF 25 V), C21 (10 µF 16 V), C22 (22 µF 10 V) and TVS D1 (SMAJ14A). Highlighted: the 12 V armed pyro net.

![[derating_board1_sch.png]]
**Board 1 schematic.** Parts chosen with $V_{applied}/V_{rated} \le 0.5$.

![[derating_board1_3d.png]]
**Board 1 3D.** Same parts in the r37 render.

![[derating_stress_ratio_board1.gif]]
**GIF.** Stress ratio $V_{applied}/V_{rated}$ for Board 1 parts (pack 3S max 12.6 V, rails 5.0 V and 3.3 V).

## How it works (3 layers of "how?")

- **How?** Pick a stress ratio: applied / rated.

  - **And how does that work?** Apply a rule per part type (e.g. ceramic caps ≤ 50 % voltage; resistors ≤ 50-60 % power; semiconductors $T_J$ limits).

    - **And how does that work?** Check each part against it and record the result.

## Why it matters (3 layers of "why?")

- **Why?** Failure rates rise steeply with stress (Arrhenius for temperature, power laws for voltage).

  - **But why?** Ratings are absolute maxima at ideal conditions, not operating points.

    - **But why?** The derating table is evidence: [[Carrier v3|carrier v3]] `evidence/03_analysis/derating.md`, [[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|LC1 DEC-022]], [[Board 1]] FND-013.

## The math
Stress ratio $S = X_{applied}/X_{rated}$. Arrhenius acceleration: $AF = e^{\frac{E_a}{k}\left(\frac1{T_1}-\frac1{T_2}\right)}$; roughly 2× failure rate per 10 °C. Example: 5 V on a 16 V cap: $S = 0.31$; on 6.3 V: $S = 0.79$ (fails a 50 % rule).

## How we used it
All boards. [[LC1]] also derates the [[Ferrite bead|ferrite beads]] (FB1/FB2 12 A part replaces a 2.9 A part below the 4.81 A [[eFuse]] limit, [[LC1 DEC-019 FB1FB2 (fire leads) changed from BLM31KN601SN1L to|DEC-019]]) and the switch contacts (1.9×).

## Sources
- [[NASA-STD-8739.10 EEE parts assurance]]
- [[NASA EEE-INST-002 parts selection and derating]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-STD-8739.10 EEE parts assurance#Derating must be specified and analysed (5.3.1)]]

## Related
- [[MLCC DC bias derating]]
- [[Pulse power rating]]
- [[Junction temperature]]
- [[NASA-STD-8739.10 EEE parts assurance]]
