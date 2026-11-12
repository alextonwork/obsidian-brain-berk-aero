---
aliases:
  - "LC1 FND-020"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-020 Window capacitor C28 was a 1 uF +-20 % acrylic film

**Board:** [[LC1]]  
**Record:** `FND-020` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Window capacitor C28 was a 1 uF +/-20 % acrylic film (ECP-U1C105MA5) although the paper timing assumes 5 %; it is out of stock at LCSC |
| Source | [[Berk launch controller paper design\|SRC-101]] [[LCP D4 Fire window is a once-per-arming one-shot USED flip-flop\|D4]]/[[LCP D30 Diode from C_W to the ARM rail\|D30]]; analysis/mc_timers.py; [[KEMET C0G MLCC catalog\|SRC-125]] |
| Requirements | [[LC1 LC1-004 Fire window is a once-per-arming one-shot, 1.2 to 1.8 s\|LC1-004]] |
| Current implementation | C28 R59 [[LCP D10 Sharp reflective memory LCD with no backlight\|D10]] |
| Action to close | Replaced by 220 nF [[C0G dielectric\|C0G]] 5 % + 9.76 M + BAS116; worst case 1.37 to 1.73 s including 15 nA leakage ([[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %\|DEC-018]]). bro to confirm the window still meets the paper 1.2 to 1.8 s band |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
