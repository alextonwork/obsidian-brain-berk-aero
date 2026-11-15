---
aliases:
  - "B3B UNK-B02"
tags:
  - unknown
  - b3b
type: unknown
cssclasses:
  - bk-unknown
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B UNK-B02 Servo battery

**Board:** [[Board 3 rev B servo board]]  
**Record:** `UNK-B02` in [00_requirements/assumptions_and_unknowns.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/00_requirements/assumptions_and_unknowns.csv)

| Field | Value |
|---|---|
| Item | Servo battery |
| Current value / assumption | Assumed 2S LiPo (6.6-8.4 V, [[LiHV cell\|LiHV]] 8.7 V), >= 1000 mAh, >= 20C, [[Arming plug\|XT30]] lead |
| Why it matters | 3S would conduct the SMBJ10A and exceed the buck's 16 V operating range at full charge plus transient |
| Owner | bro |
| Resolution plan | Confirm 2S only; label the airframe harness |
| Status | OPEN |
