---
aliases:
  - "B3B B3B-007"
tags:
  - requirement
  - b3b
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B B3B-007 Read four remote AS5048A absolute encoders over SPI on 305

**Board:** [[Board 3 rev B servo board]]  
**Record:** `B3B-007` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Read four remote [[AS5048A]] absolute encoders over [[SPI]] on 305 mm leads (unchanged from rev A B3-002) |
| Source | [[B3B SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]]; [[B3B SRC-305 AS5048AAS5048B magnetic rotary encoder datasheet\|SRC-305]] |
| Acceptance_criterion | 4 JST-GH 6p ports, per-port CS, ESD and series R ([[B3B DEC-306 carried from rev A unchanged) Four remote AS5048A encoders\|DEC-306]]) |
| Verification_method | Inspection + bench test |
| Status | BASELINED (2026-11-14, review thread, delegated by bro) |
