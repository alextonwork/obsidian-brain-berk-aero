---
aliases:
  - "LC1 DEC-006"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-006 Display (Adafruit 4694 Sharp 2.7 in) and Ethernet (WIZ850io

**Board:** [[LC1]]  
**Record:** `DEC-006` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Display ([[Memory LCD\|Adafruit 4694]] Sharp 2.7 in) and [[Ethernet]] ([[LC1 UDP link\|WIZ850io]] W5500) are cabled modules on JST-XH headers J13 and J14, not parts on the board |
| Why | Both are proven modules. The PCB stays 4-layer standard with no RJ45 magnetics on it |
| Sources | [[WIZnet WIZ850io docs\|SRC-115]]; [[Adafruit 4694 Sharp memory display\|SRC-116]]; [[Berk launch controller paper design\|SRC-101]] [[LCP D10 Sharp reflective memory LCD with no backlight\|D10]] |
| Status | PROPOSED |
