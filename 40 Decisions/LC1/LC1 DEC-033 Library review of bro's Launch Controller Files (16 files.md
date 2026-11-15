---
aliases:
  - "LC1 DEC-033"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-033 Library review of bro's Launch Controller Files (16 files

**Board:** [[LC1]]  
**Record:** `DEC-033` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Library review of bro's "Launch Controller Files" (16 files, uploaded 2026-11-14): no change to the LC1 board or [[Gerber files\|Gerbers]] (CI #26 / 12f8636 stays the [[Release package\|release candidate]]). Results go into firmware rows FW-07..FW-11, bench tests LC1-021/022, and findings [[LC1 FND-040 Continuity sense current vs no-fire data in the new library\|FND-040]]..046. [[LC1 FND-041 MSFC-SPEC-3635C forbids fuses in firing circuits and\|FND-041]] (MSFC no-fuse / no-watchdog rule) is left for a deviation decision. |
| Why | Every hardware feature the sources ask for already exists: two or more series inhibits with readbacks (TB 23-01 items 1-3), arm only when firing (ARM rail exists only with key on), continuity current 1.6 mA, 31-36 dB under the lowest [[All-fire and no-fire current\|no-fire]] in the library, fire as a held level, pad clamps and bleed paths. Where the sources differ (fuse, watchdog, shorting relay), LC1's choice protects against inadvertent fire, which is the hazard on a ground stand. The remaining items are firmware or bench measurements, not copper. |
| Sources | SRC-138 items 1-5; SRC-139 sec 3.9.1 p.15, sec 3.9.2 p.17-18; SRC-140 p.2-3; SRC-141 p.2; SRC-142 p.2-3, p.5, p.8; SRC-143 p.11-12; SRC-144; SRC-146 p.5; [[NASA LaRC pyro firing circuit design\|SRC-129]] sec 5.3.1 |
| Status | PROPOSED (for the review thread) |
