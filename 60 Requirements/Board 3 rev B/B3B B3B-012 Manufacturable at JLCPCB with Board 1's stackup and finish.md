---
aliases:
  - "B3B B3B-012"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-012 Manufacturable at JLCPCB with Board 1's stackup and finish

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-012` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Manufacturable at JLCPCB with [[Board 1]]'s stackup and finish; all parts on top; SMD by stencil + hot plate, THT (J1, J4, J5-J8) by hand |
| Source | [[B3B SRC-017 JLCPCB 4-layer stackup data\|SRC-017]]; [[GSFC-STD-8001 QA requirements for PCBs\|SRC-007]] |
| Acceptance_criterion | 4L [[JLC04161H-7628 stackup\|JLC04161H-7628]], [[ENIG]], CI [[Continuous integration\|jlc_precheck]] explained |
| Verification_method | CI + [[JLC DFM\|JLCDFM]] upload at order time |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
