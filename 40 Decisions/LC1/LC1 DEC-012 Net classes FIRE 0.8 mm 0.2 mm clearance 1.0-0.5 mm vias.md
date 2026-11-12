---
aliases:
  - "LC1 DEC-012"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-012 Net classes FIRE 0.8 mm 0.2 mm clearance 1.0-0.5 mm vias

**Board:** [[LC1]]  
**Record:** `DEC-012` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Net classes: FIRE 0.8 mm / 0.2 mm clearance / 1.0-0.5 mm [[Via\|vias]], PWR 0.5 mm, default 0.2 mm. Board rules 0.15 mm minimum clearance and track, 0.3 mm minimum hole (JLC standard) |
| Why | 4.8 A limit for a 1 s pulse; [[JLC capabilities\|JLC standard capability]] |
| Sources | [[TI TPS2663x eFuse datasheet\|SRC-102]] (ILIM); [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] (stackup); [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] (via and teardrop background) |
| Status | PROPOSED |
