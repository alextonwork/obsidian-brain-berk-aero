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

# Boost converter current calculation

> [!question] What this calculates
> How much current the [[TPS61088]] draws from the cell, and how high the inductor current peaks, at the worst-case input voltage.

## Formula
$$D = 1 - \frac{V_{in}}{V_{out}},\qquad I_{in,avg} = \frac{V_{out}\,I_{out}}{\eta\,V_{in}},\qquad \Delta i_L = \frac{V_{in}\,D}{L\,f_{sw}},\qquad I_{pk} = I_{in,avg} + \frac{\Delta i_L}{2}$$

## Where it comes from
**Volt-second balance:** in steady state the inductor's average voltage over a cycle is zero. On-time: $+V_{in}$ for $DT$. Off-time: $V_{in}-V_{out}$ for $(1-D)T$. So $V_{in}D = (V_{out}-V_{in})(1-D)$, giving $V_{out}/V_{in} = 1/(1-D)$.
**Power balance:** $P_{in} = P_{out}/\eta$, so $I_{in} = V_{out}I_{out}/(\eta V_{in})$; in a boost the inductor carries the input current.
**Ripple:** during the on-time $V_L = V_{in} = L\,\Delta i/(DT)$.

## Worked example with our numbers
$V_{in} = 3.3$ V (cell near empty), $V_{out} = 5.0$ V, $I_{out} = 3.1$ A, $\eta = 0.90$, $L = 1\,\mu$H, $f_{sw} = 600$ kHz.
$$D = 1 - 3.3/5.0 = 0.34$$
$$I_{in} = \frac{5.0\times3.1}{0.90\times3.3} = 5.22\ \text{A}$$
$$\Delta i_L = \frac{3.3\times0.34}{10^{-6}\times6\times10^{5}} = 1.87\ \text{A}\quad\Rightarrow\quad I_{pk} = 5.22 + 0.94 = 6.16\ \text{A}$$
The audit used 6.7 A with extra margin (lower efficiency at the extreme).

## What it means
- The inductor must not saturate below the peak: [[XAL4020-102]] [[Inductor saturation|Isat]] 8.7 A > 6.7 A. ✔
- The cell supplies over 5 A, so the [[BQ25622]]'s [[BATFET]] (6 A OCP) is close: see [[Battery current vs BATFET limit]].
- 5 A pulses at 600 kHz are why the [[Hot loop]] layout matters.

## Sources
- [[TI TPS61088 datasheet]]
- [[TI SLVA773 Five steps to a good boost layout]]

## Figures
![[anim_boost_inductor.gif]]
![[plot_boost_current.png]]

## Related
- [[Boost converter]]
- [[TPS61088]]
- [[Inductor saturation]]
- [[Battery current vs BATFET limit]]
