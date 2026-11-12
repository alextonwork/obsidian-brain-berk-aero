---
aliases:
  - "B1 SRC-008"
  - "LC1 SRC-008"
  - "CV3 SRC-012"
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

# NASA-HDBK-4001A Electrical grounding architecture

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-008`, [[LC1]] `SRC-008`, [[Carrier v3]] `SRC-012`

**Open the PDF:** [[ELECTRICAL GROUNDING ARCHITECTURE FOR UNCREWED SPACECRAFT.pdf]]  
**Web:** https://standards.nasa.gov/standard/NASA/NASA-HDBK-4001

## What it is
NASA handbook (2025-07-15) on how to ground a spacecraft: signal returns, shields, [[Galvanic isolation|isolation]] between subsystems, pyro circuits, and DC ground currents that disturb magnetometers.

## How we used it
Pyro return kept local and away from the sensors (B1), magnetometer DC field limitation (sec. 4 p. 22, [[B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board|B1 FND-027]]), optical isolation of the [[SYNC link Board 1 to box|SYNC link]] (LR-27), [[Load cell|load-cell]] shield is not a signal return (sec. 5.2.3, 5.2.8, carrier DEC-04), LC1 shares no conductor with other boards (DEC-014).
