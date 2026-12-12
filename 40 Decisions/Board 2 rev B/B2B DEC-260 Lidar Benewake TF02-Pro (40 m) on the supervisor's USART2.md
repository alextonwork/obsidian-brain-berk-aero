---
aliases:
  - "B2B DEC-260"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-260 Lidar Benewake TF02-Pro (40 m) on the supervisor's USART2

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-260` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[TF-Luna\|Lidar]]: Benewake TF02-Pro (40 m) on the supervisor's USART2 at J5 (Molex PicoBlade 4-pin, mates with the lidar's own plug). J11 keeps rev A's TF-Luna footprint on the same UART; fit one lidar only. 5 V through a 50 mOhm bead (BLM18PG121SN1D) |
| Why | TF-Luna stops at 8 m, too short for a landing approach. The MCU timestamps altitude against [[SYNC link Board 1 to box\|SYNC]] and sends it on CAN even if the computer is down. The TF02-Pro needs at least 5 V, so the 0.38 Ohm bead used on rev A (0.11 V drop at 300 mA) was replaced. The voltage at the lidar still depends on [[Board 1]]'s 5 V and the cable ([[B2B UNK-255 Voltage at the TF02-Pro (needs 5 V minimum)\|UNK-255]]). The lidar has no polarity protection, so the silkscreen names pin 1 and the wire colours ([[B2B UNK-254 TF02-Pro plug pin order against J5\|UNK-254]]) |
| Sources | [[B2B SRC-259 TF02-Pro LiDAR product manual\|SRC-259]], [[B2B SRC-201 Benewake TF-Luna Product Manual\|SRC-201]], [[B2B SRC-207 STM32G431xB datasheet\|SRC-207]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
