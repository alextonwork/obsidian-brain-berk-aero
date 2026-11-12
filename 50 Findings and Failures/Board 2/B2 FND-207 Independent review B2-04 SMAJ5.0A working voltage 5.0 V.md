---
aliases:
  - "B2 FND-207"
tags:
  - finding
  - b2
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 perception board]]"
---

# B2 FND-207 Independent review B2-04 SMAJ5.0A working voltage 5.0 V

**Board:** [[Board 2 perception board]]  
**Record:** `FND-207` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Finding | Independent review B2-04: SMAJ5.0A working voltage 5.0 V sits on the 5.0-5.25 V rail (leakage) |
| Severity | check |
| Disposition | D1 changed to SMAJ6.0A (same SMA footprint; VBR min 6.67 V; clamp 10.3 V at Ipp vs 9.2 V). Note: the clamp is above the [[TPS22918]] 6 V abs max |
| Status |  so D1 is surge/ESD help only |
