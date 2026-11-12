---
aliases:
  - "B1 PWR-004"
tags:
  - requirement
  - b1
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Board 1]]"
---

# B1 PWR-004 Each J_PWR port sits behind a current-limited load switch

**Board:** [[Board 1]]  
**Record:** `PWR-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | Each J_PWR port sits behind a [[Current limiting\|current-limited]] [[Load switch\|load switch]] that Board 1 can enable, disable and read back; a short on one board must not brown out Board 1 |
| Source | SPEC: J_PWR |
| Acceptance | Shorting one port keeps 5V_SYS above TBD V and asserts LSW_FLT_N |
| Verification method | Test |
| Status | APPROVED (bro 2026-11-08) |
