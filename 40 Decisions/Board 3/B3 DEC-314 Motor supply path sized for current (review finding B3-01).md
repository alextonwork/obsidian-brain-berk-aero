---
aliases:
  - "B3 DEC-314"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-314 Motor supply path sized for current (review finding B3-01)

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-314` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | Motor supply path sized for current (review finding B3-01). J1 to R1.1 is 1.0 mm on F.Cu (and the J1 pin 1 to pin 2 link on B.Cu, 1.0 mm). R1.2 enters the In2 VMOT plane through three 0.3 mm [[Via\|vias]] (one 0.6 mm stub, two 0.8 mm stubs); the DNP boost jumper R2.2 the same way (0.6/0.5 mm stubs, three vias). `gen/power_path.py` places it in `route.py finish`; `kicad/vtvl_board3.kicad_dru` rules fail [[DRC]] if the 5V_IN track into R1 drops below 1.0 mm or a F.Cu VMOT track at R1/R2 below 0.5 mm. The other 5V_IN branches from J1 (logic supply, < 0.3 A) stay 0.4 mm |
| Why | Worst case 1.1 A continuous to the motors, up to 1.82 A ([[Board 1]] [[TPS2557]] limit) into a fault. The old 0.2 mm, single-via plane entry was the weak point. ECSS gives about 0.975 mm as-designed width on 35 µm copper for 1 A at a 5 °C rise, so 1.0 mm at 1.1 A stays well inside the 10 °C limit; the via count spreads the current into the plane |
| Sources | [[ECSS-Q-ST-70-12C Design rules for PCBs\|SRC-006]] §13.6.2 a/b (track rise ≤ 10 °C shall, ≤ 5 °C should), Annex D.1.3 (1 A, 5 °C: 975 µm as-designed at 35 µm), Annex D.3 (CNES model about 10 % more conservative than [[Trace current capacity\|IPC-2152]]); [[B3 SRC-017 JLCPCB 4-layer stackup data\|SRC-017]] (outer copper 1 oz) |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
