---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[LC1]]"
  - "[[Board 1]]"
---

# IPC-2221 trace width calculation

> [!question] What this calculates
> How much current a trace can carry for a given temperature rise.

## Formula
$$I = k\,\Delta T^{0.44}\,A^{0.725}$$ with $A$ in mil² (width × thickness), $\Delta T$ in °C, $k = 0.048$ (outer layers) or $0.024$ (inner layers).

## Where it comes from
An empirical fit (IPC-2221, from older IPC charts) to measured temperature rise of traces in still air. Heat generated $I^2R$ grows as current squared; heat lost grows with surface area and temperature rise; the exponents come from fitting that balance.

## Worked example with our numbers
[[LC1]] FIRE netclass: 0.8 mm × 35 µm = 31.5 mil × 1.38 mil = 43.4 mil². At $\Delta T = 10$ °C:
$$I_{outer} = 0.048\times10^{0.44}\times43.4^{0.725} = 2.03\ \text{A},\qquad I_{inner} = 1.02\ \text{A}$$
That is the *continuous* rating. The fire current (≤ 5.3 A) flows for at most 1.8 s, so heating is limited by the copper's heat capacity, not the steady state: $\Delta T \approx \frac{I^2 R\,t}{m c}$ ([[Trace current capacity]]).
[[Board 1]] GPS-width 0.36 mm outer: 1.14 A at 10 °C rise (irrelevant, it carries µA).

## What it means
- IPC-2221 is conservative for short pulses and for traces over planes.
- Continuous power paths (5V_SYS, VSYS) are poured, not traced, because a 3 A trace would need ~1.5 mm at 10 °C.

## Related
- [[Trace current capacity]]
- [[Track width]]
- [[Copper weight]]
- [[Power pours]]
- [[Trace resistance calculation]]
