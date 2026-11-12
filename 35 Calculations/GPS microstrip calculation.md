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

# GPS microstrip calculation

> [!question] What this calculates
> What [[Track width|trace width]] gives [[Microstrip impedance|50 Ω]] for [[Board 1]]'s [[GPS antenna feed|GPS feed]] on the [[JLC04161H-7628 stackup]].

## Formula
Hammerstad-Jensen microstrip (with $u = w_{eff}/h$):
$$Z_0 = \frac{60}{\sqrt{\varepsilon_{eff}}}\ln\!\left(\frac{f(u)}{u} + \sqrt{1+\frac{4}{u^2}}\right),\quad f(u) = 6 + (2\pi-6)e^{-(30.666/u)^{0.7528}}$$
$$\varepsilon_{eff} = \frac{\varepsilon_r+1}{2} + \frac{\varepsilon_r-1}{2}\left(1+\frac{10}{u}\right)^{-ab}$$
plus a thickness correction that widens $w$ slightly for copper thickness $t$.

## Where it comes from
A microstrip is a conductor above a [[Solid ground plane|ground plane]] with dielectric below and air above. Its impedance $Z_0 = \sqrt{L'/C'}$ depends on the ratio of width to height (more width = more capacitance = lower $Z_0$) and on the effective [[Dielectric constant|permittivity]], which lies between air and [[FR-4]] because some field is in air. Hammerstad and Jensen fitted closed-form expressions to field solutions, accurate to about 1 %.

## Worked example with our numbers
$h = 0.2104$ mm (7628 [[Prepreg and core|prepreg]] to In1), $\varepsilon_r = 4.4$, $t = 35\,\mu$m (1 oz):
| Width | $\varepsilon_{eff}$ | $Z_0$ (thin) | $Z_0$ (with $t$) |
|---|---|---|---|
| 0.20 mm (original) | 3.16 | 72.8 Ω | **68.0 Ω** |
| 0.36 mm (r36) | 3.32 | 53.5 Ω | **51.0 Ω** |
[[Solder mask]] lowers it another 1-2 Ω. [[Electrical length|Wavelength]] on the board at 1.575 GHz: $\lambda = c/(f\sqrt{\varepsilon_{eff}}) = 3\times10^8/(1.575\times10^9\times1.82) \approx 105$ mm; the 6.1 mm feed is $\lambda/17$.
Mismatch of the old trace: $\Gamma = (68-50)/(68+50) = 0.15$, return loss $-20\log 0.15 = 16$ dB.

![[plot_microstrip_z0.png]]

## What it means
- 0.36 mm is right **only** for JLC04161H-7628: pick that stackup at order (UNK-003).
- At $\lambda/17$ even the old 68 Ω would have been a small loss; the fix is cheap insurance.

## Sources
- [[JLCPCB JLC04161H-7628 stackup data]]

## Related
- [[Microstrip impedance]]
- [[GPS antenna feed]]
- [[JLC04161H-7628 stackup]]
- [[Reflection]]
- [[Dielectric constant]]
