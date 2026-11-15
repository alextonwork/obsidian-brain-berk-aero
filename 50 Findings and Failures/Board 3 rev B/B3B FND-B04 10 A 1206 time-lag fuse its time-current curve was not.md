---
aliases:
  - "B3B FND-B04"
tags:
  - finding
  - b3b
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B FND-B04 10 A 1206 time-lag fuse its time-current curve was not

**Board:** [[Board 3 rev B servo board]]  
**Record:** `FND-B04` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | 10 A [[Package types\|1206]] time-lag fuse: its time-current curve was not read, so how long it carries 12 A (both rails at the [[Current limiting\|current limit]], empty pack) is unknown |
| Source | [[B3B SRC-320 Battery input parts Amass XT30UPB-M vertical PCB plug; OTW\|SRC-320]] |
| Req_ids | [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a\|B3B-004]] |
| Current implementation | Hongda 1206T 10A32V |
| Action to close | Read the Hongda curve; firmware also limits a stall (ISERVO_ADC > 8 A for > 0.5 s -> drop DRV_EN_MCU) |
| Status | OPEN; does not block a gate (2026-11-14, review thread, delegated by bro) |
