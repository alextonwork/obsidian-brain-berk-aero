---
aliases:
  - "B1 SRC-022"
  - "LC1 SRC-022"
  - "CV3 SRC-022"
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

# Sood Building reliable PCBs lessons learned

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-022`, [[LC1]] `SRC-022`, [[Carrier v3]] `SRC-022`

**Open the PDF:** [[Building Reliable Printed Circuit Boards - the Lessons Learne.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)

## What it is
NASA GSFC workshop slides (2018): PCB failure mechanisms such as [[Conductive anodic filament|CAF]], thin [[Annular ring|annular rings]], plating cracks, ENIG black pad, [[HASL]] unevenness, contamination and [[Electrochemical migration|electrochemical migration]].

## How we used it
ENIG choice (B1 FND-021), flux cleaning (FND-022), CAF review (FND-023).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Black pad in ENIG
> [!quote] Page 42, slide 42. [[Building Reliable Printed Circuit Boards - the Lessons Learne.pdf#page=42|Open the PDF at page 42]]
>
>  • The ‘Black Pad’ phenomenon in Electroless Nickel over Immersion Black Pad Gold (ENIG) board finish manifests itself as gray to black appearance of the solder pad coupled with either poor solderability or solder connection, Nickel

**How this ties to our boards:** The known weak spot of ENIG: a bad nickel layer gives brittle joints. We still chose ENIG for Board 1 (flat [[Pad size|pads]] for [[Package types|QFN]] and fine pitch, no [[Metal whiskers|tin whiskers]]) because JLC controls the process and the risk is low at our volumes (FND-021).

**Used in:** [[Black pad]], [[ENIG]], [[HASL surface finish for Board 1]], [[B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL]]
