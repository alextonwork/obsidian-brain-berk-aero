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
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# JPL PD-ED-1226 Thermal design practices

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-009`, [[LC1]] `SRC-009`, [[Carrier v3]] `SRC-024`

**Open the PDF:** [[Thermal Design Practices for Electronic Assemblies.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)

## What it is
JPL preferred practice: keep junction temperatures low, analyse dissipation, place heat sources sensibly.

## How we used it
[[LP2985]] junction rise on the carrier (12 C, derating.md), [[eFuse]] thermal pad [[Via|vias]] on LC1 (DEC-002), [[TPS61088|boost IC]] 45 C rise estimate on Board 1.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Limit junction temperature
> [!quote] Page 1, Practice. [[Thermal Design Practices for Electronic Assemblies.pdf#page=1|Open the PDF at page 1]]
>
>  Special emphasis should be placed on limiting the junction temperature of all active components. Proper thermal design practices take into consideration the need for ease of operation and repairability to enhance overall system reliability. The environmental conditions that the spacecraft encounters, both on the ground and in flight, are designed to include adequate margin.

**How this ties to our boards:** Every active part gets a junction-temperature check: LP2985 on the carrier (58 mW, about 12 C rise), the Board 1 boost (about 45 C rise estimate), the LC1 eFuse with thermal vias (DEC-002).

**Used in:** [[Junction temperature]], [[Thermal vias]], [[CV3 LR-43 Limit junction temperatures; analyse dissipation; place]]
