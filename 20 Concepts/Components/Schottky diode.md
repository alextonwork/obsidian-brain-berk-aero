---
aliases:
  - "Schottky"
  - "Schottkys"
  - "SS14"
  - "BAT54W"
  - "BAT54S"
tags:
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
 
# Schottky diode

> [!abstract] Definition
> A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode.

## On our boards

![[schottky_board1_pcb.png]]
**Board 1 PCB.** D3/D4 (SS14 Schottky) clamp the pyro line to PYRO_ARMED_12V; PYRO1_LO and PYRO_ARMED_12V highlighted.

![[schottky_board1_sch.png]]
**Board 1 schematic.** D3/D4 as flyback clamps.

![[schottky_board1_3d.png]]
**Board 1 3D.** D3 and D4 (SMA).

![[schottky_lc1_pcb.png]]
**LC1 PCB.** D22 (PMEG4030ER) across the fire path (FIRE_P to GND) and D8 (1N5819HW) in the counter reset.

![[schottky_lc1_sch.png]]
**LC1 schematic.** D22 and D8.

![[schottky_carrier_pcb.png]]
**Carrier v3 PCB.** D1 (Schottky OR diode) on the +5V net; D2 (BAT54S) clamps PRESS_ADC elsewhere on the board.

![[schottky_carrier_3d.png]]
**Carrier v3 3D.** D1 (DO-41 Schottky).

![[schottky_vs_silicon_iv.gif]]
**GIF.** At the same current a Schottky drops about half the voltage of a silicon diode, so it wastes less power (curves illustrative).

## How it works (3 layers of "how?")

- **How?** A metal-semiconductor junction conducts by majority carriers only.

  - **And how does that work?** No minority-carrier storage, so no reverse-recovery delay.

    - **And how does that work?** Leakage rises steeply with temperature.

## Why it matters (3 layers of "why?")

- **Why?** Flyback clamps need fast turn-on ([[Board 1]] D3/D4).

  - **But why?** Low drop matters in the continuity source (BAT54W on [[LC1]]) and OR-ing.

    - **But why?** Leakage is why the fire-window discharge diode is a BAS116 (PN, 5 nA) instead.

## Related
- [[Flyback diode]]
- [[Schottky OR diode]]
- [[TVS diode]]
