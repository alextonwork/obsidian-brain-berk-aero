---
aliases:
  - "B1 SRC-005"
  - "LC1 SRC-005"
  - "CV3 SRC-026"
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

# Bhargava 2011 Buck converter EMI reduction by layout

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-005`, [[LC1]] `SRC-005`, [[Carrier v3]] `SRC-026`

**Open the PDF:** [[DC-DC Buck Converter EMI Reduction Using PCB.pdf]]  
**Web:** https://ieeexplore.ieee.org/

## What it is
IEEE Trans. EMC research paper: a flat high-di/dt loop on one layer over a [[Solid ground plane|ground plane]] radiates least; layout changes alone cut buck EMI.

## How we used it
Supporting source for the charger [[PMID capacitor loop|PMID loop]] fix ([[B1 DEC-006 Charger switch node moves to In2, so the PMID cap GND can|B1 DEC-006]], CHG-004) and LC1 buck input cap (DEC-013).
