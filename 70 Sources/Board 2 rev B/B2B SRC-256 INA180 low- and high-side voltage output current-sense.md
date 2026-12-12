---
aliases:
  - "B2B SRC-256"
tags:
  - source
  - b2b
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B SRC-256 INA180 low- and high-side voltage output current-sense

**Board:** [[Board 2 rev B perception board]]  
**Record:** `SRC-256` in [01_references/source_register.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/01_references/source_register.csv)

| Field | Value |
|---|---|
| Identifier | SBOS741 (INA180) |
| Title | INA180 low- and high-side voltage output current-sense amplifier |
| Organization | Texas Instruments |
| Revision / date | current |
| Location | ti.com/lit/ds/symlink/ina180.pdf (read 2026-11-29) |
| Kind | manufacturer datasheet |
| Applicability | Pinout A (DBV): 1 OUT, 2 GND, 3 IN+, 4 IN-, 5 VS; A2 gain 50; [[Common-mode voltage\|common mode]] -0.2..26 V, abs max 26 V; input series R <= 10 Ohm ([[B2B DEC-257 Battery current 10 mOhm 2512 shunt R30 on the high side\|DEC-257]]) |
