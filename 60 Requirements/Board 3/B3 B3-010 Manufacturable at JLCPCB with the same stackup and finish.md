---
aliases:
  - "B3 B3-010"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-010 Manufacturable at JLCPCB with the same stackup and finish

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-010` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Manufacturable at JLCPCB with the same stackup and finish as [[Board 1]]; all parts on top for stencil + hot plate |
| Source | [[B3 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]]; [[Sood Building reliable PCBs lessons learned\|SRC-022]] |
| Acceptance_criterion | CI [[DRC\|DRC/ERC]] 0 errors, [[Continuous integration\|jlc_precheck]] explained, all SMD on top |
| Verification_method | CI + [[JLC DFM\|JLCDFM]] upload |
| Status | PROPOSED |
