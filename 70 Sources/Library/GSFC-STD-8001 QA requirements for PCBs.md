---
aliases:
  - "B1 SRC-007"
  - "LC1 SRC-007"
  - "CV3 SRC-018"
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

# GSFC-STD-8001 QA requirements for PCBs

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-007`, [[LC1]] `SRC-007`, [[Carrier v3]] `SRC-018`

**Open the PDF:** [[Standard Quality Assurance Requirements for Printed Circuit Boards.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://standards.nasa.gov/standard/GSFC/GSFC-STD-8001

## What it is
NASA Goddard procurement QA for printed boards: IPC-6012 Class 3/3A, test coupons, the fab data package must match the board.

## How we used it
Fab package consistency ([[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|B1 FND-024]] off-board holes, FND-031). Class 3 not adopted for the carrier (DEV-03).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### IPC-2221 Class 3 design (5.1.1)
> [!quote] Page 12, 5.1.1. [[Standard Quality Assurance Requirements for Printed Circuit Boards.pdf#page=12|Open the PDF at page 12]]
>
>  5.1.1 PCBs shall be designed in accordance with IPC-2221 (Class 3), Generic Standard on Printed Board Design, and one or more of the following relevant design standards:

**How this ties to our boards:** NASA flight boards are Class 3. JLC standard builds are Class 2-type; we accepted that for ground hardware (carrier DEV-03).

**Used in:** [[IPC classes]], [[JLC capabilities]], [[CV3 DEV-03 GSFC-STD-8001A procurement QA (coupons, IPC-6012 Class 33A)]]
