---
aliases:
  - "B1 SRC-010"
  - "LC1 SRC-010"
  - "CV3 SRC-014"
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

# TI SNOA967A Temperature sensor PCB guidelines

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-010`, [[LC1]] `SRC-010`, [[Carrier v3]] `SRC-014`

**Open the PDF:** [[Temperature sensors_ PCB guidelines for surface mount devices (Rev. A).pdf]]  
**Web:** https://www.ti.com/lit/an/snoa967a/snoa967a.pdf

## What it is
TI app note: place a temperature sensor away from heat sources, use copper deliberately as a thermal path, and decide what the sensor is supposed to measure.

## How we used it
[[Barometer|BMP581]] kept 33-57 mm from heat sources (B1 DOCS_REVIEW); [[MAX31856]] cold-junction row kept away from the [[LDO]], diode and [[Teensy 4.1|Teensy]] (carrier DEC-06, LR-30, LR-31).
