---
aliases:
  - "silk"
  - "silkscreen labels"
  - "silk labels"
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

# Silkscreen

> [!abstract] Definition
> The printed ink layer with [[Reference designator|reference designators]], polarity marks, labels and logos.

## On our boards

![[silk_board1_pcb.png]]
**Board 1 PCB.** Silk (yellow) near R_PYRO3/R_PYRO4 (4.7 Ω): ref labels plus the board-level warning text added for FND-029.

![[silk_board1_3d.png]]
**Board 1 3D.** The same silk as white ink.

![[silkscreen_fnd020_fixes.gif]]
**GIF.** Counts from FND-020 and FND-031: labels were moved off pads; the remaining silk-to-hole flags are the logo and labels near NPTH.

## How it works (3 layers of "how?")

- **How?** Printed after the [[Solder mask|mask]].

  - **And how does that work?** Minimum text height and line width at the fab (JLC: 1.0 mm high, 0.15 mm line).

    - **And how does that work?** Ink is clipped where it would land on [[Pad size|pads]] or holes.

## Why it matters (3 layers of "why?")

- **Why?** Labels prevent assembly and wiring mistakes (polarity!).

  - **But why?** ECSS 6.4 req 1200015: mark the board with part number and revision ([[B1 FND-029 Board had no board-level silkscreen text no battery or pyro|B1 FND-029]]).

    - **But why?** Silk on pads stops solder wetting, so [[JLC DFM|DFM]] flags silk-to-pad.

## How we used it
[[Board 1|Board 1 r36]]: + / - on both batteries both sides, [[Arming plug|ARM PLUG]], CH1/CH2, [[SYNC link Board 1 to box|SYNC]]>BOX, VTVL BOARD 1, REV B r36, "PYRO: [[Dummy load|DUMMY LOAD]] ONLY UNTIL REVIEWED". Carrier: "SYNC" / "B1 GND" so nobody ties it to box GND; 18 labels widened 0.12 → 0.15 mm ([[CV3 FND-15 JLC DFM on r1 gerbers, run by bro 2026-11-08) 0|CV3 FND-15]]). Berk Aero logo (2026-11-12): Board 1 r37 top silk ([[B1 CHG-010 Berk Aero logo on silkscreen|B1 CHG-010]]) and [[LC1]] front silk ([[LC1 DEC-031 Berk Aero logo on F.SilkS 21 x 11.3 mm at (81.5, 85), the|LC1 DEC-031]], proposed); the finest logo strokes are about 0.2 mm, close to the 0.15 mm minimum, so they may print soft.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Board marking with part number and revision (6.4a)]]

## Related
- [[Reference designator]]
- [[JLC DFM]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
