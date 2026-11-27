---
aliases:
  - "soldermask"
  - "mask"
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

# Solder mask

> [!abstract] Definition
> The coloured polymer layer over the copper, with openings only where parts are soldered.

## On our boards

![[mask_board1_pcb.png]]
**Board 1 PCB.** Pads of C17/C18 (22 µF) are mask openings; tracks and tented vias stay under mask.

![[mask_board1_3d.png]]
**Board 1 3D.** Green mask with silver pads.

![[solder_mask_openings.gif]]
**GIF.** Mask keeps solder on the pads and protects the rest of the copper.

## How it works (3 layers of "how?")

- **How?** Applied as liquid photo-imageable ink, exposed and developed.

  - **And how does that work?** Openings are slightly larger than [[Pad size|pads]] (expansion).

    - **And how does that work?** Minimum web between openings about 0.1 mm (ECSS 7.8.2.2: ≥ 100 µm).

## Why it matters (3 layers of "why?")

- **Why?** Stops solder bridging and protects copper.

  - **But why?** Under the [[Barometer|BMP581]], mask creates a step that stresses the MEMS — Bosch says no mask under the sensor ([[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the|B1 FND-026]]).

    - **But why?** Mask openings exposing traces are [[JLC DFM|DFM]] dangers ([[B1 FND-031 JLC DFM report on r36 (bro upload 2026-11-10 1239) Danger|B1 FND-031]]).

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[Solder mask dam]]
- [[Tented via]]
- [[Silkscreen]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
