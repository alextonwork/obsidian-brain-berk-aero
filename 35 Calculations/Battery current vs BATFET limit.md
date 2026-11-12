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

# Battery current vs BATFET limit

> [!question] What this calculates
> Whether the 5 V loads on [[Board 1]] can pull more current from the cell than the [[BQ25622]] [[BATFET]] allows (6 A over-current trip).

## Formula
$$I_{bat} = \frac{V_{out}\,I_{5V}}{\eta\,V_{bat}}\quad\text{must stay}\ < 6\ \text{A}$$ Solving for the lowest safe cell voltage: $V_{bat,min} = \dfrac{V_{out} I_{5V}}{\eta \times 6\ \text{A}}$

## Where it comes from
Same power balance as the boost: everything on 5V_SYS comes through the boost, and the boost's input is the battery current through the BATFET. Lower cell voltage → more current for the same power.

## Worked example with our numbers
**Original design ([[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A|FND-004]]):** each port limit 2.16-2.68 A; both ports at limit ≈ 5.4 A on 5 V:
$$I_{bat} = \frac{5\times5.4}{0.9\times3.3} \approx 9.1\ \text{A} \gg 6\ \text{A}$$
**Budgeted peak** (PWR-003: 3.13 A on 5V_SYS, estimate): $I_{bat} = \frac{5\times3.13}{0.9\times3.3} = 5.27$ A, under 6 A.
**After the fix** (R21 53.6k → max 2.28 A, R23 68.1k → max 1.82 A): both ports in limit at once is 4.1 A, giving $V_{bat,min} = \frac{5\times4.1}{0.9\times6} = 3.8$ V (Claude's check). So a double port fault below 3.8 V could still trip the BATFET; this is why [[B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =|DEC-003]] also needs the firmware load shed below 3.5 V, and why it rests on UNK-002 (real [[Board 2 perception board|Board 2]]/3 currents).

## What it means
- The port limits bound a *fault*; the budget bounds *normal* use.
- Tripping the BATFET mid-flight browns out the flight computer: the reason for [[Load shedding]].
- Measure Boards 2/3 currents (UNK-002) before trusting the margin.

## Sources
- [[TI BQ25622 datasheet]]

## Figures
![[plot_battery_current_batfet.png]]

## Related
- [[BATFET]]
- [[Load switch]]
- [[Load shedding]]
- [[TPS2557 current limit calculation]]
- [[BQ25622]]
