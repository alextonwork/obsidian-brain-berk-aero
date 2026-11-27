---
aliases:
  - "Gerbers"
  - "Gerber"
  - "gerber zip"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Gerber files

> [!abstract] Definition
> The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, [[Solder mask|solder mask]], silkscreen, paste and [[Board outline|outline]]. The fab plots them directly.

## On our boards

![[gerber_board1_pcb.png]]
**Board 1 PCB.** All layers shown together; each one becomes its own Gerber file (F_Cu, B_Cu, F_Silkscreen, Edge_Cuts...).

![[gerber_layers_stack_u9.gif]]
**GIF.** Real Board 1 layers around U9 (TPS61088) added one Gerber file at a time.

## How it works (3 layers of "how?")

- **How?** [[KiCad 7 versus KiCad 10|KiCad]] (or `kicad-cli pcb export gerbers`) writes one file per layer.

  - **And how does that work?** A drill file (Excellon) gives hole positions and sizes separately ([[Drill file]]).

    - **And how does that work?** They are zipped and uploaded; JLC renders them and runs [[JLC DFM|DFM]] checks.

## Why it matters (3 layers of "why?")

- **Why?** The fab never sees your KiCad project, only these files, so they *are* the design as built.

  - **But why?** A release must be the exact zip that passed checks: [[Board 1]] order spec names `vtvl_board1_r35_kicad10_gerbers_UNAPPROVED.zip` (later superseded by r36 because r35 had off-board drill holes).

    - **But why?** CI regenerates Gerbers on every push so they are always downloadable ([[Continuous integration]]).

## How we used it
Board 1 fab/REV-B_r35, r36 in PR #4; [[Carrier v3|carrier v3]]; [[LC1]] via `tools/kicad_release`.

## How it fails if done wrong
Exporting from a stale copy or wrong revision → the fab makes the wrong board. Missing outline layer → fab rejects or guesses.

## Sources
- [[GSFC-STD-8001 QA requirements for PCBs]]

## Related
- [[Drill file]]
- [[JLC DFM]]
- [[Release package]]
- [[BOM]]
- [[Pick and place file]]
