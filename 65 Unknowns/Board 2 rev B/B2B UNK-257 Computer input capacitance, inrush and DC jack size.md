---
aliases:
  - "B2B UNK-257"
tags:
  - unknown
  - b2b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B UNK-257 Computer input capacitance, inrush and DC jack size

**Board:** [[Board 2 rev B perception board]]  
**Record:** `UNK-257` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Computer input capacitance, inrush and DC jack size |
| Assumption used | about 2.6 A inrush per 220 uF at 12 V/ms; pigtail [[Arming plug\|XT30]] male to 5.5 x 2.5 mm barrel (jack size not verified) |
| How to close | scope VJET and ADC_IBAT at first turn-on; check the kit's jack before buying the pigtail |
| Owner | bro |
| Status | OPEN |
