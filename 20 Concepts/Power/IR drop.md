---
aliases:
  - "voltage drop"
  - "I2R loss"
tags:
  - power
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# IR drop

> [!abstract] Definition
> Voltage lost along a conductor because of its resistance: $V = IR$, with $P = I^2R$ turned into heat.

## On our boards

![[irdrop2_board1_pcb.png]]
**Board 1 PCB.** 5V_SYS (green) arriving at the port switches U12/U13 (TPS2557), far from the boost at the bottom edge; REV-B widened this path (FND-002).

![[irdrop2_board1_3d.png]]
**Board 1 3D.**

![[ir_drop_5v_sys_fnd002.gif]]
**GIF.** $V_{drop}=I\,\rho L/(wt)$; 0.5 mΩ/sq for 1 oz copper.

## How it works (3 layers of "how?")

- **How?** Copper trace resistance $R = \rho L/(w t)$, $\rho_{Cu} \approx 1.7\times10^{-8}\,\Omega\,m$.

  - **And how does that work?** [[Copper weight|1 oz copper]] is 35 µm thick.

    - **And how does that work?** Long thin traces at amps lose volts and watts.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] rev A ran 5V_SYS 107 mm at 0.25-0.5 mm: about 0.1 Ω per 100 mm → 0.5 V and 2.5 W at 5 A ([[B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports|B1 FND-002]]).

  - **But why?** That drop would push [[Board 2 perception board|Boards 2/3]] below 4.5 V at peak.

    - **But why?** Fix: pours and a 6 mm B.Cu band from the boost to the ports.

## The math
$$R = \frac{\rho L}{w t} = \frac{1.7\times10^{-8}\times0.107}{0.5\times10^{-3}\times35\times10^{-6}} \approx 0.10\ \Omega$$ $$V = IR = 5\times0.1 = 0.5\ \text{V},\quad P = I^2R = 2.5\ \text{W}$$ See [[Trace resistance calculation]].

## Related
- [[Trace current capacity]]
- [[Copper weight]]
- [[Power pours]]
