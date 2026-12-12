---
aliases:
  - "B2B DEC-265"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-265 Same outline, holes, stackup and layout rules as rev A 110

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-265` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Same [[Board outline\|outline]], holes, stackup and layout rules as rev A: 110 x 52 mm, four [[Mounting holes\|M3 holes]] 3.5 mm in from the corners (103 x 45 mm pattern), 4 layers [[JLC04161H-7628 stackup\|JLC04161H-7628]], In1 solid ground, 0.5 mm copper-to-edge, [[Via\|vias]] 0.6 / 0.3 mm, [[Package types\|1206]] capacitors kept away from connectors and holes, Berk Aero logo on the bottom [[Silkscreen\|silk]] |
| Why | Hunter already has the rev A mounting drawing, so rev A and rev B swap in the same place. Mounting holes on every board is bro's standing rule (2026-11-29). Standard through vias and a stock stackup follow the NASA small-satellite advice and JLC's free tier |
| Sources | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] (8.4), [[TI SCAA082A High speed layout guidelines\|SRC-013]], [[B2B SRC-017 JLCPCB 4-layer stackup data\|SRC-017]], [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] (sec. 3), [[B2B SRC-265 Detailed Design and Analysis Electrical Board Layout best\|SRC-265]], [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
