---
aliases:
  - "continuity"
  - "continuity test"
  - "continuity check"
  - "loop resistance"
  - "R_S"
  - "R_R"
tags:
  - safety
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Continuity sense

> [!abstract] Definition
> [[LC1]]'s measurement of the [[igniter]] loop resistance before firing, using a tiny current that cannot fire it. Source: ARM 3.3 V → R_S 1.0 kΩ → [[Schottky diode|Schottky]] → FIRE+; return: FIRE− → R_R 1.0 kΩ → GND. [[Instrumentation amplifier|INA333]] (gain 100) reads FIRE+ − FIRE−.

## On our boards

![[cont_lc1_pcb.png]]
**LC1 PCB.** Continuity source through D6 (BAT54W) and the U12 (INA333) differential reading of the loop.

![[cont_lc1_sch.png]]
**LC1 schematic.** Sense source on ARM, measurement on MAIN.

![[continuity_classes_lc1.gif]]
**GIF.** $R=V_{diff}/I$ with I measured; PRESENT needs 0.6-2.6 Ω and 10 agreeing reads.

## How it works (3 layers of "how?")

- **How?** The loop current is **measured**, not assumed: $I = V(FIRE^-)/R_R$. Resistance is $R = V_{diff}/I$, which removes the diode drop and rail tolerance.

  - **And how does that work?** Every 100 ms the reading is classified: ABSENT (open), PRESENT (0.6-2.6 Ω, drift < 10 %/s; needs 10 agreeing readings), INDETERMINATE (short, high resistance or intermittent), or FAULT (FIRE+ > 4 V outside the window: high-side short; FIRE− < 0.2 V with FIRE+ < 0.2 V: low-side short).

    - **And how does that work?** READY needs PRESENT stable for 1 s; continuity lost for 200 ms aborts HOLD/COUNTDOWN. Checks are suspended in FIRE (D56).

## Why it matters (3 layers of "why?")

- **Why?** Firing into an open circuit wastes an attempt; into a short means the leads are damaged or touching.

  - **But why?** The upper band edge was lowered from 3.0 to 2.6 Ω so the cold, low-battery worst case still exceeds [[All-fire and no-fire current|all-fire]].

    - **But why?** The test current (1.60 mA max) is 1.6 % of no-fire and 16 % of the strictest maker's 10 mA test limit; the worst single fault ([[eFuse]] shorted) gives 8.7 mA, still under 10 mA.

## The math
$$I_{test} = \frac{V_s - V_f}{R_S + R_R + R_{loop}} \approx \frac{3.3-0.2}{2000+1.3} \approx 1.5\ \text{mA}$$
Signal: $1.5\,\text{mA}\times1.3\,\Omega = 1.9$ mV → ×100 = 195 mV; ADC LSB 0.81 mV → 5.4 mΩ resolution. Measurement error bound 68 mΩ.

## How we used it
LC paper D15, D26; LC1 same. The loop value is also sent in the FIRE event (loop_mohm).

## Sources
- [[TI INA333 datasheet]]
- [[Berk launch controller paper design]]
- [[MJG Firewire initiator ratings]]

## Related
- [[Instrumentation amplifier]]
- [[igniter]]
- [[All-fire and no-fire current]]
- [[Launch controller state machine]]
- [[Continuity fault current calculation]]
