---
aliases:
  - "B3B FND-B02"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B02 AO4407A RDS(on) at VGS -6 V not read from the AOS

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B02` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | AO4407A RDS(on) at VGS -6 V not read from the AOS datasheet; LCSC lists 38 mOhm at 5 V (that figure looks like a VGS -4.5 V max); the [[Power budget\|power budget]] assumes <= 20 mOhm |
| Source | [[B3B SRC-316 AO4407A 30 V P-channel MOSFET (SOIC-8)\|SRC-316]] |
| Req_ids | [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A\|B3B-003]]; [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Current implementation | 0.77 W per FET at 6.2 A if 20 mOhm |
| Action to close | Read AOS datasheet RDS(on) vs VGS curve; if > 25 mOhm at -6 V consider a lower-RDS part in SOIC-8 (same pinout) |
| Status | CLOSED (2026-11-14, review thread, delegated by bro): AOS AO4407A Rev 11.1 RDS(on) max 17 mOhm at VGS -6 V, 13 mOhm at -10 V; the 20 mOhm budget assumption is conservative at 25 C |
