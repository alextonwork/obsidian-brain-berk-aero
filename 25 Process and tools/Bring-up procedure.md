---
aliases:
  - "bring-up"
  - "first power-on"
tags:
  - process
  - test
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Bring-up procedure

> [!abstract] Definition
> The first power-on and test sequence for a new board, step by step, measuring before trusting.

## How it works (3 layers of "how?")

- **How?** Before power: visual inspection, meter for shorts between every rail and GND, check battery and pyro plug polarity with a meter.

  - **And how does that work?** First power from a [[Current limiting|current-limited]] bench supply; measure each rail (3V3_D, [[Analog and digital supply split|3V3_A]], 5V, VSYS) at its [[Test points|test point]]; check [[RFM96W]] sees 3.2-3.3 V before first transmit.

    - **And how does that work?** Then functional tests: sensors, [[SYNC link Board 1 to box|SYNC]] (no edges through power-up/reset), pyro into a [[Dummy load|1 Ω dummy load]], current draw before the 30-min dry run.

## Why it matters (3 layers of "why?")

- **Why?** A wrong part or solder bridge found with a current-limited supply costs a resistor, not a battery fire.

  - **But why?** Each step is a verification-matrix row (Gate 6).

    - **But why?** Test points on every block exist for this (carrier TP1-TP10, scope hook + ground).

## How we used it
[[Board 1]] bring-up list; carrier VER-07..14; combined box/Board 1 test list 1-8.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[GSFC-STD-7000B GEVS#Tailoring the verification plan]]

![[GSFC-STD-7000B GEVS#Comprehensive performance test after each stage (2.3.2)]]

## Related
- [[Test points]]
- [[Dummy load]]
- [[FNIRSI 2C53T scope]]
- [[Firmware must-dos for Board 1]]
- [[Gate status]]
- [[MLCC cracking]]
- [[GSFC-STD-7000B GEVS]]
