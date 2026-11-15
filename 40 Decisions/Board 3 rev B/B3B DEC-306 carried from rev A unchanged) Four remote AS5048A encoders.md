---
aliases:
  - "B3B DEC-306"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-306 carried from rev A unchanged) Four remote AS5048A encoders

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-306` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | (carried from rev A unchanged) Four remote [[AS5048A]] encoders in 3.3 V mode on JST-GH 6p (1 3V3_ENC, 2 [[SPI\|SCK]], 3 GND, 4 MISO, 5 MOSI, 6 CSn) from their own AP2112K-3.3 (U3); per-port 47 Ω on SCK/MOSI/CS, 100 Ω on MISO, 10k CS [[Pull-up resistor\|pull-up]], [[TPD4E05U06]] ESD, 100 nF; 10k MISO pull-down; SPI ≤ 1 MHz |
| Why | Unchanged reasons: shorted encoder lead cannot brown out the MCU; series termination on 305 mm leads; GND between SCK and MISO |
| Sources | [[B3B SRC-305 AS5048AAS5048B magnetic rotary encoder datasheet\|SRC-305]]; [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.3, 1.4; [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 p.16; [[B3B SRC-310 TPD4E05U06 4-channel ESD; KiCad symbol\|SRC-310]] |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
