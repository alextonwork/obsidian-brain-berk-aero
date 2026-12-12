---
aliases:
  - "B2B DEC-268"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-268 Carried over from rev A without change J1 and J2 pinouts

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-268` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Carried over from rev A without change: J1 and J2 pinouts, FDCAN1 on PA11/PA12, 8 MHz crystal, [[CAN bus\|TJA1051T/3]] with split termination and NUP2105L, [[SYNC link Board 1 to box\|SYNC]] input network, FAULT_N driver, AP2112K 3.3 V, SMAJ6.0A on 5 V, SWD/debug header. The In2 one-spoke rule is kept for through-hole ground [[Pad size\|pads]] |
| Why | These circuits passed rev A's reviews and CI. See rev A DEC-201, 202, 205-209, 219, 221 |
| Sources | [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]], [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[B2B SRC-207 STM32G431xB datasheet\|SRC-207]], [[B2B SRC-208 TJA1051 high-speed CAN transceiver\|SRC-208]], [[B2B SRC-209 AP2112 600 mA CMOS LDO\|SRC-209]], [[B2B SRC-212 NUP2105L dual-line CAN bus protector datasheet\|SRC-212]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
