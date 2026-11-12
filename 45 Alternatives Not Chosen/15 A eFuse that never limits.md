---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# 15 A eFuse that never limits

> [!warning] Not chosen
> Use an [[eFuse]] whose [[Current limiting|current limit]] (about 15 A) sits far above any fire current, so it acts only as a switch and a short-circuit cut-off.

## Why we did not choose it
[[igniter|Igniters]] need about 2 A. A limit at 15 A never acts in normal use, so every part downstream (key and [[Key switch and ABORT|ABORT]] contacts, fuse, shunt, low-side FET, [[Battery protection IC|pack protection]]) must then be rated for 15 A pulses. The LC paper's parts review sized two FETs and the S-8252AAE for that earlier 15 A choice ([[LCP D38 Keep one IRLHS6342 and the S-8252AAH (0.200 V)|LCP D38]]); a 5 A-class limit let one FET stay under 80 °C and the pack trip only above 15.8 A.

## What we chose instead
A 5 A-class limit: TPS259470L at about 4.8 A in the paper ([[LCP D23 Keep a 5 A-class current-limited eFuse (TPS259470L, R_ILM|LCP D23]]), [[TPS26636]] at 4.81 A on [[LC1]] ([[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP|DEC-002]]). In a low-resistance loop it limits only for the milliseconds the bridge takes to burn; a loop that stays shorted ends in [[Thermal shutdown|thermal shutdown]] and latch-off.

## When it would be the right choice
Loads that genuinely need high current (motor drives, many parallel igniters), where current limiting would starve the load.

## Sources
- [[TI TPS2663x eFuse datasheet]]
- [[Berk launch controller paper design]]

## Related
- [[eFuse]]
- [[Current limiting]]
- [[eFuse limit dissipation calculation]]
