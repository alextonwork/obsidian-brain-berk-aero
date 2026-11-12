---
aliases:
  - "bill of materials"
  - "bom.csv"
tags:
  - fab
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# BOM

> [!abstract] Definition
> The **bill of materials**: every part, its quantity, [[Reference designator|reference designators]], value, footprint and an orderable part number.

## How it works (3 layers of "how?")

- **How?** Generated from the schematic symbols' fields.

  - **And how does that work?** For assembly, each line maps to an LCSC/JLC part number.

    - **And how does that work?** For [[Hand soldering|hand assembly]], it is the shopping list and the kitting sheet.

## Why it matters (3 layers of "why?")

- **Why?** A BOM line without a voltage rating or dielectric is not orderable correctly: [[Board 1]] FND-013 found most capacitors listed only as "22u [[Package types|1206]]".

  - **But why?** [[LC1]] writes the [[Derating|voltage derating]] into each capacitor's spec in [[Board generator pipeline|design.py]] and bom.csv ([[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|DEC-022]]).

    - **But why?** Stock decides parts: LC1 swapped [[Window comparator|TLV3201]] (no stock until 2027-02), the 1 µF film cap and the 2.9 A ferrite for in-stock parts.

## How we used it
Board 1 BOM (181 parts), [[Carrier v3|carrier v3]] BOM (3 SMD parts only, SYS-004), LC1 lc1/bom/bom.csv.

## Related
- [[Derating]]
- [[MLCC DC bias derating]]
- [[Reference designator]]
- [[Pick and place file]]
- [[Parts order]]
