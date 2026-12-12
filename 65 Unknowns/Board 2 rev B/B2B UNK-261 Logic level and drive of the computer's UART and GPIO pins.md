---
aliases:
  - "B2B UNK-261"
tags:
  - unknown
  - b2b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B UNK-261 Logic level and drive of the computer's UART and GPIO pins

**Board:** [[Board 2 rev B perception board]]  
**Record:** `UNK-261` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Logic level and drive of the computer's UART and GPIO pins used on J9 |
| Assumption used | 3.3 V: [[Carrier v3\|the carrier]] spec says all expansion-header signals use 3.3 V levels; UART1 is header pins 8 (TXD) and 10 (RXD) ([[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], checked 2026-11-30) |
| How to close | bench: run the UART at 115200 and look at the edges at the header. Series resistors on the lines this board drives are now 330 Ohm (review R1/R2, [[B2B FND-259 Review R1 the SYNC copy to the computer went through 10k\|FND-259]], [[B2B FND-260 Review R2 1k on the lines this board drives into the header\|FND-260]], [[B2B SRC-267 Output current GPIO Orin Nano dev kit (forum thread) the\|SRC-267]]) |
| Owner | bro |
| Status | CLOSED on paper 2026-11-30 (review thread, delegated by bro); the bench UART check stays |
