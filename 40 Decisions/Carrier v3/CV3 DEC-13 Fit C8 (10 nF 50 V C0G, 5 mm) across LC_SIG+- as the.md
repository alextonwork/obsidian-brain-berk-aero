---
aliases:
  - "CV3 DEC-13"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-13 Fit C8 (10 nF 50 V C0G, 5 mm) across LC_SIG+- as the

**Board:** [[Carrier v3]]  
**Record:** `DEC-13` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Fit C8 (10 nF 50 V [[C0G dielectric\|C0G]], 5 mm) across LC_SIG+/- as the [[Load cell\|load-cell]] [[Differential signal\|differential]] input filter. [[BOM]] change only; [[Gerber files\|Gerbers]] stay r3 |
| Why (source) | [[CV3 FND-17 library review 2026-11-14) Load-cell inputs LC_SIG+- have\|FND-17]]. SRC-041 (TI SDAA150 s1.4: differential anti-alias cap at the ADC inputs), SRC-054 (VECTOR II: 0.01 uF on bridge inputs), SRC-033 (TI SBAA532A s6.1: v3 already matches the four-wire [[Ratiometric measurement\|ratiometric]] circuit) |
| Alternatives considered | Add series R + CM caps (needs re-layout of the analog [[Copper pour\|zone]] next to J8; not justified while excitation = AVDD); leave C8 DNP (no RF shunt at the ADC) |
| Status | ACCEPTED 2026-11-14 (review thread, delegated by bro). BOM change only, r3 Gerbers unchanged. Remove C8 if [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline\|VER-08]] shows it makes noise or step response worse |
