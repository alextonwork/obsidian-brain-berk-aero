---
aliases:
  - "B3B B3B-011"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-011 Fit inside the 2 in airframe tube with every connector

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-011` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Fit inside the 2 in airframe tube with every connector mated and its cable dressed: board width <= 36 mm; no connector opens toward the tube wall; the tallest mated plug plus its cable bend stays inside the headroom above the board (about 31 mm at the centre line in a 42.9 mm bore, all parts on top) |
| Source | Hunter Dobson airframe numbers 2026-11-12 (42.9 mm bore derived, to be confirmed for the 2 in tube); review B3B-R6; [[B3B DEC-320 Layout 158 x 36 mm, 4 layers (JLC04161H-7628), all parts on\|DEC-320]], [[B3B DEC-322 Re-spin for review B3B-R1..R10 (commit 86348a3 review) (1)\|DEC-322]] |
| Acceptance_criterion | 158 x 36 mm [[Board outline\|outline]]; J9-J12 top entry (mated height 7.3 mm); J4 [[Arming plug\|XT30]] and servo plugs vertical; height checked against the confirmed bore |
| Verification_method | Inspection + fit check with mated plugs in a tube section |
| Status | BASELINED (2026-11-14, review thread, delegated by bro); reworded per review B3B-R6 (PROPOSED wording) |
