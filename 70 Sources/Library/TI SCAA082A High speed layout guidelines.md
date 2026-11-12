---
aliases:
  - "B1 SRC-013"
  - "LC1 SRC-013"
  - "CV3 SRC-013"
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
---

# TI SCAA082A High speed layout guidelines

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-013`, [[LC1]] `SRC-013`, [[Carrier v3]] `SRC-013`

**Open the PDF:** [[High Speed Layout Guidelines (Rev. A).pdf]]  
**Web:** https://www.ti.com/lit/an/scaa082a/scaa082a.pdf

## What it is
TI app note on [[Return current path|return paths]]: keep the [[Solid ground plane|reference plane]] continuous under signals, never route over a gap, do not split planes, place blocks so no split is needed.

## How we used it
Board 1 solid In1 plane; carrier one unsplit GND with B.Cu as plane (DEC-01..03, LR-23); LC1 two solid inner GND planes (DEC-013).
