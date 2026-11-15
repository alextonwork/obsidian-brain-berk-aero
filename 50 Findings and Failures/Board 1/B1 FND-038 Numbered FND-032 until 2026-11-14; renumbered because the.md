---
aliases:
  - "B1 FND-038"
tags:
  - finding
  - b1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 1]]"
---

# B1 FND-038 Numbered FND-032 until 2026-11-14; renumbered because the

**Board:** [[Board 1]]  
**Record:** `FND-038` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Severity | should-fix (integration, not a PCB fault) |
| Audit item | - |
| Finding | (Numbered [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket\|FND-032]] until 2026-11-14; renumbered because the Board 1 thread used [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket\|FND-032]]..037 for its library cross-check in PR #12.) Airframe input received 2026-11-12 (mech eng numbers via bro, recorded by the [[Board 2 perception board\|Board 2]] thread under UNK-202): aluminium tube, 1/8 in wall, thermal lining; 2 in OD prototype (usable ID about 42.9 mm) then 4 in OD (usable ID about 93.7 mm). (a) RF: an aluminium tube blocks GPS (1575 MHz) and the LoRa link. Both Board 1 antennas are already off-board: the GPS active patch is on a u.FL cable (J_GPS1) and the LoRa antenna hangs off the [[RFM96W]] breakout, so no PCB change is needed, but both antennas must sit outside the tube or behind a non-metal window or nose section, with a sky view for GPS. (b) Fit: the 74 x 140 mm [[Board outline\|outline]] fits the 4 in tube only lengthwise, with the board plane no more than about 28 mm off the tube axis (chord of a 93.7 mm bore). It does not fit the 2 in prototype (74 mm board, 42.9 mm bore). [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]] already says the outline is provisional until the airframe is set |
| Source / rule | Board 2 airframe-fit check (UNK-202, board2/evidence/00_requirements/assumptions_and_unknowns.csv on branch claude/project-thread-287ypa); [[VTVL Avionics architecture and interface spec\|SRC-001]] ([[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]], [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]], [[B1 RF-001 Radio slot takes the Adafruit RFM96W breakout (3073) on 0.1\|RF-001]]); no library document covers airframe RF shielding |
| Requirements | [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final\|SYS-003]], [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]], [[B1 RF-001 Radio slot takes the Adafruit RFM96W breakout (3073) on 0.1\|RF-001]] |
| Change made | no board change. Airframe design must provide an RF-transparent antenna location and cable exits for the GPS u.FL lead and the LoRa antenna; [[Mounting holes\|mounting holes]] and component height against the tube wall are not checked yet (no airframe drawing). r37 remains valid for bench [[Bring-up procedure\|bring-up]] and for the 4 in vehicle; a board for the 2 in prototype would be a new, narrower layout |
| Evidence | geometry: 2*sqrt(46.85^2 - d^2) >= 74 gives d <= 28.7 mm |
| Evidence status | analysis only (airframe numbers not verified by the review thread) |
| Human acceptance | open: recorded by the review thread 2026-11-12; bro decided 2026-11-12 20:56 UTC (decision card in the review thread) to order r37 now for bench work, knowing it fits the 4 in tube and not the 2 in prototype. Antenna location, mounting holes and part height stay open until there is an airframe drawing |

## What this means
An aluminium tube is a Faraday cage for 1575 MHz GPS and the 433 MHz LoRa link, so both antennas must sit outside the metal or behind an RF window. Both are already off-board connectors ([[GPS antenna feed]], [[LoRa radio link]]), so this is a mechanical/harness item, not a PCB change.
