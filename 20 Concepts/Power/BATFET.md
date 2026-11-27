---
aliases:
  - "BATFET OCP"
  - "BATFET over-current"
tags:
  - power
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# BATFET

> [!abstract] Definition
> The internal [[MOSFET]] in a power-path charger that connects the battery to the system rail. Its over-current protection (OCP) shuts it off if battery discharge current is too high.

## On our boards

![[batfet_board1_pcb.png]]
**Board 1 PCB.** U8 (BQ25622) internal BATFET connects LIHV_BAT_POS (green) to VSYS (magenta).

![[batfet_board1_sch.png]]
**Board 1 schematic.** U8 (BQ25622) BAT and SYS pins.

![[batfet_board1_3d.png]]
**Board 1 3D.**

![[batfet_ocp_fnd004.gif]]
**GIF.** Two port limits of 2.16-2.68 A plus the system could pull ~9 A, above the 6 A BATFET OCP (FND-004).

## How it works (3 layers of "how?")

- **How?** The charger measures current through the BATFET.

  - **And how does that work?** [[BQ25622]]: above 6 A for about 50 ms the BATFET turns off (OCP) and retries in hiccup mode.

    - **And how does that work?** The system rail then loses the battery and the [[Boost converter|boost converter]] browns out.

## Why it matters (3 layers of "why?")

- **Why?** It is the hidden current ceiling of the whole [[Board 1]] power tree: every amp at 5 V costs about $5/(\eta V_{bat})$ amps at the cell.

  - **But why?** At 3.1 A out and a 3.3 V cell that is 5.2 A, only 13 % below the 6 A trip.

    - **But why?** So the port current limits were cut (R21 53.6k, R23 68.1k) and firmware must shed [[Board 2 perception board|Board 2]]/3 loads below 3.5 V ([[Load shedding]]).

## The math
$$I_{bat} = \frac{V_{out}\,I_{out}}{\eta\,V_{bat}}$$ Both ports at the old 2.68 A limit: $I_{out}\approx 5.4$ A → $I_{bat}\approx \frac{5\times5.4}{0.9\times3.3} \approx 9$ A, far above 6 A. See [[Battery current vs BATFET limit]].

## Sources
- [[TI BQ25622 datasheet]]

## Figures
![[plot_battery_current_batfet.png]]

## Related
- [[Load switch]]
- [[Power budget]]
- [[B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =]]
