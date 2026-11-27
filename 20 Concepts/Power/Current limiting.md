---
aliases:
  - "current limit"
  - "current-limited"
tags:
  - power
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Current limiting

> [!abstract] Definition
> Deliberately capping the current a source can deliver, so a fault (short, stall, low-resistance load) cannot draw destructive current.

## On our boards

![[ilim_lc1_pcb.png]]
**LC1 PCB.** R27 (3.74 kΩ) on EF_ILIM sets the U5 (TPS26636) fire-path limit (DEC-002).

![[ilim_lc1_sch.png]]
**LC1 schematic.** U5 (TPS26636) with ILIM, UVLO (360k/100k ≈ 5.5 V) and IMON.

![[ilim_board1_pcb.png]]
**Board 1 PCB.** U12 (TPS2557) limits the Board 2 port 5V_B2 (green) to 1.80-2.28 A via R21 (53.6 kΩ).

![[ilim_board1_3d.png]]
**Board 1 3D.**

![[efuse_ilim_tps26636.gif]]
**GIF.** Limit current scales as $1/R_{ILIM}$ (inverse-law fit through the LC1 design point; see the datasheet table for the exact constant).

## How it works (3 layers of "how?")

- **How?** Passive: a series resistor ($I = V/R$) — [[Board 1]] [[Pyro current limiting resistor|pyro limiter]].

  - **And how does that work?** Active: a sensed transistor regulates to a set current — [[eFuse]], [[Load switch|load switch]], [[TPS61088|boost IC]] current limit.

    - **And how does that work?** Protective: a device that opens on over-current — fuse, [[BATFET|BATFET OCP]], battery-protection IC.

## Why it matters (3 layers of "why?")

- **Why?** Every energy source here ([[LiHV cell]], 3S pyro pack, [[Li-ion 2S pack|2S pack]]) can deliver tens of amps into a short.

  - **But why?** Wires, FETs, contacts and PCB traces are each rated for a fraction of that.

    - **But why?** So each board puts a limit between the source and the load, sized just above the real need.

## How we used it
Board 1 pyro: 2.35 Ω series limiter (3.78 A); Board 1 ports: [[TPS2557]] 1.4-2.3 A; Board 1 boost: R_ILIM 56.2k (6.7 A min); [[LC1]]: eFuse 4.8 A, 8 A fuse, [[S-8252]] pack trip about 15.6 A.

## Related
- [[eFuse]]
- [[Load switch]]
- [[Pyro current limiting resistor]]
- [[Fuse]]
- [[Battery protection IC]]
