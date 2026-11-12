---
aliases:
  - "LC1 DEC-018"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %

**Board:** [[LC1]]  
**Record:** `DEC-018` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Fire window one-shot\|Fire window]] RC: C28 1 µF film replaced by 220 nF [[C0G dielectric\|C0G]] 5 % (KEMET C1210X224J3GACTU, 1210), R59 2.15 M to 9.76 M 1 %, discharge diode [[LCP D10 Sharp reflective memory LCD with no backlight\|D10]] 1N4148W to BAS116 ([[Package types\|SOT-23]], low leakage). Nominal window 1.49 s; worst case 1.37 to 1.73 s with 1 % divider, 5 mV offset and 15 nA leakage |
| Why | bro: in-stock parts. The 1 µF film was ±20 % and is out of stock at LCSC. C0G has no voltage or ageing drift. The 4.5× higher resistance makes leakage matter, so the discharge diode is a 5 nA part. Window stays above the 1.0 s pulse and below the 2.0 s re-check ([[LCP D35 After any reset, FIRE+ high is re-checked after 2.0 s\|D35]]) |
| Sources | [[Berk launch controller paper design\|SRC-101]] [[LCP D4 Fire window is a once-per-arming one-shot USED flip-flop\|D4]]/[[LCP D30 Diode from C_W to the ARM rail\|D30]]/[[LCP D35 After any reset, FIRE+ high is re-checked after 2.0 s\|D35]]; [[KEMET C0G MLCC catalog\|SRC-125]]; [[Diodes BAS116 datasheet\|SRC-126]]; [[TI TLV7031 datasheet\|SRC-121]] |
| Status | PROPOSED |
