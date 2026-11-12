---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# NTC divider calculation

> [!question] What this calculates
> What voltage the charger's [[NTC temperature window|TS pin]] sees across temperature, so the charge window lands where intended.

## Formula
$$R_{NTC}(T) = R_{25}\,e^{B\left(\frac1T - \frac1{298.15}\right)},\qquad \frac{V_{TS}}{V_{REGN}} = \frac{R_{bot}\parallel R_{NTC}}{R_{top} + R_{bot}\parallel R_{NTC}}$$

## Where it comes from
The NTC's resistance falls exponentially with temperature (B-parameter model). A top resistor from REGN and a bottom resistor in parallel with the NTC form a divider whose ratio falls as temperature rises. The charger compares the ratio with fixed percentage thresholds (cold, cool, warm, hot) given in its datasheet TS section.

## Worked example with our numbers
| T | [[Board 1]] [[BQ25622]] (4.12k / 17.4k, 10k β3950) | [[LC1]] [[BQ25886]] (9.09k / 174k, 10k B3435) |
|---|---|---|
| 0 °C | $R_{NTC}$ 33.6k → 73.6 % | 28.7k → 73.1 % |
| 25 °C | 10k → 60.7 % | 10k → 51.0 % |
| 45 °C | 4.35k → 45.8 % | 4.85k → 34.2 % |
| 60 °C | 2.49k → 34.6 % | 2.98k → 24.4 % |
Board 1's divider puts its window at about 0-60 °C; LC1's at about 0-45 °C ([[LC1 DEC-011 Charger TS network 9.09 kohm from REGN and 174 kohm to GND|DEC-011]], re-solved: an earlier 5.36k/30.9k gave 0-57 °C).

## What it means
- The same chip thresholds give different windows depending on two resistors, so the divider *is* the temperature spec.
- Li-ion must not be charged below 0 °C (lithium plating).

## Sources
- [[TI BQ25622 datasheet]]
- [[TI BQ25886 datasheet]]

## Figures
![[plot_ntc_divider.png]]

## Related
- [[NTC temperature window]]
- [[Voltage divider]]
- [[BQ25622]]
- [[BQ25886]]
- [[Battery charging CC-CV]]
