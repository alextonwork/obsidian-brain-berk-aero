---
aliases:
  - "box never fires"
  - "measurement and firing separation"
tags:
  - safety
  - architecture
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Separation of measurement and firing

> [!abstract] Definition
> The project-wide rule that the system that **measures** ([[Static test measurement box|static test box]]) never fires anything, and the system that **fires** ([[Board 1]], [[LC1]]) shares no conductor with it.

## How it works (3 layers of "how?")

- **How?** The box is passive: it has no output that any fire logic acts on.

  - **And how does that work?** LC1 sends the box log-only events; the box sends LC1 data it only displays.

    - **And how does that work?** All links are isolated ([[Optocoupler|opto]], [[Ethernet|Ethernet magnetics]]).

## Why it matters (3 layers of "why?")

- **Why?** A measurement fault (bad packet, crashed logger) can never become a fire.

  - **But why?** Fire currents can never corrupt measurements through a shared ground.

    - **But why?** LOGGER_RDY was considered only as a "don't waste a motor" permissive, never a safety interlock, and later dropped.

## How we used it
Box ↔ Board 1 integration review; LC1 [[LC1 UDP link|UDP spec]]; [[LC1 DEC-007 Ethernet link to the static test box LC1 is 192.168.50.30|LC1 DEC-007]]/DEC-014.

## Sources
- [[Box and Board 1 integration review]]
- [[LC1 UDP packet spec]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pyrotechnic subsystem interfaces (5.2.6)]]

## Related
- [[Galvanic isolation]]
- [[LC1 UDP link]]
- [[SYNC link Board 1 to box]]
- [[Dead bus fire path]]
- [[Ground loop]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
