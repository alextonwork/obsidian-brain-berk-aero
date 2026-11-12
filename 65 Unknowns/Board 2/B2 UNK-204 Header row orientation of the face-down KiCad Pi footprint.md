---
aliases:
  - "B2 UNK-204"
tags:
  - unknown
  - b2
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 perception board]]"
---

# B2 UNK-204 Header row orientation of the face-down KiCad Pi footprint

**Board:** [[Board 2 perception board]]  
**Record:** `UNK-204` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Header row orientation of the face-down [[KiCad 7 versus KiCad 10\|KiCad]] Pi footprint matches a [[Raspberry Pi Zero 2 W\|Pi Zero 2 WH]] |
| Assumption used | KiCad stock footprint (drawn from rpi_MECH_Zero_1p2) is correct |
| How to close | dry-fit Pi on the bare PCB before soldering the socket; meter pin 2 to 5V_PI |
| Owner | bro |
| Status | CLOSED 2026-11-12 by review thread (delegated by bro): footprint checked against the Pi Zero mechanical drawing; holes x 141.27/199.27 y 61.02/84.03; odd row y 82.75 even row y 85.30; pin 1 x 146.14. Dry-fit + pin 2 meter check stay on the [[Bring-up procedure\|bring-up]] list |
