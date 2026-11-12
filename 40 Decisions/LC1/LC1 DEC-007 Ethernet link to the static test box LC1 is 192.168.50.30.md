---
aliases:
  - "LC1 DEC-007"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-007 Ethernet link to the static test box LC1 is 192.168.50.30

**Board:** [[LC1]]  
**Record:** `DEC-007` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Ethernet]] link to the [[Static test measurement box\|static test box]]: LC1 is 192.168.50.30. It listens for the box's thrust/pressure broadcast on [[LC1 UDP link\|UDP]] 9000 and sends a log-only FIRE event to the box on UDP 9001. LC1 acts on nothing it receives |
| Why | Live thrust on the knob display (bro). The box can never command a fire |
| Sources | [[LC1 UDP packet spec\|SRC-119]]; [[NASA-HDBK-4001A Electrical grounding architecture\|SRC-008]] ([[Galvanic isolation\|isolation]]: Ethernet magnetics are the only link) |
| Status | PROPOSED |
