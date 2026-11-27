---
aliases:
  - "Freerouting 1.9"
tags:
  - tools
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Freerouting

> [!abstract] Definition
> An open-source Java autorouter that reads a Specctra DSN file exported from [[KiCad 7 versus KiCad 10|KiCad]] and writes a SES session file back.

## On our boards

![[freer_board1_pcb.png]]
**Board 1 PCB.** Signal tracks around A1 (Teensy 4.1) came from Freerouting 1.9 via vtvl_board1.dsn; power paths were done by hand.

![[freer_board1_3d.png]]
**Board 1 3D.**

![[freer_carrier_pcb.png]]
**Carrier v3 PCB.** Tracks from the Teensy socket J1 were autorouted with Freerouting v2.5.0.

![[freer_carrier_3d.png]]
**Carrier v3 3D.**

![[freerouting_versions.gif]]
**GIF.** Which Freerouting version routed which board (from the board READMEs).

## How it works (3 layers of "how?")

- **How?** Export DSN (pcb_prep.py sets classes and plane).

  - **And how does that work?** `xvfb-run -a java -jar freerouting.jar -mt 1` (single-thread, bro-approved).

    - **And how does that work?** Import SES (ses_import.py), then pours and post-route scripts.

## Why it matters (3 layers of "why?")

- **Why?** Routes hundreds of signal nets in minutes.

  - **But why?** Single-thread is deterministic.

    - **But why?** Its blind spots required post-processing ([[Autorouter blind spots]]).

## How we used it
[[Board 1]] rev A, [[Carrier v1|carrier v1]], [[LC1]] (route.py stages all/dsn/finish). [[Carrier v3]] used Claude\'s own grid router instead ([[Grid router]]).

## Related
- [[Autorouter blind spots]]
- [[Grid router]]
- [[Board generator pipeline]]
