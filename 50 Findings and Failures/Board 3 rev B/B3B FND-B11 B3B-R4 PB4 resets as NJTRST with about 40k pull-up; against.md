---
aliases:
  - "B3B FND-B11"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B11 B3B-R4 PB4 resets as NJTRST with about 40k pull-up; against

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B11` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | review |
| Finding | B3B-R4: PB4 resets as NJTRST with ~40k [[Pull-up resistor\|pull-up]]; against 100k the PWM3 buffer input sits near 2.4 V until firmware runs |
| Source | review 2026-11-14; ST RM0440 (from reviewer) |
| Req_ids | [[B3B B3B-005 Servos cannot move unless Board 1 MOTOR_EN is high AND the\|B3B-005]] |
| Current implementation | Fixed in re-spin: PWM pull-downs 10k (0.66 V < AHCT VIL 0.8 V); firmware B3B-FW-01 configures PB4/PB6 before DRV_EN_MCU |
| Action to close | Review re-check; bench check PWM3 level in reset |
| Status | CLOSED (2026-11-14, review thread, delegated by bro), re-check of board 66277e5 |
