---
aliases:
  - "B3B DEC-322"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-322 Re-spin for review B3B-R1..R10 (commit 86348a3 review) (1)

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-322` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Re-spin for review B3B-R1..R10 (commit 86348a3 review): (1) encoder connectors J9–J12 become top-entry JST GH BM06B-GHS-TBT (same pinout), [[Courtyard\|courtyards]] 0.6 mm in from the long edges, so the plugs enter from above and no connector opens toward the tube wall; (2) board-level silkscreen: J4 "−"/"+", "2S LiPo ONLY", "SERVO BATT", servo header column order "S + −", S1–S4, rail names 6V A / 6V B, ENC1–ENC4, "5V from B1", "B1 LINK", board name and revision on both sides (`gen/silk.py`); (3) INA180 IN− (U8 pin 4) no longer gets a per-pad via into the In2 VS_IN plane, so it reaches the shunt only through its Kelvin track; (4) the four PWM [[Pull-up resistor\|pull-downs]] go from 100k to 10k; (5) the optional 100 nF VIN caps C17/C26 move right under each buck's pin 1; (6) [[BOM]]: [[Arming plug\|XT30]] joins the hand-soldered THT parts, with a note on iron/preheat; shunt rated 4 W everywhere; (7) order file = [[KiCad 7 versus KiCad 10\|KiCad 10.0.8]] CI [[Gerber files\|Gerbers]] with sha256 |
| Why | R1: a side-entry GH plug and its wires need more than the ≤3.45 mm between a 36 mm board edge and a 42.9 mm bore. R3: the plane via tied IN− 0.22 mΩ below the shunt pad (about 4 % high). R4: PB4 resets as NJTRST with a ~40k pull-up to 3.3 V; against 10k the PWM3 buffer input sits at about 0.66 V, below the AHCT low threshold of 0.8 V (100k gave ~2.4 V). R10: a HF cap only helps within ~1 mm of the VIN pin |
| Sources | Review record above; [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] sec. 8.2.2.4, 10.1 (HF input cap at the VIN pin); [[B3B SRC-318 INA180 current-sense amplifier, gain 50 VV\|SRC-318]] (INA180 input); JST GH catalogue via DigiKey 2026-11-14 (BM06B-GHS-TBT, top entry, mated height 7.3 mm, 19,835 in stock) |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
