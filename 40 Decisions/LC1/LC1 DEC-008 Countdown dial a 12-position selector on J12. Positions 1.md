---
aliases:
  - "LC1 DEC-008"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1

**Board:** [[LC1]]  
**Record:** `DEC-008` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Countdown dial]]: a 12-position selector on J12. Positions 1 to 6 are 10, 15, 20, 30, 45 and 60 s, read through a 4.7k x7 ladder on DIAL_ADC. Positions 7 to 12 and an open wiper read INVALID, and firmware refuses to arm on INVALID. The 8.3 s hardware floor ([[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]]) is unchanged. The hardware count is 8.3 to 12.5 s, so at the 10 s position firmware must still add the 3 s hold before FIRE_CMD (hold + countdown = 13.0 s; firmware_requirements.md FW-02, review R-12) |
| Why | bro picked "Countdown dial, 10 s minimum" (2026-11-12). No dial position can be read as a value below 10 s |
| Sources | [[Berk launch controller paper design\|SRC-101]] [[LCP D52 Timing allowance applies to the E96 nominal; count target\|D52]]/[[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]]; [[NAR safety codes\|SRC-111]] (countdown minimum) |
| Status | PROPOSED |
