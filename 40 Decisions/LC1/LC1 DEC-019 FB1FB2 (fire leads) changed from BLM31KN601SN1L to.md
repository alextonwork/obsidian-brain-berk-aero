---
aliases:
  - "LC1 DEC-019"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-019 FB1FB2 (fire leads) changed from BLM31KN601SN1L to

**Board:** [[LC1]]  
**Record:** `DEC-019` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | [[Ferrite bead\|FB1]]/FB2 (fire leads) changed from BLM31KN601SN1L to BLM31SN500SN1L, same [[Package types\|1206]] footprint |
| Why | The KN601 part is rated 2.9 A at 85 °C, below the 4.81 A [[eFuse]] limit ([[LC1 FND-019 FB1FB2 in the fire path were listed as BLM31KN601SN1L '6\|FND-019]]). The SN500 part is rated 12 A, 1.6 mΩ |
| Sources | [[Murata BLM31SN ferrite bead spec\|SRC-123]]; [[Murata BLM31KN ferrite bead spec\|SRC-124]]; [[TI TPS2663x eFuse datasheet\|SRC-102]] ILIM; [[Berk launch controller paper design\|SRC-101]] [[LCP D53 POWER switch is not in the fire path; Fig. 1 corrected. One\|D53]] |
| Status | PROPOSED |
