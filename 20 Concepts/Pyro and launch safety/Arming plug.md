---
aliases:
  - "arm plug"
  - "XT30 arm plug"
  - "XT30"
tags:
  - safety
  - pyro
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Arming plug

> [!abstract] Definition
> A removable connector that physically completes the pyro energy path. Unplugged, the fire circuit has no energy no matter what the electronics do.

## How it works (3 layers of "how?")

- **How?** The pyro pack connects to the board through an XT30.

  - **And how does that work?** A second XT30 "arm" pigtail plugs in from outside the case on [[Board 1]].

    - **And how does that work?** Until it is inserted, the pyro rail is dead ([[Dead bus fire path]]).

## Why it matters (3 layers of "why?")

- **Why?** Mechanical interlocks do not depend on firmware or on a transistor staying off.

  - **But why?** Range codes ([[Range safety codes|NAR]], NFPA 1127) expect the [[igniter]] to be safe until the operator arms at the pad.

    - **But why?** Making it reachable from outside the case means arming happens last, with the lid shut.

## How we used it
Board 1 XT30 arm pigtail; [[LC1]] uses a key switch and ABORT in series instead ([[Key switch and ABORT]]).

## Sources
- [[NFPA 1127 Code for High Power Rocketry]]
- [[NAR safety codes]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pyrotechnic subsystem interfaces (5.2.6)]]

## Related
- [[Pyro channel]]
- [[Dead bus fire path]]
- [[Key switch and ABORT]]
- [[Shorting plug]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
