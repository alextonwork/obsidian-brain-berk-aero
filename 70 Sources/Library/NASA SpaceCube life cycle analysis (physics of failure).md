---
aliases:
  - "B1 SRC-012"
  - "LC1 SRC-012"
  - "CV3 SRC-025"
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

# NASA SpaceCube life cycle analysis (physics of failure)

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-012`, [[LC1]] `SRC-012`, [[Carrier v3]] `SRC-025`

**Open the PDF:** [[Life Cycle Analysis of a SpaceCube Printed Circuit Board Assembly Using Physics of Failure Methodologies.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://ntrs.nasa.gov/citations/20180002229

## What it is
NASA GSFC 2018 study of solder-joint fatigue on a flight board under vibration and thermal cycling.

## How we used it
[[Board flex]] near heavy parts drives joint fatigue, so stake heavy parts and hold the socketed [[Teensy 4.1|Teensy]] down (B1 FND-015).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Conclusion
> [!quote] Page 50, Conclusions. [[Life Cycle Analysis of a SpaceCube Printed Circuit Board Assembly Using Physics of Failure Methodologies.pdf#page=50|Open the PDF at page 50]]
>
>  Conclusions Given the outputs of the various on-orbit cases, and that the single thermal life test failure result falls within the simulated thermal vacuum data, it would seem reasonable that the CALCE SARA PWA model of the SpaceCube processor created in this study could be a predictor of the estimated lifetime in low earth orbit.

**How this ties to our boards:** Their model predicted solder joints wearing out far sooner than the mission needed. The lesson we took: board flex near heavy parts drives joint fatigue, so stake heavy parts and hold the socketed Teensy down (B1 FND-015).

**Used in:** [[Solder joint fatigue]], [[Staking]], [[B1 FND-015 Teensy and radio in friction sockets will walk out under]]
