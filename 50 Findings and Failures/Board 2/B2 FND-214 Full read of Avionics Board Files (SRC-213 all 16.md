---
aliases:
  - "B2 FND-214"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-214 Full read of Avionics Board Files (SRC-213 all 16

**Board:** [[Board 2 perception board]]  
**Record:** `FND-214` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Finding | Full read of Avionics Board Files ([[B2 SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]] all 16 transcripts, [[B2 SRC-214 Research papers and web pages download links\|SRC-214]], [[B2 SRC-215 Blogs, build logs and web pages\|SRC-215]]; linked pages not opened). Board 2 checks against the lessons: (a) [[LDO]] overheating from main input (Kofi Asare FC v2.0): U1 3V3 LDO carries ~40 mA from 5 V, ~70 mW, est. +14 C, OK; (b) missing HSE broke [[STM32G071RB\|STM32]] DFU (Kofi v2.5): Board 2 has the 8 MHz HSE ([[B2 DEC-206 8 MHz HSE crystal (X50328MSB2GI, CL 20 pF, 2x 30 pF C0G)\|DEC-206]]), SWD on J6 is the programming path; (c) black [[Solder mask\|mask]] hard to debug: Board 2 uses green; (d) pin headers less robust than latching JST (Positive Altitude): flight connectors J1 Micro-Fit and J2/J5 JST-GH latch, J6 header is bench-only; (e) via drill <0.3 mm can raise price ([[B2 SRC-213 Video transcript excerpts rocket flight computers and test\|SRC-213]] C3 SDG #273): independent review 2026-11-14 says JLC multilayer free tier keys on a 0.3 mm hole, so the 2 [[Via\|vias]] at 0.5/0.2 mm were set to 0.6/0.3 mm ([[B2 DEC-223 The two edge vias that `nudge_edge_vias` had shrunk to\|DEC-223]]); (f) antennas inside metal tubes fail (Engineer Me This): Board 2 radio not used in flight; (g) socketed parts under vibration: [[B2 FND-213 Library review (SRC-213 sec. C1 BPS.space Landing Model\|FND-213]] |
| Severity | layout: 2 vias resized ([[B2 DEC-223 The two edge vias that `nudge_edge_vias` had shrunk to\|DEC-223]]) |
| Disposition | [[B2 DEC-223 The two edge vias that `nudge_edge_vias` had shrunk to\|DEC-223]]; [[KiCad 7 versus KiCad 10\|KiCad 10]] CI on the push is the check |
| Status | CLOSED 2026-11-14 (review thread, delegated by bro; via-price point removed by [[B2 DEC-223 The two edge vias that `nudge_edge_vias` had shrunk to\|DEC-223]]) |
