---
aliases:
  - "B3 B3-002"
tags:
  - requirement
  - b3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 B3-002 Read four remote AS5048A absolute encoders over SPI on 305

**Board:** [[Board 3 gimbal board]]  
**Record:** `B3-002` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Read four remote [[AS5048A]] absolute encoders over [[SPI]] on 305 mm leads |
| Source | [[B3 SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]]; [[B3 SRC-305 AS5048AAS5048B magnetic rotary encoder datasheet\|SRC-305]] |
| Acceptance_criterion | 4 JST-GH 6p ports, per-port CS, ESD and series R; angle reads stable with motors running |
| Verification_method | Inspection + bench test |
| Status | PROPOSED |
