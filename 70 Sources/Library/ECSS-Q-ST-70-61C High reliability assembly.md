---
aliases:
  - "B1 SRC-015"
  - "LC1 SRC-015"
  - "CV3 SRC-011"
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

# ECSS-Q-ST-70-61C High reliability assembly

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-015`, [[LC1]] `SRC-015`, [[Carrier v3]] `SRC-011`

**Open the PDF:** [[High Reliability Assembly for Surface Mount and Through-Hole Connections.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://ecss.nl/standard/ecss-q-st-70-61c-high-reliability-assembly-for-surface-mount-and-through-hole-connections-8-april-2022/

## What it is
ESA standard for soldering and assembling SMT and THT parts for space hardware. Says parts heavier than 5 g shall be staked; requires inspectable joints and stress relief. It does not cover lead-free solder.

## How we used it
Staking the socketed [[Teensy 4.1|Teensy]] and heavy parts (B1 FND-015, carrier DEC-12, LR-15). Noted that JLC lead-free assembly falls outside this standard.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Parts over 5 g must be supported
> [!quote] Page 79, 8.x. [[High Reliability Assembly for Surface Mount and Through-Hole Connections.pdf#page=79|Open the PDF at page 79]]
>
>  Components weighing more than 5g shall be supported by either one of the following methods:
>
>  1. adhesive compounds in accordance with clause 6.11, or
>
>  2. mechanical methods.
>
>  NOTE For example: lacing.

**How this ties to our boards:** Heavy parts on solder joints alone fatigue under vibration. The socketed Teensy, big electrolytics and screw terminals get glue or a hold-down (B1 FND-015, carrier LR-15, DEC-12).

**Used in:** [[Staking]], [[Solder joint fatigue]], [[CV3 LR-15 PTH parts 5 g shall be staked]], [[B1 FND-015 Teensy and radio in friction sockets will walk out under]]

### Lead-free soldering is out of scope
> [!quote] Page 22, 1 Scope. [[High Reliability Assembly for Surface Mount and Through-Hole Connections.pdf#page=22|Open the PDF at page 22]]
>
>  This standard does not cover lead-free soldering and associated requirements.

**How this ties to our boards:** JLC assembles with lead-free solder, so this standard cannot be claimed for Board 1 or LC1 assembly. We use it for good practice only.

**Used in:** [[Reflow soldering]], [[JLC capabilities]]
