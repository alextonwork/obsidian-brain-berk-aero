---
aliases:
  - "B2B DEC-259"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-259 The battery path is laid by hand before autorouting

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-259` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | The battery path is laid by hand before [[Autorouter blind spots\|autorouting]] (`gen/route.py power_trunks`): 3.0 mm F.Cu, no [[Via\|vias]], 1.3 mm bars joining the SOIC source and drain pins, a BAT [[Netclass\|net class]] (0.5 mm track, 0.25 mm clearance) for the small-signal battery nets. In1 stays an unbroken [[Solid ground plane\|ground plane]] under it |
| Why | Rev A's review found a 122 mOhm autorouted supply path. Here the whole path is on one layer, so path resistance does not depend on via count. CI `trace_check` checks it at the 5 A fuse rating (`02_design/trace_rules.json`): 3.0 mm of [[Copper weight\|1 oz copper]] carries 5.3 A at a 10 C rise; the first 2.0 mm version did not ([[B2B FND-258 trace_check on the first route the 2.0 mm battery trunk\|FND-258]]). Loss at 5 A is about 0.9 W spread over Q2, R30, Q3 and the copper |
| Sources | [[B2B SRC-250 Board 2 rev A design decisions DEC-201..223, findings, CI\|SRC-250]], [[B2B SRC-017 JLCPCB 4-layer stackup data\|SRC-017]], [[JPL PD-ED-1226 Thermal design practices\|SRC-009]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
