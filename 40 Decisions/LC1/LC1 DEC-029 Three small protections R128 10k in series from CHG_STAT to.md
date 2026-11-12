---
aliases:
  - "LC1 DEC-029"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-029 Three small protections R128 10k in series from CHG_STAT to

**Board:** [[LC1]]  
**Record:** `DEC-029` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Three small protections: R128 10k in series from CHG_STAT to MCU pin 41 (new net CHG_STAT_R); F2 Bourns SF-1206F100-2 (1 A fast) from BAT_P to J4 pin 1 (new net BAT_SWF), so the POWER harness is fused; R125 10k as a second SHDN [[Pull-up resistor\|pull-down]] in parallel with R30 |
| Why | Review R-05 (REGN back-feeds about 2 mA into an unpowered MCU while charging), R-08 (panel harness had only the 15 A pack protector behind it), R-09 (one resistor was the only thing holding the [[eFuse]] off against its internal pull-up) |
| Sources | SRC-131 R-05, R-08, R-09; [[TI BQ25886 datasheet\|SRC-105]] sec 6 (STAT); [[TI TPS2663x eFuse datasheet\|SRC-102]] sec 8.3 (SHDN); SRC-133 |
| Status | PROPOSED |
