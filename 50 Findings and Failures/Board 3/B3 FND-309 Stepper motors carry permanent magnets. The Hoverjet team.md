---
aliases:
  - "B3 FND-309"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-309 Stepper motors carry permanent magnets. The Hoverjet team

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-309` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | check |
| Finding | Stepper motors carry permanent magnets. The Hoverjet team found a motor's field corrupted their [[Magnetometer\|compass]]. The [[AS5048A]] encoders are magnetic too |
| Source | [[B3 SRC-314 Hoverjet project page (jet-vane VTOL)\|SRC-314]] |
| Req_ids | [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]] |
| Current implementation | Motors and encoders are remote from Board 3 (harness), so the board itself is fine |
| Action to close | Mechanical layout: keep the steppers away from [[Board 1]]'s magnetometer, and put each AS5048A magnet where the motor's field is small; check magnetometer readings with the motors energised on the bench |
| Status | OPEN |
