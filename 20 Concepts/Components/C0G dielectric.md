---
aliases:
  - "C0G"
  - "NP0"
  - "Class 1 dielectric"
tags:
  - component
  - capacitor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# C0G dielectric

> [!abstract] Definition
> Class 1 ceramic (also NP0): capacitance changes less than ±30 ppm/°C, has no DC-bias loss and no ageing. Low [[Dielectric constant|permittivity]], so small values only.

## On our boards

![[c0g_lc1_pcb.png]]
**LC1 PCB.** C28 (220 nF C0G, 1210) and R59 (9.76 MΩ) form the fire-window RC on net CW (highlighted).

![[c0g_lc1_sch.png]]
**LC1 schematic.** C28 (220 nF C0G) charges through R59 (9.76 MΩ): $\tau = R C \approx 2.1\,\text{s}$.

![[c0g_dc_bias_vs_x7r.gif]]
**GIF.** With C0G the window time stays $\tau = RC$ at any voltage; an X7R part would lose capacitance as CW charges (illustrative curve).

## How it works (3 layers of "how?")

- **How?** Paraelectric (not ferroelectric) ceramic, so no domains to align.

  - **And how does that work?** Capacitance is nearly independent of voltage, temperature and time.

    - **And how does that work?** Available up to about 100 nF-1 µF in larger packages.

## Why it matters (3 layers of "why?")

- **Why?** Timing circuits need a capacitor that is the same value at every temperature and voltage.

  - **But why?** [[LC1]] replaced a ±20 % 1 µF film cap with 220 nF C0G 5 % for the [[Fire window one-shot|fire window]] ([[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %|DEC-018]]).

    - **But why?** An [[X7R and X5R dielectrics|X7R]] there would drift with voltage as it charges, making the window time depend on itself.

## Sources
- [[KEMET C0G MLCC catalog]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Teverovsky Cracking problems in low-voltage chip ceramic capacitors#Larger chips crack more (1210 rule of thumb)]]

## Related
- [[MLCC]]
- [[Fire window one-shot]]
- [[X7R and X5R dielectrics]]
- [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors]]
