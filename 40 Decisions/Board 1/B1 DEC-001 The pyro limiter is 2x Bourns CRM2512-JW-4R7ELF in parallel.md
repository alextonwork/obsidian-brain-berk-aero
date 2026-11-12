---
aliases:
  - "B1 DEC-001"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel

**Board:** [[Board 1]]  
**Record:** `DEC-001` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The [[Pyro current limiting resistor\|pyro limiter]] is 2× Bourns CRM2512-JW-4R7ELF in parallel per channel (2.35 Ω). This replaces the spec's single 2.2 Ω 3 W part. |
| Why | A single 2.2 Ω part has about 12 % pulse margin (CRM2512) or fails outright (CRCW-HP) at 34 W for 50 ms. The parallel pair takes 16.8 W each, about 2.3× margin. |
| Sources | [[Bourns CRM2512 datasheet\|SRC-018]] |
| Requirements | [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a\|PYRO-002]], [[B1 PYRO-003 Pyro fire pulse 50 ms\|PYRO-003]] |
| Status | AI-proposed. **The spec ([[VTVL Avionics architecture and interface spec\|SRC-001]]) still says 2.2 Ω and needs updating.** |
