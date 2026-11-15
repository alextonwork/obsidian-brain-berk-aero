---
aliases:
  - "B3B DEC-315"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-315 Servo power comes from a separate 2S LiPo (6.6-8.4 V, LiHV

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-315` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Servo power comes from a separate 2S LiPo (6.6–8.4 V, [[LiHV cell\|LiHV]] 8.7 V) on an Amass XT30UPB-M vertical plug J4 (pin 1 "−" = GND, pin 2 "+" = BAT_RAW). 2S only: 3S (12.6 V) would leave the SMBJ10A conducting |
| Why | Servo stall currents (2–3 A each) are far above [[Board 1]]'s 1.39 A port. [[Arming plug\|XT30]] is rated 15 A, 0.65 mΩ; the vertical PCB version is in stock (the side-entry XT30PW is not) |
| Sources | [[B3B SRC-320 Battery input parts Amass XT30UPB-M vertical PCB plug; OTW\|SRC-320]] (XT30 15 A); [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] (VIN max 16 V, abs max 18 V); 03_analysis/power_budget.md |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
