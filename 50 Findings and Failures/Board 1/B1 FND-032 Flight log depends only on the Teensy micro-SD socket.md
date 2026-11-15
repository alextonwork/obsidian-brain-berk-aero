---
aliases:
  - "B1 FND-032"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-032 Flight log depends only on the Teensy micro-SD socket

**Board:** [[Board 1]]  
**Record:** `FND-032` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should (robustness) |
| Audit item | - |
| Finding | Flight log depends only on the [[Teensy 4.1\|Teensy]] micro-SD socket, which can lose contact or stall under motor vibration (lesson in SRC-033 C1 transcripts) |
| Source / rule | SRC-033 sec. C1 (flight computers); SRC-034 (QSPI memory expansion); [[NASA SpaceCube life cycle analysis (physics of failure)\|SRC-012]] |
| Requirements | [[B1 ENV-001 Operating environment (temperature, vibration, shock\|ENV-001]] |
| Change made | no Board 1 change proposed: solder a [[SPI]]/QSPI NOR flash (W25Q128JV, SOIC-8 208 mil) on the larger Teensy-bottom QSPI [[Pad size\|pads]] and log to it in flight, copy to SD after landing. [[Clearance]]: tallest Board 1 parts under A1 are J_USB1 (~3.2 mm) and [[XAL4020-102\|L_BOOST1]] (2.1 mm); with standard 8.5 mm female headers the Teensy underside sits >=8.5 mm up (plus the ~2.5 mm spacer of standard male pins, so ~11 mm), leaving >=3 mm after a ~2.2 mm SOIC. Low-profile sockets would not fit. Also check with a USB-C cable plugged into J_USB1 (plug overmold is taller than the receptacle). Alternative with no part: LittleFS_Program on the Teensy's own 8 MB flash; confirm its write/erase blocking behaviour before relying on it in flight. LCSC C97521 (W25Q128JVSIQ) out of stock 2026-11-14 |
| Evidence | LCSC C97521 page 2026-11-14; POS file A1 + part heights (datasheets) |
| Evidence status | analysis-supported; socket height not measured |
| Human acceptance | accepted, no board change (2026-11-14, review thread, delegated by bro); NOR flash optional (bro purchase); clearance check before soldering stays OPEN; firmware item B1-FW-09 |

## What this means
Vibration can unseat or stall a micro-SD card mid-flight, so the robust pattern is to log to soldered memory in flight and copy to SD after landing (firmware item B1-FW-09). The optional W25Q128JV only fits under the Teensy with standard 8.5 mm headers, not low-profile sockets.
