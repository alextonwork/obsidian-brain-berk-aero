---
aliases:
  - "B2B FND-252"
tags:
  - finding
  - b2b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B FND-252 INA180 common-mode absolute maximum is 26 V; the SMAJ18A

**Board:** [[Board 2 rev B perception board]]  
**Record:** `FND-252` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Date | 2026-11-29 |
| Finding | INA180 [[Common-mode voltage\|common-mode]] absolute maximum is 26 V; the SMAJ18A [[TVS diode\|TVS]] can clamp as high as 29.2 V at its full 13.7 A pulse. The margin relies on the transient current being small (100 nF ahead of the switch, [[B2B DEC-255 D7 SMAJ18A and the only capacitance ahead of the switch\|DEC-255]]/257) |
| Severity | medium |
| Disposition | Proposed: scope VBAT_P during pack hot-plug at first power-up; if a peak over 24 V is seen, change U5 to a 40 V class current-sense amplifier before flight. 10 Ohm input resistors limit fault current into U5 |
| Status | OPEN: review R3, bench item with a pre-agreed fix (scope VBAT_P over 10+ hot-plugs, pass under 26 V; else D7 to SMAJ17A or SMA6J17A and 4S LiPo only) |
