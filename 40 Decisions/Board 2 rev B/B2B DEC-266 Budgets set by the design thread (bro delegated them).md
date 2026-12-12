---
aliases:
  - "B2B DEC-266"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-266 Budgets set by the design thread (bro delegated them)

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-266` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Budgets set by the design thread (bro delegated them). Power: computer 20 W typical, 25 W maximum from the perception battery; 0.43 A peak from [[Board 1]]'s 5 V (was 1.48 A on rev A). Battery: 4S, 1300-1500 mAh class. Mass: 550 g for the whole perception set, current estimate about 495 g. Details and the unweighed lines are in `board2b/SCOPE.md` |
| Why | 25 W is the kit's top power mode. 25 W for 15 minutes is 6.3 Wh; a 4S 1300 mAh pack holds about 19 Wh. Board 1 sees a lighter load than with rev A. The mass moves the vehicle's centre of gravity, so Hunter has to accept it ([[B2B UNK-256 Mass of each perception part and its effect on the\|UNK-256]]) |
| Sources | [[B2B SRC-253 NVIDIA Jetson Orin Nano Super Developer Kit product page\|SRC-253]], [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], [[B2B SRC-259 TF02-Pro LiDAR product manual\|SRC-259]], [[B2B SRC-210 Board 1 interface definition (J_PWR1, J_SIG1, SYNC\|SRC-210]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
