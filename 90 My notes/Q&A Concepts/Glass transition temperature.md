---
aliases:
  - "Tg"
  - "High-Tg FR-4"
  - "high Tg"
  - "glass transition"
tags:
  - concept
  - qa
  - fab
  - material
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Glass transition temperature

> [!abstract] Definition
> The temperature $T_g$ where a resin changes from rigid and glassy to soft and rubbery. Standard [[FR-4]] is about 130-140 °C; High-Tg FR-4 is about 170-180 °C.

## On our boards

![[fr4_modulus_vs_temperature.gif]]
**Existing vault GIF.** FR-4 stiffness falls quickly above $T_g$.

![[tg_z_expansion.gif]]
**GIF.** Board thickness growth vs temperature: the slope jumps at $T_g$. High-Tg FR-4 (175 °C) grows less by 260 °C than standard (135 °C).

## How it works (3 layers of "how?")

- **How?** Below $T_g$ the resin's polymer chains are locked in place; above it they can move.

  - **And how does that work?** Above $T_g$ stiffness drops and thickness-direction expansion jumps several times ([[Z-axis expansion]]).

    - **And how does that work?** Lead-free reflow peaks around 240-260 °C, well above any FR-4 $T_g$, so how long the board spends above $T_g$ is what matters.

## Why it matters (3 layers of "why?")

- **Why?** More expansion above $T_g$ stretches via barrels and the resin between holes ([[FR-4 web fracture]]).

  - **But why?** High-Tg FR-4 spends less of each reflow above $T_g$ and expands less overall.

    - **But why?** So boards that see several lead-free reflows or a lot of rework are often specified High-Tg.

## The math
Expansion below and above $T_g$: $$\Delta z = h\,[\alpha_1 (T_g - T_0) + \alpha_2 (T - T_g)]$$ with $\alpha_1 \approx 50$-70 ppm/°C and $\alpha_2 \approx 250$ ppm/°C or more. Raising $T_g$ from 135 to 175 °C moves 40 °C of the reflow from the $\alpha_2$ term into the $\alpha_1$ term.

## How we used it
The [[FR-4]] note gives 130-180 °C for the laminates in use. For a respin that will see several reflows or rework, check which $T_g$ the fab ships by default and whether High-Tg is offered.

## Sources
- https://jlcpcb.com/blog/fr4-pcb-guide-material-specs-usage-tips
- https://www.protoexpress.com/blog/why-fr4-material-in-pcb-fabrication/

## Related
- [[FR-4]]
- [[Z-axis expansion]]
- [[Thermal profile]]
- [[FR-4 web fracture]]
- [[Thermoplastics]]
