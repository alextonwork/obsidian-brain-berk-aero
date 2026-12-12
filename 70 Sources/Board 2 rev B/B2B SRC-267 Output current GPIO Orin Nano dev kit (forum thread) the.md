---
aliases:
  - "B2B SRC-267"
tags:
  - source
  - b2b
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B SRC-267 Output current GPIO Orin Nano dev kit (forum thread) the

**Board:** [[Board 2 rev B perception board]]  
**Record:** `SRC-267` in [01_references/source_register.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/01_references/source_register.csv)

| Field | Value |
|---|---|
| Identifier | NVIDIA developer forum 268802 |
| Title | Output current GPIO Orin Nano dev kit (forum thread): [[Carrier v3\|the carrier]] board uses TI TXB0108 level shifters between the 1.8 V module pins and the 3.3 V 40-pin header; auto-direction, weak output, sensitive to pull resistors and load |
| Organization | NVIDIA developer forum |
| Revision / date | 2023-10-08 |
| Location | https://forums.developer.nvidia.com/t/output-current-gpio-orin-nano-dev-kit/268802 (read 2026-11-30) |
| Kind | forum thread (not a specification) |
| Applicability | Series resistors on lines this board drives into the header ([[B2B DEC-264 Computer link J9 (JST-GH 7-pin) UART both ways, heartbeat\|DEC-264]]). The TXB0108 figures (about 4 kOhm output, driver of at least 2 mA, high-Z when unpowered) are as quoted in the review record of 2026-11-30 from the TI datasheet; the design thread did not re-read the datasheet. The NVIDIA carrier specification itself could not be fetched |
