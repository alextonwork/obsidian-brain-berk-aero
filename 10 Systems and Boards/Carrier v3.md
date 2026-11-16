---
aliases:
  - "carrier v3"
  - "v3 carrier"
  - "the carrier"
  - "carrier board"
tags:
  - board
type: board
cssclasses:
  - bk-board
---

# Carrier v3

> [!abstract] What it is
> The analog re-layout of the [[Static test measurement box|static test box]] carrier (2026-11-08). 150 × 100 mm, **2 layers** (bro's pick), B.Cu kept as a near-solid [[Solid ground plane|ground plane]], [[ADS1220|ADS1220 #1]] moved next to the [[Load cell|load-cell]] terminal. Draft [[Gerber files|Gerbers]] r2 in `release_UNAPPROVED/`. **No gate closed, not ordered.**

![[carrier_v3_top.png]]
![[carrier_v3_bottom.png]]
![[carrier_v3_routing_plot.png]]

## Zones (left to right)
| [[Copper pour\|Zone]] | Contents |
|---|---|
| Digital x 50-118 | [[Teensy 4.1\|Teensy]], LEDs, LED header, [[SYNC link Board 1 to box\|SYNC]] [[Optocoupler\|opto]] block |
| Dividers x 117-135 | R1-R4, C6, C7 at the Teensy A0/A1 end |
| Power x 140-195 | J3 5 V in, D1, C1 (DNP), J5 battery, U1 [[LP2985]] |
| Analog 1 x 160-200 | ADS1220 #1, C8, J8 load cell, J4 AVDD select, J20 shield jumper |
| Analog 2 x 120-146 | ADS1220 #2, D2 clamp, R5 |
| [[Thermocouple]] row y 127 | 4 [[MAX31856]] |

## v2 → v3 in numbers
| Metric | v2 | v3 |
|---|---|---|
| Load-cell pair length | 106 / 102 mm, both layers, [[Via\|vias]] | **9.5 / 9.5 mm, F.Cu only, 0 vias** |
| Excitation AVDD_SEL | 109 mm, 0.47 mm from edge | 37.7 mm |
| B.Cu track (plane cuts) | 1569 mm | 214 mm |
| GND fill F / B | 0.81 / 0.76 | 0.53 / **0.89** |

## Why 2 layers and not 4
See [[CV3 DEC-01 2-layer board. B.Cu is kept as a continuous GND plane|DEC-01]] and [[4-layer carrier board]]. Nothing on the carrier is fast; the hard part is one low-level analog pair, and that is solved by [[Placement by noise and function|placement]] (9.5 mm), not by layer count.

## Every record for this board
### Requirements (23)
- [[CV3 ENV-001 Environment outdoor, inside a closed case in sun for = 30]]\n- [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented]]\n- [[CV3 IF-001 Keep Teensy USB, microSD and the Ethernet 6-pin header]]\n- [[CV3 IF-002 Field terminals (load cell, pressure, power) on one edge]]\n- [[CV3 MECH-001 Parts 5 g are staked (RTV) and the socketed Teensy is held]]\n- [[CV3 PRS-001 Pressure on Teensy ADC transducer - 7.5k15k - A0 with 10]]\n- [[CV3 PRS-002 Future pressure path on ADS1220 2 (CS 6, DRDY 8) with 1k]]\n- [[CV3 PWR-001 Power USB bank via Teensy USB (prototype) or J3 5V IN via]]\n- [[CV3 PWR-002 +5VA from VBAT (2S, 8.4 V max) through LP2985-5.0 (optional]]\n- [[CV3 PWR-003 AVDD select J4 ADS1220 1 AVDD + REFP + load-cell excitation]]\n- [[CV3 SYNC-001 Board 1 SYNC input J19 JST-GH 2-pin - PC817C - Teensy pin 7]]\n- [[CV3 SYS-001 The carrier interconnects a socketed Teensy 4.1, Olimex]]\n- [[CV3 SYS-002 Board outline = 160 x 100 mm (main design reserves 160 x]]\n- [[CV3 SYS-003 Four M3 corner holes for nylon standoffs on the 3 mm]]\n- [[CV3 SYS-004 Hand assembly by bro through-hole wherever a THT part]]\n- [[CV3 SYS-005 Do not damage the Teensy no Teensy pin sees more than 3.3 V]]\n- [[CV3 TEST-001 Test access labelled test points for GND (x3), 3V3, +5V]]\n- [[CV3 THR-001 Load cell on ADS1220 1 AIN1AIN2, gain 128, 1000 SPS]]\n- [[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+]]\n- [[CV3 THR-003 Zero-load noise on the PCB is no worse than on the]]\n- [[CV3 THR-004 Load-cell shield (5th wire) is not used as a signal return]]\n- [[CV3 TMP-001 4 x MAX31856 (Type K) on SPI0 (111213), CS 2345]]\n- [[CV3 TMP-002 Carrier heat sources do not bias the cold-junction sensors]]\n\n### Design decisions (18)
- [[CV3 DEC-01 2-layer board. B.Cu is kept as a continuous GND plane]]\n- [[CV3 DEC-02 B.Cu is used only for short crossings (a hop via, a few mm]]\n- [[CV3 DEC-03 One GND net, not split. Analog and digital are separated by]]\n- [[CV3 DEC-04 Load-cell shield gets its own net (SHIELD) on J8.5. Jumper]]\n- [[CV3 DEC-05 ADS1220 1 module moved next to J8 (load-cell terminal)]]\n- [[CV3 DEC-06 Thermocouple measurand is the hot junction. The carrier's]]\n- [[CV3 DEC-07 The pressure dividers (R1R2, R3R4, C6, C7) sit right at the]]\n- [[CV3 DEC-08 C1 (2200 uF) footprint kept, part not fitted (DNP)]]\n- [[CV3 DEC-09 Ten test points TP1-TP10 (GND x3, +3V3, +5V, +5VA, VBAT]]\n- [[CV3 DEC-10 Pads and vias sized to ECSS minimums 1.0 mm-hole pads]]\n- [[CV3 DEC-11 Zone fill thermal relief on through-hole pads only, solid]]\n- [[CV3 DEC-12 Stake (RTV dot) the Teensy and each module header row after]]\n- [[CV3 DEC-13 Fit C8 (10 nF 50 V C0G, 5 mm) across LC_SIG+- as the]]\n- [[CV3 DEC-14 Stock-driven BOM swaps, no PCB change U1 LP2985-50DBVR]]\n- [[CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation]]\n- [[CV3 DEV-02 ECSS 70-12C large pours hatched deviation]]\n- [[CV3 DEV-03 GSFC-STD-8001A procurement QA (coupons, IPC-6012 Class 33A)]]\n- [[CV3 DEV-04 ECSS 70-12C 5 mm conveyor border deviation]]\n\n### Findings and failures (18)
- [[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the]]\n- [[CV3 FND-02 Excitationreference AVDD_SEL is 109 mm long, 69 mm of it on]]\n- [[CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND]]\n- [[CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5]]\n- [[CV3 FND-05 26 vias are 0.6 mm pad 0.3 mm drill (+0.3); LR-06 asks for]]\n- [[CV3 FND-06 All 2.54 mm socketheader pads are 1.7 mm on a 1.0 mm hole]]\n- [[CV3 FND-07 Two starved thermal reliefs (J6.8, U1.2) were accepted in]]\n- [[CV3 FND-08 No test points]]\n- [[CV3 FND-09 C1 (2200 uF hold-up, footprint only) sits on +5V, which is]]\n- [[CV3 FND-10 Capacitor voltage ratings and dielectrics are not in the]]\n- [[CV3 FND-11 Teensy sockets and screw terminals have no stakinghold-down]]\n- [[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985]]\n- [[CV3 FND-13 found by KiCad DRC on v3) 7 starved thermal reliefs on]]\n- [[CV3 FND-14 found by KiCad DRC on v3) 14 silk overlaps, 6 silk over]]\n- [[CV3 FND-15 JLC DFM on r1 gerbers, run by bro 2026-11-08) 0]]\n- [[CV3 FND-16 found on v1 bring-up 2026-11-10) J4, J12, J13 are 3-pin]]\n- [[CV3 FND-17 library review 2026-11-14) Load-cell inputs LC_SIG+- have]]\n- [[CV3 FND-18 library review 2026-11-14) Thermocouple probe type is not]]\n\n### Unknowns (11)
- [[CV3 UNK-001 Operating environment (temperature range, time in sun]]\n- [[CV3 UNK-002 Breadboard zero-load noise baseline for THR-003]]\n- [[CV3 UNK-003 Part datasheets (pin maps, limits)]]\n- [[CV3 UNK-004 Olimex BB-ADS1220 header geometry (2 x 8, 0.6 in apart) and]]\n- [[CV3 UNK-005 Pressure transducer model, range, wire colours]]\n- [[CV3 UNK-006 ADS1220 with AVDD = 5 V and DVDD = 3.3 V (ADS 2, and 1 when]]\n- [[CV3 UNK-007 Derating limits]]\n- [[CV3 UNK-008 Tray as chassis is the 3 mm aluminium tray bonded to]]\n- [[CV3 UNK-009 Teensy 4.1 mass and whether sockets hold it under stand]]\n- [[CV3 UNK-010 M3 screw head standoff diameter]]\n- [[CV3 UNK-011 JLC price for 2-layer vs 4-layer at 150 x 100]]\n\n### Verification (15)
- [[CV3 VER-01 v3 netlist covers every v2 function (netlist diff)]]\n- [[CV3 VER-02 Outline 150 x 100, 4 corner holes, keepouts LR-03LR-04]]\n- [[CV3 VER-03 LC_SIG+- length, layers, vias, over-plane fraction]]\n- [[CV3 VER-04 KiCad DRC with schematic parity, ISO netclass rule]]\n- [[CV3 VER-05 KiCad ERC]]\n- [[CV3 VER-06 Derating table]]\n- [[CV3 VER-07 Bench AVDD_SEL = 3.30 V (J4 1-2) and 5.0 V (J4 2-3) at TP8]]\n- [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline]]\n- [[CV3 VER-09 Bench 4 TC read with 0 faults; 4 cold-junction temps within]]\n- [[CV3 VER-10 Bench A0 voltage at 03060 psi vs gauge; A1 = 5 V rail 3]]\n- [[CV3 VER-11 Integration tests 1-8 (box-vtvl-integration.md), incl]]\n- [[CV3 VER-12 Every test point probes the right rail (meter, power on)]]\n- [[CV3 VER-13 Continuity J8.5 to J20.2; J20.3 to H3 barrel; J20.1 to GND]]\n- [[CV3 VER-14 Fit check in the case with the printed layout; staking]]\n- [[CV3 VER-15 Stand watch the thrust zero at 1 kSPS while the igniter]]

## Related
- [[Static test measurement box]]
- [[Carrier v2]]
- [[Analog and digital zoning]]
