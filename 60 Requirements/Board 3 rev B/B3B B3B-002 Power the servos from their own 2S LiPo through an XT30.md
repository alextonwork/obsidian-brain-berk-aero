---
aliases:
  - "B3B B3B-002"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-002 Power the servos from their own 2S LiPo through an XT30

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Power the servos from their own 2S LiPo through an [[Arming plug\|XT30]] plug; nothing from [[Board 1]]'s 5 V port goes to the servos |
| Source | [[B3B SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]] (bro decision 2026-11-14); [[B3B SRC-306 Board 1 generator J_PWR2, J_SIG2, LSW2 load switch\|SRC-306]] |
| Acceptance_criterion | J4 XT30UPB-M -> fuse -> reverse block -> switch -> two 6 V bucks; 5V_IN feeds logic only ([[B3B DEC-315 Servo power comes from a separate 2S LiPo (6.6-8.4 V, LiHV\|DEC-315]]) |
| Verification_method | Inspection + bench test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
