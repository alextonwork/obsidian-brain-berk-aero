---
aliases:
  - "B3B SRC-315"
tags:
  - source
  - b3b
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter

**Board:** [[Board 3 rev B servo board]]  
**Record:** `SRC-315` in [01_references/source_register.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/01_references/source_register.csv)

| Field | Value |
|---|---|
| Identifier | SLUSEN0A |
| Title | TPS56624x 3-V to 16-V input, 6-A synchronous [[Buck converter\|buck converter]] in SOT-563 (TPS566242 / TPS566247) |
| Organization | Texas Instruments |
| Revision / date | Rev A |
| Location | ti.com/lit/ds/symlink/tps566247.pdf; read 2026-11-14 as text via web fetch (ti.com blocked by the cloud proxy). Not committed |
| Kind | manufacturer datasheet |
| Applicability | Servo 6 V rails U9/U10: pinout (sec. 5), abs max 18 V and EN/FB 5.5 V (6.1), VIN 3-16 V and VOUT 0.6-7 V (6.3), RthJA (6.4), RDS(on), VREF 0.6 V, OCL (6.5, 7.3.6), FCCM vs Eco-mode (7.3.2), R1/R2 and Table 8-2 (8.2.2.2-8.2.2.4), layout (10.1-10.2) ([[B3B DEC-317 Two TPS566247 6 V 6 A synchronous bucks (U9 to VSA for\|DEC-317]], [[B3B DEC-321 High-current copper is drawn by hand\|DEC-321]]) |
