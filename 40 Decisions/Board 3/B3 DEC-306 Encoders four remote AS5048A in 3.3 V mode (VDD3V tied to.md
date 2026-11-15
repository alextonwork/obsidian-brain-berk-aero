---
aliases:
  - "B3 DEC-306"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-306 Encoders four remote AS5048A in 3.3 V mode (VDD3V tied to

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-306` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Encoders: four remote [[AS5048A]] in 3.3 V mode (VDD3V tied to VDD5V on the encoder board) on JST-GH 6p, pinout 1 3V3_ENC, 2 [[SPI\|SCK]], 3 GND, 4 MISO, 5 MOSI, 6 CSn. Their supply is its own AP2112K-3.3 (U3), so a shorted encoder lead cannot brown out the MCU. Each port has its own 47 Ω source resistors on SCK, MOSI and CS, 100 Ω on MISO, a 10k CS [[Pull-up resistor\|pull-up]] to 3V3_ENC, a [[TPD4E05U06]] ESD array and 100 nF. A 10k pull-down holds the shared MISO when no encoder is selected. SPI runs at 1 MHz or less |
| Why | 3.3 V mode keeps MISO at the MCU's 3.3 V level. GND sits between SCK and MISO so the clock edge has an adjacent return wire. Per-port series resistors avoid one stub driving four 305 mm cables. AS5048A MISO is high-Z with CSn high and is rated for 50 pF load |
| Sources | [[B3 SRC-305 AS5048AAS5048B magnetic rotary encoder datasheet\|SRC-305]] (3.3 V mode: VDD3V shorted to VDD5V; 15 mA; MISO 4 mA / 50 pF; SPI mode); [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.3 (series termination), sec. 1.4 (crosstalk); [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] sec. 4 p.16 (each interface circuit returns on a wire next to its signal) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
