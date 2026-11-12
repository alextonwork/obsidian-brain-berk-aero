---
aliases:
  - "P1"
  - "P2"
  - "P3"
  - "P4"
  - "P5"
  - "P6"
  - "P7"
  - "prototype stages"
tags:
  - process
  - history
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Static test box prototype stages

> [!abstract] Definition
> The breadboard prototype plan for the [[Static test measurement box|static test box]], P1-P7, that came before [[Carrier v3|the carrier]] boards.

## How it works (3 layers of "how?")

- **How?** **P1** SD logging: done. **P2** thrust/load cell: working, ≈ 20,800 counts/kg, ~1 % linear 100 g-2 kg; kettlebell 5/10/20 kg sign-off pending. **P3** temperatures (4× [[MAX31856]], CS 2/3/4/5, bus 13/12/11): done.

  - **And how does that work?** **P4** pressure (A0/A1, [[Tare and calibration|software zero]]): working; check vs a reference gauge pending. **P5** [[Ethernet]]: blocked on the kit order. **P6/P7**: not started (P7 = full outdoor dry run in the closed case).

    - **And how does that work?** Lessons became board rules: solder headers, 5th [[Load cell|load-cell]] wire is shield, warm up 10-15 min before tare, unplug USB before breadboard work, MAX31856 fault codes.

## Why it matters (3 layers of "why?")

- **Why?** Each sensor was proven on its own before committing to a PCB.

  - **But why?** Pin maps and values on the carrier come from what worked on the breadboard.

    - **But why?** Open items here are open items on the carrier (pressure range, TC type, Ethernet).

## Sources
- [[Static Test Box Prototype Build]]
- [[Static Test Box Main Design]]
- [[Carrier KiCad handoff (kicad-carrier-handoff.md)]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[GSFC-STD-7000B GEVS#Comprehensive performance test after each stage (2.3.2)]]

## Related
- [[Static test measurement box]]
- [[Load cell]]
- [[Thermocouple]]
- [[Pressure transducer]]
- [[Ethernet]]
- [[Carrier v1]]
- [[Floating input]]
- [[GSFC-STD-7000B GEVS]]
