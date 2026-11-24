---
aliases:
  - "LC1 UNK-002"
tags:
  - unknown
  - lc1
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[LC1]]"
---

# LC1 UNK-002 Battery pack cell and capacity

**Board:** [[LC1]]  
**Record:** `UNK-002` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Battery pack cell and capacity |
| Current value / assumption | [[Li-ion 2S pack\|2S Li-ion]] 18650, 2.9 Ah min (spec [[LCP D28 Energy budget uses the 2.9 Ah datasheet minimum, ARM loads\|D28]]) |
| Why it matters | [[Energy budget]], [[Arming plug\|XT30]] pack wiring |
| Owner | bro |
| Plan | PROPOSED 2026-11-23 (bro asked Claude to pick): PowerPackHub Samsung 30Q 2S1P 3000 mAh XT30 variant, unprotected cells (U1 [[S-8252]] on LC1 is the [[Battery protection IC\|pack protection]]), https://powerpackhub.com/products/samsung-30q-2s-18650-battery-pack-7-4v-3000mah-15a-rc; balance lead unused (charge via [[BQ25886]]); meter XT30 polarity vs [[LC1 DEC-010 Battery connector XT30PW-M. Pad 1 is - (BATN) and pad 2 is\|DEC-010]] before first plug-in |
| Status | OPEN |
