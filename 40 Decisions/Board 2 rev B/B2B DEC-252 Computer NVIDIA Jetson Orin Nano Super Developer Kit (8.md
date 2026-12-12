---
aliases:
  - "B2B DEC-252"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-252 Computer NVIDIA Jetson Orin Nano Super Developer Kit (8

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-252` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Computer: NVIDIA Jetson Orin Nano Super Developer Kit (8 GB). Alternatives looked at and not chosen: Orin NX on a Connect Tech Hadron carrier; any carrier fed from 9-19 V works with this board without change |
| Why | The kit is $399 with module, carrier, cooler and two CSI ports. The Hadron carrier alone is $394 before the module. The kit takes 9-20 V, which a 4S pack covers directly. It is 100 x 79 x 21 mm, so it mounts lengthwise in the 94 mm tube. Orin NX adds compute that hazard detection on one 5 MP camera is not known to need; the PCB does not care which is fitted. The friend who trains the model should confirm the Nano is enough before it is bought |
| Sources | [[B2B SRC-252 Jetson Orin Nano Developer Kit Carrier Board Specification\|SRC-252]], [[B2B SRC-253 NVIDIA Jetson Orin Nano Super Developer Kit product page\|SRC-253]], [[B2B SRC-254 Hadron carrier for Jetson Orin NX Orin Nano\|SRC-254]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
