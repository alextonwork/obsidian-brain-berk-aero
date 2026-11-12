---
aliases:
  - "LC1 DEC-031"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-031 Berk Aero logo on F.SilkS 21 x 11.3 mm at (81.5, 85), the

**Board:** [[LC1]]  
**Record:** `DEC-031` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Berk Aero logo on F.SilkS: 21 x 11.3 mm at (81.5, 85), the free area above J14. Every coloured pixel of `lc1/art/berk_aero_logo.png` becomes white silkscreen. `gen/logo.py` traces it on a 0.08 mm grid into board graphics (group "berk_aero_logo", not a footprint, so schematic parity and the [[BOM]] don't change) |
| Why | bro: the logo goes on every board, visible, white, as on the static test rig board. The finest strokes (globe lines, dashed orbit) are about 0.2 mm, near JLC's 0.15 mm [[Silkscreen\|silk]] minimum, so they may print slightly soft. The lettering and [[Board outline\|outline]] are well above it. Local [[DRC]]: no new violations |
| Sources | SRC-136 (silk minimum line width) |
| Status | ACCEPTED (review thread, delegated by bro, 2026-11-12) |
