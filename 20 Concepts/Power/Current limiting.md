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
