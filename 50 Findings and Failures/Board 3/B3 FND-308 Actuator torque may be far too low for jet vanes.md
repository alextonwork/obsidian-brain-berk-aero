---
aliases:
  - "B3 FND-308"
tags:
  - finding
  - b3
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 FND-308 Actuator torque may be far too low for jet vanes

**Board:** [[Board 3 gimbal board]]  
**Record:** `FND-308` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | risk |
| Finding | Actuator torque may be far too low for jet vanes. [[GW12T-10BY stepper\|GW12T-10BY]] output is about 0.5 kgf.cm = 0.05 N m holding ([[B3 UNK-303 Gimbal load torque vs motor pull-out torque\|UNK-303]]). The MIT 4-vane jet-vane rig on a 54 mm I-class motor had 0.68 N m holding at each vane and still had to stay under about 12 deg AoA. Our vehicle uses a 4 in airframe and likely a larger motor, so hinge moments may be higher still. If the vanes are similar, the motor is short by roughly 10x or more |
| Source | [[B3 SRC-313 Thrust Vectoring of Small-scale Solid Rocket Motors Using\|SRC-313]] Sec. III.B, IV.B; [[B3 SRC-303 10 mm mini step worm gear motor NFP-GW12T-10BY product data\|SRC-303]] |
| Req_ids | [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)\|B3-001]] |
| Current implementation | 4x GW12T-10BY micro worm steppers on [[TMC2300]] (max about 1.2 A peak, 2-11 V); 5 V from [[Board 1]] at 1.19 A budget |
| Action to close | Mechanical (Hunter/David): size the vane and estimate hinge moment for the real motor; bench test [[B3 UNK-303 Gimbal load torque vs motor pull-out torque\|UNK-303]] early. If >0.05 N m is needed: change actuator first (e.g. bigger geared stepper or servo), then Board 3 drivers and the 5 V [[Power budget\|power budget]] (Board 1 J_PWR2) must be re-done. No board change until the actuator is chosen |
| Status | OPEN |
