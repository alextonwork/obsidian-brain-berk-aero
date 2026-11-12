---
aliases:
  - "CV3 THR-004"
tags:
  - requirement
  - cv3
type: requirement
cssclasses:
  - bk-requirement
boards:
  - "[[Carrier v3]]"
---

# CV3 THR-004 Load-cell shield (5th wire) is not used as a signal return

**Board:** [[Carrier v3]]  
**Record:** `THR-004` in [00_requirements/requirements.csv](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/00_requirements/requirements.csv)

| Field | Value |
|---|---|
| Requirement | [[Load cell\|Load-cell]] shield (5th wire) is not used as a signal return; it terminates to the shield/chassis point, with a jumper option to GND |
| Source | [[CV3 LR-25 Signal returns should be isolated from harness shields by\|LR-25]], [[CV3 LR-26 Shields aren't circuit returns; pigtail shield terminations\|LR-26]] |
| Acceptance | SHIELD is its own net; jumper J20 selects; [[Continuity sense\|continuity test]] |
| Verification method | Inspection + test |
| Status | BASELINE (2026-11-12, review thread, delegated by bro) |
