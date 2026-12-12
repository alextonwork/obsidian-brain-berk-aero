---
aliases:
  - "B2B DEC-261"
tags:
  - decision
  - b2b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 2 rev B perception board]]"
---

# B2B DEC-261 Camera one global-shutter MIPI CSI camera with a fixed M12

**Board:** [[Board 2 rev B perception board]]  
**Record:** `DEC-261` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Camera: one global-shutter MIPI CSI camera with a fixed M12 lens on the computer's CSI port (shortlist: e-con e-CAM56_CUONX, IMX568, 79 fps). No mechanical zoom. This board gives the camera an optional hardware trigger and reads back its strobe (J10) |
| Why | A zoom lens changes the focal length the vision model and the range-to-pixel maths were calibrated for, adds a motor, a moving mass and a failure mode during descent, and a locked zoom is a fixed lens with extra parts. A fixed lens chosen for the landing field of view does the job. The trigger lets the MCU stamp each frame against [[SYNC link Board 1 to box\|SYNC]] so image time and [[TF-Luna\|lidar]] time agree. Camera choice is not final: the friend training the model should agree the sensor and lens ([[B2B UNK-259 Final camera, lens and thermal core; CSI driver for the\|UNK-259]]) |
| Sources | [[B2B SRC-261 5 MP Sony IMX568 global-shutter MIPI CSI-2 camera for\|SRC-261]], [[B2B SRC-251 Rev B goals and delegation (project thread messages)\|SRC-251]] |
| Status | ACCEPTED 2026-11-30 (review thread, delegated by bro) |
