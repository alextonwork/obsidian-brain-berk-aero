---
aliases:
  - "B1 SRC-024"
  - "LC1 SRC-024"
  - "CV3 SRC-019"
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

# Teverovsky Cracking problems in low-voltage chip ceramic capacitors

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-024`, [[LC1]] `SRC-024`, [[Carrier v3]] `SRC-019`

**Open the PDF:** [[Cracking Problems in Low-Voltage Chip Ceramic Capacitors.pdf]]  
**Web:** https://nepp.nasa.gov/

## What it is
NASA NEPP report: chip [[MLCC|MLCCs]] crack from board flex and from the heat shock of manual soldering; large chips crack more easily. Sec. 8.1 gives [[Hand soldering|hand-soldering]] and cooling rules.

## How we used it
No MLCC 1210 or larger on Board 1 (except none); assembly rules FND-022; carrier keeps hand-soldered caps leaded (LR-41); [[LC1 FND-023 MLCC flexthermal cracking risk for large chips near edges|LC1 FND-023]] checks edge distances.
