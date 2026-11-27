---
aliases:
  - "TS pin"
  - "NTC"
  - "thermistor"
  - "TS network"
tags:
  - power
  - battery
  - thermal
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# NTC temperature window

> [!abstract] Definition
> A thermistor (negative temperature coefficient) on the battery, read by the charger's TS pin through a [[Voltage divider|resistor divider]], so charging only happens between a cold and a hot threshold.

## On our boards

![[ntc_board1_pcb.png]]
**Board 1 PCB.** CHG_TS (green): R4/R5 plus the pack NTC on J_BATT_NTC1.

![[ntc_board1_sch.png]]
**Board 1 schematic.** TS divider into U8 (BQ25622).

![[ntc_board1_3d.png]]
**Board 1 3D.**

![[ntc_ts_divider_u8.gif]]
**GIF.** The charger compares this ratio with fixed thresholds to stop charging when the cell is too cold or hot (thresholds: BQ25622 datasheet).

## How it works (3 layers of "how?")

- **How?** The NTC resistance falls with temperature: $R(T)=R_{25}\,e^{\beta(1/T-1/T_{25})}$.

  - **And how does that work?** A divider from REGN (or a reference) to ground with the NTC makes a TS voltage that falls as temperature rises.

    - **And how does that work?** The charger compares TS to fixed fractions of the reference; the two divider resistors move those crossings to the wanted temperatures.

## Why it matters (3 layers of "why?")

- **Why?** Lithium cells plate lithium if charged below 0 °C and degrade above 45-60 °C.

  - **But why?** The charger thresholds are fixed, so the divider is what maps them to a cell\'s rating.

    - **But why?** On [[LC1]] the first suggestion gave 0-57 °C; it was re-solved to 9.09k/174k for 0-45 °C ([[LC1 DEC-011 Charger TS network 9.09 kohm from REGN and 174 kohm to GND|LC1 DEC-011]]).

## The math
$$R_{NTC}(T) = R_{25}\exp\!\left[\beta\left(\frac1T-\frac1{298.15}\right)\right]$$
[[Board 1]]: TS 4.12k/17.4k with a β3950 10k NTC → 0-60 °C. LC1/paper: 9.09k from REGN, 174k to GND with a 10k β3435 NTC → about 0-45 °C. See [[NTC divider calculation]].

## Sources
- [[TI BQ25622 datasheet]]
- [[TI BQ25886 datasheet]]

## Figures
![[plot_ntc_divider.png]]

## Related
- [[Battery charging CC-CV]]
- [[Voltage divider]]
