---
aliases:
  - "LC1 DEC-022"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of

**Board:** [[LC1]]  
**Record:** `DEC-022` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Capacitor [[Derating\|voltage derating]]: every ceramic runs at 50 % of rating or less. Pack-side nets (up to 8.4 V) use 25 V parts, the ~5 V REGN node 16 V, 3.3 V nets 10 V; small 100n/10n/47n parts are 50 V [[X7R and X5R dielectrics\|X7R]]. Written into each capacitor's spec in [[Board generator pipeline\|design.py]] and [[BOM\|bom.csv]] |
| Why | NASA-STD-8739.10 requires a derating rule for every part type. Most capacitor lines had no voltage on them |
| Sources | [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] sec 5.3.1.1 to 5.3.1.2; [[Teverovsky Cracking problems in low-voltage chip ceramic capacitors\|SRC-024]] (avoid maximum-CV parts) |
| Status | PROPOSED |
