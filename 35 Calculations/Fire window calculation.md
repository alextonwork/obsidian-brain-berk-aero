---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Fire window calculation

> [!question] What this calculates
> How long the hardware [[Fire window one-shot|fire window]] stays open after USED sets, including tolerances and leakage.

## Formula
$$t_{win} = R_W C_W \ln\frac{V_{ARM}}{V_{ARM} - V_{ref}} = R_W C_W \ln 2\quad (V_{ref} = V_{ARM}/2)$$ With leakage $I_L$ to ground and comparator offset $V_{os}$: $t = R_W C_W \ln\dfrac{V_{ARM} - I_L R_W}{V_{ARM} - I_L R_W - (V_{ARM}/2 + V_{os})}$

## Where it comes from
First-order RC charging: $V_C(t) = V_\infty(1 - e^{-t/\tau})$. Leakage acts like a resistor to ground, lowering the final voltage $V_\infty$ to $V_{ARM} - I_L R_W$ (Thevenin), which delays the crossing. Because the reference is a fraction of the same rail, $V_{ARM}$ cancels when there is no leakage.

## Worked example with our numbers
**Paper:** $R_W = 2.15$ MΩ, $C_W = 1.0\,\mu$F: $t = 2.15\times1.0\times0.693 = 1.49$ s; design allowance 1.2-1.8 s; [[Monte Carlo tolerance analysis|Monte Carlo]] 1.36-1.62 s.
**[[LC1]]** ([[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %|DEC-018]]): $R_W = 9.76$ MΩ, $C_W = 220$ nF [[C0G dielectric|C0G]]: $\tau = 2.147$ s, $t = 1.49$ s. With 15 nA leakage the Thevenin drop is $15\,\text{nA}\times9.76\,\text{M}\Omega = 0.146$ V; with 1 % divider and 5 mV offset the worst case is 1.37-1.73 s.

## What it means
- Always longer than the 1.0 s firmware pulse, always shorter than the 2.0 s POWER_UP re-check (D35).
- Higher resistance makes leakage matter, so the discharge diode and comparator were chosen for nA/pA.

## Sources
- [[TI TLV7031 datasheet]]
- [[Diodes BAS116 datasheet]]
- [[KEMET C0G MLCC catalog]]

## Figures
![[plot_fire_window_rc.png]]

## Related
- [[Fire window one-shot]]
- [[Window comparator]]
- [[C0G dielectric]]
- [[Monte Carlo tolerance analysis]]
- [[1 uF film timing capacitor]]
