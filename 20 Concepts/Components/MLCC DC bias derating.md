---
aliases:
  - "DC bias"
  - "DC-bias derating"
  - "capacitance loss with voltage"
tags:
  - component
  - derating
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# MLCC DC bias derating

> [!abstract] Definition
> Class 2 [[MLCC|MLCCs]] ([[X7R and X5R dielectrics|X5R]]/X7R) lose capacitance as DC voltage is applied, often 50-80 % at rated voltage in small packages, because the ferroelectric dielectric's [[Dielectric constant|permittivity]] falls with field strength.

## On our boards

![[mlcc_bias_board1_pcb.png]]
**Board 1 PCB.** Three 22 µF caps C17/C18/C19 on 5V_SYS (highlighted): nominal 66 µF, but less once 5 V is applied.

![[mlcc_bias_board1_sch.png]]
**Board 1 schematic.** C17-C19 (22 µF 16 V X5R) at the boost output.

![[mlcc_bias_board1_3d.png]]
**Board 1 3D.** The three 1206 output caps.

![[mlcc_bias_lc1_pcb.png]]
**LC1 PCB.** C8/C9 (22 µF 1206) on CHG_SYS.

![[mlcc_dc_bias_22u.gif]]
**GIF.** Effective capacitance of a Class 2 MLCC falls as DC bias rises: $C_{eff} = C_0 \cdot f(V)$ (curve illustrative; read the maker curve for exact values).

## How it works (3 layers of "how?")

- **How?** BaTiO₃-based dielectrics have domains that align with the applied field.

  - **And how does that work?** Aligned domains no longer contribute to polarisation, so $\varepsilon_r$ drops.

    - **And how does that work?** Smaller packages with thinner layers see higher field at the same voltage and lose more.

## Why it matters (3 layers of "why?")

- **Why?** A "22 µF" on a 5 V boost output can be 5-8 µF in reality, so the loop sees less capacitance than designed.

  - **But why?** [[Board 1]] FND-013: a 6.3 V part on 5 V is at 79 % of its rating and loses much of its capacitance.

    - **But why?** The fix is a higher voltage rating and/or bigger package, checked against the maker's DC-bias curve.

## The math
Effective capacitance: $C_{eff} = C_{nom}\,(1 - k(V))$. Ripple scales as $\Delta V = \frac{I\,D}{f\,C_{eff}}$: if $C_{eff}$ halves, ripple doubles. Board 1 boost: $3 \times 22\,\mu\text{F}$ nominal 16 V parts.

## How we used it
Board 1 rule: ≥ 16 V on 5 V rails, ≥ 10 V on VSYS/BAT and 3.3 V, all X5R/X7R. [[LC1]] rule: ≤ 50 % of rating (25 V on pack nets, 16 V on REGN, 10 V on 3.3 V).

## Sources
- [[NASA-STD-8739.10 EEE parts assurance]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-STD-8739.10 EEE parts assurance#Derating must be specified and analysed (5.3.1)]]

## Related
- [[MLCC]]
- [[Derating]]
- [[X7R and X5R dielectrics]]
- [[Boost converter]]
- [[NASA-STD-8739.10 EEE parts assurance]]
