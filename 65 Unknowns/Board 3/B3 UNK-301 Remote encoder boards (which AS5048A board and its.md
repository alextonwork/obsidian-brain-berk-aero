---
aliases:
  - "B3 UNK-301"
tags:
  - unknown
  - b3
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 UNK-301 Remote encoder boards (which AS5048A board and its

**Board:** [[Board 3 gimbal board]]  
**Record:** `UNK-301` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Remote encoder boards (which [[AS5048A]] board and its connector) |
| Current value / assumption | Assumed: an AS5048A breakout in 3.3 V mode (VDD3V tied to VDD5V, 10 uF + 100 nF on the encoder board) with a JST-GH 6p lead wired to J8-J11 pinout |
| Why it matters | Wrong supply mode or pinout = no angle data or damaged encoder |
| Owner | bro |
| Resolution plan | Pick the encoder board; wire its lead to the J8-J11 pinout in [[B3 DEC-306 Encoders four remote AS5048A in 3.3 V mode (VDD3V tied to\|DEC-306]] |
| Status | OPEN |
