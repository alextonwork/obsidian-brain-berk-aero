---
aliases:
  - "B2 DEC-218"
tags:
  - decision
  - b2
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 perception board]]"
---

# B2 DEC-218 Silk references placed by `gensilk.py` (1.0 mm 0.15 mm

**Board:** [[Board 2 perception board]]  
**Record:** `DEC-218` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | [[Silkscreen\|Silk]] references placed by `gen/silk.py` (1.0 mm / 0.15 mm, clear of [[Pad size\|pads]], other silk and the edge); 29 small parts whose reference cannot fit get it hidden on silk. [[Hand soldering\|Hand assembly]] uses `fab/assembly_top_refs.pdf` (F.Fab layer: every reference drawn inside its part) and the [[BOM]] |
| Why | JLC silk minimums (precheck: text >= 1.0 mm, line >= 0.15 mm); silk over pads is clipped by JLC anyway |
| Sources | [[B2 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] |
| Status | ACCEPTED 2026-11-12 (review thread, delegated by bro) |
