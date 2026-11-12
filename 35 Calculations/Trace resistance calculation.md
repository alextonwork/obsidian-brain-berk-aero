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

# Trace resistance calculation

> [!question] What this calculates
> The resistance and voltage drop of a copper trace or neck.

## Formula
$$R = \frac{\rho\,L}{w\,t}\,[1 + \alpha(T-20)],\quad \rho_{Cu} = 1.72\times10^{-8}\ \Omega\,\text{m},\ \alpha = 0.00393/^\circ\text{C}$$ Sheet resistance of [[Copper weight|1 oz copper]]: $R_\square = \rho/t \approx 0.49$ mΩ per square.

## Where it comes from
Ohm's law for a uniform bar: resistance grows with length and shrinks with cross-section. Counting "squares" ($L/w$) times $R_\square$ is the quick way.

## Worked example with our numbers
[[Board 1]] BAT neck ([[B1 FND-028 BQ25622 BAT pin leaves through a 0.2 mm x 1.3 mm neck that|FND-028]]): $w = 0.2$ mm, $L = 1.3$ mm, $t = 35\,\mu$m → 6.5 squares:
$$R = 6.5\times0.49\ \text{m}\Omega \approx 3.2\ \text{m}\Omega,\quad P = I^2R = 5^2\times0.0032 = 80\ \text{mW}$$
A 107 mm, 0.5 mm wide trace (like the original 5V_SYS run, [[B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports|FND-002]]): 214 squares → 105 mΩ; at 3 A that drops 0.31 V and wastes 0.95 W.

## What it means
- Short necks are harmless; long thin runs on power nets are not ([[IR drop]]).
- Copper is 39 % more resistive at 120 °C than at 20 °C.

## Related
- [[IR drop]]
- [[Neck-down]]
- [[Track width]]
- [[Power pours]]
