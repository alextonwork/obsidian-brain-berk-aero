---
aliases:
  - "B1 SRC-029"
  - "LC1 SRC-029"
  - "CV3 SRC-021"
tags:
  - source
  - library
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# NASA The art of metal whisker appreciation

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-029`, [[LC1]] `SRC-029`, [[Carrier v3]] `SRC-021`

**Open the PDF:** [[The Art of Metal Whisker Appreciation A Practical Guide for Electronics Professionals.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://nepp.nasa.gov/whisker/

## What it is
NASA GSFC guide to tin whiskers: pure tin finishes grow conductive whiskers; adding lead mitigates but does not eliminate them; conformal coat helps.

## How we used it
Carrier finish is leaded HASL (LR-42); Board 1 is ENIG (no tin finish on the [[Pad size|pads]]).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Pb in Sn is a mitigation, not an elimination
> [!quote] Page 25, slide 25. [[The Art of Metal Whisker Appreciation A Practical Guide for Electronics Professionals.pdf#page=25|Open the PDF at page 25]]
>
>  Why does Pb in Sn work as whisker quencher?
>
>  • Pb in Sn is a mitigation, not a complete elimination of Sn whiskers. Whiskers may still grow.
>
>  • Pb does not affect long-range diffusion of Sn [Woodrow, 2009].
>
>  • Thus Pb probably influences the process of whisker initiation.

**How this ties to our boards:** Carrier v3 uses leaded HASL, which slows whisker growth but does not stop it (LR-42). Board 1 is ENIG, so there is no tin finish on its pads at all.

**Used in:** [[Metal whiskers]], [[HASL]], [[ENIG]], [[CV3 LR-42 Pure Sn finishes grow whiskers; Pb in Sn mitigates (doesn't]]
