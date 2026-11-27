---
aliases:
  - "load switches"
  - "port switch"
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

# Load switch

> [!abstract] Definition
> A small IC that switches a power rail on and off under logic control and limits the current through it, so a downstream short does not drag the source down.

## On our boards

![[lsw_board1_pcb.png]]
**Board 1 PCB.** 5V_SYS (magenta) in, 5V_B2 (green) out to J_PWR1 (Board 2).

![[lsw_board1_sch.png]]
**Board 1 schematic.** U12 (TPS2557) with ILIM, EN and FLT.

![[lsw_board1_3d.png]]
**Board 1 3D.**

![[load_switch_limit_u12.gif]]
**GIF.** A load switch adds on/off control and a current limit to a rail (limit knee simplified).

## How it works (3 layers of "how?")

- **How?** An internal [[MOSFET]] passes the rail when EN is high.

  - **And how does that work?** It senses current and, above the limit set by an external R_ILIM, regulates the current (constant-current limit) and flags FAULT.

    - **And how does that work?** If the fault lasts, [[Thermal shutdown|thermal shutdown]] cycles it; TPS2557 also has [[Soft start|soft start]] to limit inrush.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] feeds [[Board 2 perception board|Boards 2 and 3]] from its own 5 V rail; a short on a harness must not brown out the flight computer ([[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch|B1 PWR-004]]).

  - **But why?** Putting the switch at the connector means a shorted cable is [[Current limiting|current-limited]] before its current flows through the board.

    - **But why?** The limit must sit just above each board\'s peak, or the sum can exceed the BATFET trip ([[BATFET]]).

## The math
TPS2557 datasheet eq. 1 (min/max bands): with $R_{ILIM}=53.6$ kΩ → 1.80-2.28 A; 68.1 kΩ → 1.39-1.82 A; the original 45.3 kΩ gave 2.16-2.68 A. The relationship is roughly $I_{LIM} \propto 1/R_{ILIM}$. See [[TPS2557 current limit calculation]].

## How we used it
Board 1 U12/U13 [[TPS2557]]: EN active high with 100k [[Pull-up resistor|pull-down]] (ports default off), 100 nF at IN added in REV-B ([[B1 FND-008 Load switch IN had no 100 nF|B1 FND-008]]), placed 8.6 mm from their ports.

## Alternatives we did not choose
- [[Move load switches to the bottom edge]]

## Sources
- [[TI BQ25622 datasheet]]

## Related
- [[eFuse]]
- [[Current limiting]]
- [[Inrush current]]
