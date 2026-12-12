---
aliases:
  - "B2B DEC-264"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-264 Computer link J9 (JST-GH 7-pin) UART both ways, heartbeat

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-264` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Computer link J9 (JST-GH 7-pin): UART both ways, heartbeat in, shutdown request out, [[SYNC link Board 1 to box\|SYNC]] copy out, ground on both end pins. Series resistors: 330 Ohm on the three lines this board drives into the computer's header (UART to the computer R25, shutdown request R29, SYNC copy R22), 1k on the two lines the computer drives (its UART TX R26, heartbeat R27). Amended 2026-11-30 by review R1/R2: was 1k on every line and 10k on SYNC. J10 (JST-GH 3-pin): camera trigger out through 330 Ohm, strobe in through 1k. FAULT_N to [[Board 1]] stays an open-drain 2N7002 |
| Why | The computer and the supervisor are powered from different supplies and either can be off while the other is on. The kit's header sits behind TXB0108 level shifters that hold each pin through about 4 kOhm, so a line driven into it needs a stiff source: 330 Ohm gives about 3.0 V at the header, 10k gave about 0.9 V. An unpowered TXB0108 is high-impedance, and firmware sets the driven pins to inputs while the computer is off (B2B-FW-06). The 1k parts still limit current into the supervisor's pins. The heartbeat lets the supervisor detect a hung computer and power-cycle it; the shutdown request gives Linux time to close files |
| Sources | [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] (5.2.3), [[B2B SRC-207 STM32G431xB datasheet\|SRC-207]], [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], [[B2B SRC-267 Output current GPIO Orin Nano dev kit (forum thread) the\|SRC-267]] |
| Status | ACCEPTED 2026-11-30 as amended by review R1/R2 (review thread, delegated by bro) |
