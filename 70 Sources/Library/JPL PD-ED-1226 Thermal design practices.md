---
aliases:
  - "B1 SRC-009"
  - "LC1 SRC-009"
  - "CV3 SRC-024"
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

# JPL PD-ED-1226 Thermal design practices

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-009`, [[LC1]] `SRC-009`, [[Carrier v3]] `SRC-024`

**Open the PDF:** [[Thermal Design Practices for Electronic Assemblies.pdf]]

## What it is
JPL preferred practice: keep junction temperatures low, analyse dissipation, place heat sources sensibly.

## How we used it
[[LP2985]] junction rise on the carrier (12 C, derating.md), [[eFuse]] thermal pad [[Via|vias]] on LC1 (DEC-002), [[TPS61088|boost IC]] 45 C rise estimate on Board 1.
