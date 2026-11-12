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

# Continuity fault current calculation

> [!question] What this calculates
> The current that flows through the [[igniter]] during a [[Continuity sense|continuity test]], and in the worst single fault, compared with [[All-fire and no-fire current|no-fire]] and the strictest maker's test limit.

## Formula
Normal: $I_{test} = \dfrac{V_s - V_f}{R_S + R_R + R_{loop}}$. High-side short ([[eFuse]] shorted): $I = \dfrac{V_{ovd}}{R_R \parallel R_{INA} \parallel R_{div}}$

## Where it comes from
Series circuit: ARM 3.3 V → R_S → [[Schottky diode|Schottky]] → igniter → R_R → GND. In the worst fault the battery reaches FIRE+ directly, and the only things limiting current through the igniter are what FIRE− connects to ground through: R_R, the [[Instrumentation amplifier|INA333]] input resistor and the ADC divider.

## Worked example with our numbers
Normal: $I = (3.3 - 0.2)/(1000 + 1000 + 1.3) = 1.55$ mA; worst-case tolerances 1.60 mA. Igniter dissipation $\approx 2$-5 µW.
High-side short at the 8.55 V over-charge ceiling: $R_R\parallel100\,\text{k}\parallel133\,\text{k} = 983\ \Omega$:
$$I = 8.55/983 = 8.7\ \text{mA}$$
| Case | Current | vs no-fire 100 mA | vs strict test 10 mA |
|---|---|---|---|
| Normal test (max) | 1.60 mA | 1.6 % | 16 % |
| HS short (worst) | 8.7 mA | 9 % | 87 % |
| LS / R_S / R_R short | 3.2 mA | 3 % | 32 % |
With 680 Ω resistors (before D15) the worst fault was about 12 mA, above the 10 mA limit.

## What it means
- No single fault can push the igniter near its no-fire current.
- The 1.0 kΩ choice is the reason; it costs a smaller sense signal (195 mV after gain 100).

## Sources
- [[Berk launch controller paper design]]
- [[TI INA333 datasheet]]

## Related
- [[Continuity sense]]
- [[All-fire and no-fire current]]
- [[Instrumentation amplifier]]
