---
aliases:
  - "CV3 DEC-06"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-06 Thermocouple measurand is the hot junction. The carrier's

**Board:** [[Carrier v3]]  
**Record:** `DEC-06` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Thermocouple]] measurand is the hot junction. The carrier's job is to keep the breakout's cold-junction sensor at a uniform temperature. The TC modules stay on the bottom row, away from U1 ([[LDO]]), D1 and the [[Teensy 4.1\|Teensy]] |
| Why (source) | [[TI SNOA967A Temperature sensor PCB guidelines\|SRC-014]] (TI SNOA967A: keep temperature sensors away from heat sources and keep their thermal paths symmetric), [[CV3 TMP-002 Carrier heat sources do not bias the cold-junction sensors\|TMP-002]] |
| Alternatives considered | Mount modules nearer the Teensy (shorter [[SPI]], but warmer and uneven cold junctions) |
| Status | PROPOSED |
