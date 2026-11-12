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
