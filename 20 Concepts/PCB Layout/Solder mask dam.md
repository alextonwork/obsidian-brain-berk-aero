---
aliases:
  - "mask dam"
  - "mask web"
  - "mask bridge"
tags:
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Solder mask dam

> [!abstract] Definition
> The strip of [[Solder mask|solder mask]] left between two adjacent openings (also called a web or bridge).

## On our boards

![[dam_board1_pcb.png]]
**Board 1 PCB.** U2 (BMI088) pads leave 0.25 mm between them; the mask dam is that gap minus the mask expansion. The r36 DFM flagged 3 mask bridges at 0.01 mm elsewhere (FND-031).

![[dam_board1_3d.png]]
**Board 1 3D.**

![[solder_mask_dam_pitch.gif]]
**GIF.** Fine pitch shrinks the dam; below the fab minimum (0.10 mm at JLC) the dam is dropped and pads may bridge.

## How it works (3 layers of "how?")

- **How?** Needs a minimum width (JLC green 1 oz: about 0.1 mm).

  - **And how does that work?** If openings overlap, the dam disappears.

    - **And how does that work?** [[JLC DFM]] reports "mask bridge" when it is too thin.

## Why it matters (3 layers of "why?")

- **Why?** Without a dam, solder flows between [[Pad size|pads]] or into [[Via|vias]].

  - **But why?** [[Board 1|Board 1 r36]] DFM: mask bridge 0.01 mm (3) — all inside stock [[Footprint|footprints]], same net.

    - **But why?** Moving 15 vias in CHG-006 made room for dams.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[Solder mask]]
- [[Same-net via to pad spacing]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
