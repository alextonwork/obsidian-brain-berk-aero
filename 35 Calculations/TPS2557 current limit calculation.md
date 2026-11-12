---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[Board 1]]"
---

# TPS2557 current limit calculation

> [!question] What this calculates
> What R_ILIM sets the [[TPS2557]] port current limits on [[Board 1]], and how wide the min-max band is.

## Formula
Datasheet eq. 1 gives min and max bands versus $R_{ILIM}$. Across the three values used here the band midpoints fit $I_{LIM} \approx \dfrac{109\ \text{k}\Omega\cdot\text{A}}{R_{ILIM}}$ (fit by Claude from the repo's numbers, not the datasheet equation).

## Where it comes from
The device mirrors a fraction of the switch current into the ILIM pin; the [[Current limiting|current limit]] trips when the mirrored current develops a fixed voltage across $R_{ILIM}$. So the limit is inversely proportional to $R_{ILIM}$, with process spread giving a ±10-12 % band.

## Worked example with our numbers
| $R_{ILIM}$ | Band (datasheet eq. 1) | Midpoint | $R\times I_{mid}$ |
|---|---|---|---|
| 45.3 kΩ (original) | 2.16-2.68 A | 2.42 A | 109.6 |
| 53.6 kΩ (R21, port 1) | 1.80-2.28 A | 2.04 A | 109.3 |
| 68.1 kΩ (R23, port 2) | 1.39-1.82 A | 1.61 A | 109.3 |

## What it means
- Each limit sits just above its board's estimated peak (B2 1.58 A, B3 1.19 A), so it acts only as short protection.
- The band, not the nominal, matters when adding up worst cases.

## Related
- [[Load switch]]
- [[TPS2557]]
- [[Battery current vs BATFET limit]]
