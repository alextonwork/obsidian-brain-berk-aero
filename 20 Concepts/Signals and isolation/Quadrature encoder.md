---
aliases:
  - "view knob"
  - "encoder"
  - "rotary encoder"
tags:
  - interface
  - ui
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Quadrature encoder

> [!abstract] Definition
> A rotary knob with two switch outputs (A and B) 90° out of phase. The order in which they change tells the direction; the count of changes tells how far.

## On our boards

![[enc_lc1_pcb.png]]
**LC1 PCB.** J11 view-knob encoder with 10 kΩ pull-ups (DEC-009).

![[enc_lc1_sch.png]]
**LC1 schematic.**

![[quadrature_encoder_ab.gif]]
**GIF.** Read the other channel on each edge of one: the sign gives direction.

## How it works (3 layers of "how?")

- **How?** Each detent closes and opens A and B in a Gray-code sequence 00→01→11→10.

  - **And how does that work?** Firmware (or a timer peripheral) decodes the sequence into ±1 steps.

    - **And how does that work?** [[Pull-up resistor|Pull-ups]] (10k on [[LC1]] J11) set the open state; an RC or software debounce removes contact bounce.

## Why it matters (3 layers of "why?")

- **Why?** bro asked for "a knob to display [[Load cell|load cell]] and forces".

  - **But why?** It pages the display: thrust (N and kgf), pressure, [[Continuity sense|loop resistance]], battery.

    - **But why?** It is information only: no knob or display path can affect the [[Dead bus fire path|fire path]] ("firmware owns information").

## How we used it
LC1 J11 VIEW KNOB with push switch, [[LC1 DEC-009 View knob a quadrature encoder with push on J11 (10k|DEC-009]].

## Related
- [[LC1]]
- [[LC1 UDP link]]
- [[Countdown dial]]
