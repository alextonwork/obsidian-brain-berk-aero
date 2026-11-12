---
aliases:
  - "B1 SRC-004"
  - "LC1 SRC-004"
  - "CV3 SRC-027"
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

# TI SLVA773 Five steps to a good boost layout

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-004`, [[LC1]] `SRC-004`, [[Carrier v3]] `SRC-027`

**Open the PDF:** [[Five Steps to a Good PCB Layout of a Boost Converter.pdf]]  
**Web:** https://www.ti.com/lit/an/slva773/slva773.pdf

## What it is
TI app note: (1) output cap tight at the switch and ground, (2) keep the [[Switch node|switch node]] small, (3) input cap close, (4) [[Feedback divider|feedback divider]] close to FB and away from SW, (5) ground and [[Via|vias]], about [[Vias per amp|one via per amp]].

## How we used it
Board 1 [[TPS61088]] boost re-layout (FND-001, FND-014); LC1 hot-cap [[Placement by noise and function|placement]] (DEC-021).
