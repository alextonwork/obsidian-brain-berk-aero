---
aliases:
  - "heat-set insert"
  - "heat set insert"
  - "threaded insert"
  - "brass insert"
tags:
  - concept
  - qa
  - mechanical
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Heat-set brass insert

> [!abstract] Definition
> A knurled brass sleeve with internal threads, pressed into a 3D-printed part with a hot soldering-iron tip so the plastic melts around it and locks it in.

## On our boards

![[mount_lc1.png]]
**LC1 render (run 26).** H1-H4 (M3 mounting holes). In a printed case, the matching bosses are where heat-set inserts go.

![[heat_set_insert.gif]]
**GIF.** The hot iron pushes the brass insert into an undersized hole; melted plastic flows into the knurls and locks it in.

## How it works (3 layers of "how?")

- **How?** The hole is printed slightly smaller than the insert.

  - **And how does that work?** The hot iron heats the brass; the [[Thermoplastics|thermoplastic]] around it melts and flows into the knurls.

    - **And how does that work?** When it cools, the plastic grips the knurls, giving real machine threads in plastic.

## Why it matters (3 layers of "why?")

- **Why?** Screws driven straight into printed plastic strip after a few assemblies; inserts survive many.

  - **But why?** They spread the screw load over more plastic and resist pull-out and twisting.

    - **But why?** But the plastic around them still creeps under steady load, so screw tightness slowly drops ([[Flexible 3D-printed chassis]]).

## How it fails if done wrong
Too hot or pushed too far: the insert sinks crooked or plastic plugs the threads. Too cold: weak bond that spins out.

## Related
- [[Thermoplastics]]
- [[Flexible 3D-printed chassis]]
- [[Standoff screws]]
- [[Mounting a board in a rigid chassis]]
