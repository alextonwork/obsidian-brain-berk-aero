---
aliases:
  - "B2B DEC-262"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-262 Thermal IR FLIR Lepton 3.5 on a PureThermal USB board

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-262` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Thermal IR: FLIR Lepton 3.5 on a PureThermal USB board, plugged into the computer. Window: flat, not domed. Sapphire (or plain glass) for the visible camera only; the thermal [[Prepreg and core\|core]] looks through its own germanium window or an open hole |
| Why | Sapphire passes about 0.17-5.5 um and is opaque at the Lepton's 8-14 um, so a sapphire nose window would blind the thermal camera. A curved window acts as a lens and shifts focus; a flat one does not. USB keeps a second high-speed interface off this PCB. Window size, seal and position are a mechanical item for Hunter (HUNTER_MOUNTING.md) |
| Sources | [[B2B SRC-262 PureThermal Mini Pro JST-SR with FLIR Lepton 3.5\|SRC-262]], [[B2B SRC-263 Selecting Infrared Window Materials for SWIR, MWIR and LWIR\|SRC-263]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
