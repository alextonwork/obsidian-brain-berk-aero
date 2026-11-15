---
aliases:
  - "B3B DEC-303"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-303 Servo enable = MOTOR_EN (Board 1, 100k pull-down) AND

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-303` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Servo enable = MOTOR_EN ([[Board 1]], 100k [[Pull-up resistor\|pull-down]]) AND DRV_EN_MCU (100k pull-down) in one [[74LVC1G08]] → DRV_EN. DRV_EN now does three things: turns on the battery switch Q3 (through Q4), enables both bucks (EN pins), and enables the PWM buffer (Q5 pulls SERVO_OE_N low). With DRV_EN low the servo rails are unpowered and the signal lines are high-Z with 100k pull-downs, so no servo can move |
| Why | Keeps Board 1's hardware veto from rev A, now on the servo power itself. Three independent actions per veto: switch, regulator EN, signal. EN pins take 3.3 V logic (abs max 5.5 V, threshold 1.18 V) |
| Sources | [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] sec. 6.1 (EN abs max 5.5 V), 6.5 (EN threshold); [[B3B SRC-317 SN74AHCT125 quadruple bus buffer, 3-state, TTL-compatible\|SRC-317]]; [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
