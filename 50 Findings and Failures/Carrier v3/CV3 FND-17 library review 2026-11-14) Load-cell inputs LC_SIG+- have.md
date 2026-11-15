---
aliases:
  - "CV3 FND-17"
tags:
  - finding
  - cv3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Carrier v3]]"
---

# CV3 FND-17 library review 2026-11-14) Load-cell inputs LC_SIG+- have

**Board:** [[Carrier v3]]  
**Record:** `FND-17` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix |
| Finding | (library review 2026-11-14) [[Load cell\|Load-cell]] inputs LC_SIG+/- have no input filter fitted: C8 (10 nF [[C0G dielectric\|C0G]] across LC_SIG+/-) is DNP and there are no series resistors or [[Common-mode voltage\|common-mode]] caps. TI SDAA150 s1.4 puts an anti-alias [[Differential signal\|differential]] cap at the ADC inputs; the VECTOR II DAQ puts 0.01 uF on its bridge inputs; VECTOR II lost a commercial DAQ to a crushed load-cell cable |
| Source / rule | SRC-041 (SDAA150 s1.4); SRC-054 (VECTOR II schematic sheet PGA308); SRC-035 (HardwareX) |
| Requirements | [[CV3 THR-003 Zero-load noise on the PCB is no worse than on the\|THR-003]] |
| v3 change | Proposed: fit C8 (10 nF 50 V C0G, 5 mm). With the ~350 ohm bridge this gives a differential corner near 45 kHz, far above thrust content (VECTOR II rise 0.10-0.15 s) and below the [[ADS1220]] modulator. No copper change. Series R / CM caps not added: they need a re-layout of the 13 mm between J6 and J8, and a crushed cable can only reach AVDD/GND because excitation = AVDD_SEL |
| Evidence | 05_verification/verification_matrix.csv [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline\|VER-08]] |
| Evidence status | bench noise test with and without C8 |
| Human acceptance | accepted (2026-11-14, review thread, delegated by bro): fit C8. Checked in the board file that C8 [[Pad size\|pads]] are on LC_SIG+ and LC_SIG-. Reversible (through-hole part); if [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline\|VER-08]] shows more noise or a slower step with C8 than without, remove it. Series R and common-mode caps stay out of v3. Additions after the independent review (2026-11-14): (a) value: with a 350 ohm bridge, 10 nF gives about -15 dB at the 256 kHz modulator frequency and 47 nF about -28 dB (corner 45 kHz and 9.7 kHz; both figures recomputed by the review thread), so [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline\|VER-08]] runs both values and the quieter one stays; (b) residual risk: C8 does nothing for common-mode RF. Mitigations are the shielded cable with the J20 shield choice, a clamp-on ferrite at the case entry, and 100 to 470 ohm series resistors in line at J8 if a firing shows offset steps ([[CV3 VER-15 Stand watch the thrust zero at 1 kSPS while the igniter\|VER-15]]); (c) accepted risk: an [[igniter]] lead or ESD touching the load-cell wiring is not [[Current limiting\|current-limited]] at the ADC inputs. Control is physical: igniter wiring is kept apart from sensor wiring and no ignition circuit is on this board |
