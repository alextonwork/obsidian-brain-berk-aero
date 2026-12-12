---
aliases:
  - "B2B DEC-255"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-255 D7 SMAJ18A and the only capacitance ahead of the switch

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-255` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | D7 SMAJ18A and the only capacitance ahead of the switch (100 nF) sit after Q2. No bulk capacitor on the battery side of Q3 |
| Why | A [[TVS diode\|TVS]] ahead of Q2 would conduct forward on a reversed pack and blow F1 every time. VRWM 18 V clears a full 4S [[LiHV cell\|LiHV pack]] (17.4 V). A bulk capacitor at a battery connector rings to about twice the pack voltage on hot-plug; 100 nF holds too little energy to lift the TVS far above its 20-22 V breakdown |
| Sources | [[B2B SRC-257 SMAJ series 400 W TVS diodes\|SRC-257]], [[B2B SRC-255 AO4407A 30 V P-channel MOSFET\|SRC-255]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
