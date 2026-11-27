---
aliases:
  - "fuses"
  - "F1"
  - "NANO2"
tags:
  - component
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Fuse

> [!abstract] Definition
> A deliberately weak conductor that melts open above its rated current for long enough. [[LC1]] F1 is an 8 A Littelfuse NANO2 451/453 in the fire supply.

## On our boards

![[fuse_f1_lc1_pcb.png]]
**LC1 PCB.** F1 (8 A fuse) on the pack feed; BAT_P and FUSED highlighted.

![[fuse_f1_lc1_sch.png]]
**LC1 schematic.** F1 (8 A) protects the pack feed.

![[fuse_f2_lc1_pcb.png]]
**LC1 PCB.** F2 (1 A fuse) on the small switch branch (BAT_SWF).

![[fuse_time_current.gif]]
**GIF.** A fuse opens only above its rating *for long enough*: higher overload opens in less time (shape illustrative).

## How it works (3 layers of "how?")

- **How?** $I^2t$ heats the element; it opens when its melting $I^2t$ is exceeded.

  - **And how does that work?** Fast for big overloads, slow for small ones (time-current curve).

    - **And how does that work?** It is the last line behind the [[eFuse]] [[Current limiting|current limit]].

## Why it matters (3 layers of "why?")

- **Why?** The eFuse limits at 4.3-5.3 A; the fuse catches a shorted eFuse (unlimited short ≈ 37 A).

  - **But why?** Running it at 66 % of rating during the 1 s pulse keeps it from nuisance-opening.

    - **But why?** [[Board 1]] instead relies on the [[BATFET]] and [[Battery protection IC|pack protection]].

## The math
Fuse load: $5.3/8 = 66\%$. Melting criterion $\int i^2\,dt > (I^2t)_{melt}$.

## Sources
- [[Littelfuse NANO2 451 453 fuse]]

## Related
- [[eFuse]]
- [[Current limiting]]
- [[Battery protection IC]]
