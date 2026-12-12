---
aliases:
  - "B2B DEC-256"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-256 Q3 gate network 47k gate to source, 22k to Q4 (2N7002), 1

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-256` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Q3 gate network: 47k gate to source, 22k to Q4 (2N7002), 1 uF gate to source, 47 nF gate to drain, 12 V zener D8. Output rises at about 12 V/ms |
| Why | VGS is 0.68 x pack voltage (11.8 V at 17.4 V), inside the +/-25 V rating and under the zener. The 47 nF Miller capacitor sets the output slew, so the inrush into the computer's input capacitors is about 2.6 A per 220 uF instead of a spark-level surge. The 1 uF holds the gate at the source when the pack is plugged in (0.75 V coupled, under the 1.7 V minimum threshold), so the computer cannot blip on. Turn-off takes about 70 ms; a hard short is the fuse's job. The computer's input capacitance is not known ([[B2B UNK-257 Computer input capacitance, inrush and DC jack size\|UNK-257]]) |
| Sources | [[B2B SRC-255 AO4407A 30 V P-channel MOSFET\|SRC-255]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
