---
aliases:
  - "B3B DEC-317"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-317 Two TPS566247 6 V 6 A synchronous bucks (U9 to VSA for

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-317` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Two TPS566247 6 V / 6 A synchronous bucks (U9 → VSA for servos 1–2, U10 → VSB for servos 3–4): 270k/30k divider (6.00 V), 100 pF CFF, 3.3 µH SRP7028A ([[Inductor saturation\|Isat]] 12 A), 2 × 22 µF 25 V [[Package types\|1206]] + 100 nF at VIN, 3 × 22 µF 25 V 1206 + 100 µF 16 V at the output (~136 µF effective). FCCM part (TPS566247) chosen; TPS566242 (Eco-mode) is pin-compatible as the stock fallback |
| Why | Most hobby servos are rated 4.8–6 V (some 7.4 V); 6 V gives full torque without over-driving 6 V-only servos. Two rails halve each regulator's load and keep one stalled pair from browning out the other. TPS568215 / TPS56C215 / TPS56C230 were rejected because their output stops at 5.5 V. FCCM sinks the servo motors' back-feed instead of letting the rail pump up |
| Sources | [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] sec. 6.3 (VOUT 0.6–7 V), sec. 6.5 and 7.3.6 (valley OCL 6–9 A, negative OCL 3.4 A), sec. 7.3.2 (Eco-mode vs FCCM), sec. 8.2.2.2–8.2.2.4 (R1/R2 equation; Table 8-2: 3.3 µH, COUT 44–220 µF, CFF 10–470 pF; > 10 µF ceramic at VIN); [[B3B SRC-319 SRP7028A shielded power inductor 3.3 uH\|SRC-319]] |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
