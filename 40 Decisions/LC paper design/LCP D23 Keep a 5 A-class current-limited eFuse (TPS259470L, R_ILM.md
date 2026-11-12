---
aliases:
  - "LCP D23"
tags:
  - decision
  - lcp
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC paper design]]"
---

# LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM

**Board:** [[LC paper design]]  
**Record:** `D23` in [decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/main/spec/decisions.md)

| Field | Value |
|---|---|
| Date | 2026-10-05 |
| Decision | Keep a 5 A-class [[Current limiting\|current-limited]] [[eFuse]] (TPS259470L, R_ILM 698 ohm, about 4.8 A); [[MOSFET\|low-side MOSFET]] IRLHS6342; pack FETs SiS444DN |
| Reason | In a low-resistance loop the eFuse limits only for the milliseconds the bridge takes to burn; a loop that stays shorted ends in [[Thermal shutdown\|thermal shutdown]] and latch-off, which is the intended response. A [[15 A eFuse that never limits]] pushed the contacts, fuse and shunt past their ratings to deliver current the [[igniter\|initiator]] does not need |
