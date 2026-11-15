---
aliases:
  - "B3B FND-B15"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B15 Q3 turn-on the 10 nF gate cap sets the gate ramp, not the

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B15` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Q3 turn-on: the 10 nF gate cap sets the gate ramp, not the drain slew; the ~50 uF of buck input ceramics may charge in ~20 us at tens of amps peak from C9/C10 (~1.6 mJ, inside FET and fuse ratings). The [[Board generator pipeline\|design.py]] note ('no inrush spike') overstates the effect |
| Source | independent look 2026-11-15 (other thread, proposal) |
| Req_ids | [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Current implementation | 10 nF gate cap + 100k [[Pull-up resistor\|pull-up]] ([[B3B DEC-316 Battery protection and switching, in order along the centre\|DEC-316]]) |
| Action to close | Bench: scope VBAT and VS_IN at DRV_EN rising; if VBAT dips, raise the gate cap or add a drain-gate cap (value change only). Correct the note at the next regeneration |
| Status | OPEN; not a gate blocker |
