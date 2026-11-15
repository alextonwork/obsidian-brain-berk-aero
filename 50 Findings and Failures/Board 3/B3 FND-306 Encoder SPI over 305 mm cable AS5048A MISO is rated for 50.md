---
aliases:
  - "B3 FND-306"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-306 Encoder SPI over 305 mm cable AS5048A MISO is rated for 50

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-306` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Encoder [[SPI]] over 305 mm cable: [[AS5048A]] MISO is rated for 50 pF; cable plus 100 ohm and MCU pin is about 20-30 pF. Signal integrity not measured |
| Source | [[B3 SRC-305 AS5048AAS5048B magnetic rotary encoder datasheet\|SRC-305]]; [[TI SCAA082A High speed layout guidelines\|SRC-013]] sec. 1.3 |
| Req_ids | [[B3 B3-002 Read four remote AS5048A absolute encoders over SPI on 305\|B3-002]] |
| Current implementation | 47 ohm source R on SCK/MOSI/CS, 100 ohm on MISO, SPI <= 1 MHz |
| Action to close | Bench test: scope SCK and MISO at the MCU with the real lead; read 10k angles with motors running and count [[CRC32\|CRC]]/parity errors |
| Status | OPEN |
