---
aliases:
  - "VTVL Board 1"
  - "flight computer"
  - "Board 1 r36"
  - "Board 1 r37"
tags:
  - board
type: board
cssclasses:
  - bk-board
---

# Board 1

> [!abstract] What it is
> The [[VTVL avionics system|VTVL]] flight computer, "Board 1". 74 × 140 mm, 4 layers, about 195 parts, revision **r36** (REV-B). [[Teensy 4.1]] in sockets; [[IMU|BMI088]] IMU, ADXL375 high-g accel, [[Barometer|BMP581]] baro, [[Magnetometer|MMC5983MA]] magnetometer, [[GPS antenna feed|MAX-M10S]] GPS, [[RFM96W]] [[LoRa radio link|433 MHz]] radio, two [[Pyro channel|pyro channels]], [[BQ25622]] charger, TPS61088 5 V boost, [[TLV62569]] 3.3 V buck, two [[TPS2557]] [[Load switch|load switches]], [[CAN bus|TJA1051T/3]] CAN.

![[board1_r36_top.png]]
![[board1_r36_bottom.png]]

## Block diagram
```mermaid
flowchart LR
  USB[USB-C charge only] --> CHG[BQ25622 charger]
  BAT[1S LiHV 680 mAh] <--> CHG
  CHG -->|VSYS 3.3-4.35 V| BOOST[TPS61088 boost 5.0 V 3.1 A]
  CHG --> BUCK[TLV62569 3.3 V buck]
  BOOST -->|5V_SYS| LSW1[TPS2557 port B2] --> JP1[J_PWR1]
  BOOST --> LSW2[TPS2557 port B3] --> JP2[J_PWR2]
  BOOST --> TEENSY[Teensy 4.1 VIN]
  BUCK -->|3V3_D| GPS[MAX-M10S] & RAD[RFM96W]
  BUCK -->|ferrite 3V3_A| SENS[BMI088, ADXL375, BMP581, MMC5983MA]
  TEENSY -->|SPI| SENS
  TEENSY -->|CAN3| CAN[TJA1051T/3] --> JSIG[J_SIG1/2]
  P3S[3S pyro pack XT30] --> ARM[Arm plug] --> PY[2 pyro channels AO3400A x2 + 2x CRM2512 4.7R]
  TEENSY -->|pin 3 SYNC| JBOX[J_BOX1 to box opto]
```

## Layout, top to bottom
Top edge: CAN/power ports and load switches → left edge [[SYNC link Board 1 to box|J_BOX1]] → radio → sensors in the quiet middle → GPS at the right edge → pyro block middle-right → power converters at the bottom → Teensy lower-left. See [[Board 1 layout walkthrough]] and [[Placement by noise and function]].

![[board1_in1_gnd_plane.png]]
*In1: one unbroken GND plane, nothing routed on it ([[Solid ground plane]]).*

## How the board evolved
```mermaid
timeline
  2026-11-04 : rev A routed (Freerouting + scripts), DRC clean
  2026-11-07 : audit finds 6 must-fix items : REV-B power, pyro, GPS rework
  2026-11-08 : CHG-001 teardrops : CHG-003 cap ratings : CHG-004 PMID loop : CHG-005..007 KiCad 10 fixes and DFM cleanup (r35)
  2026-11-10 : r36 CHG-008 off-board holes + sensor no-go areas : CHG-009 silk labels
```
- **Why was there a rework at all?** The autorouter treated power nets like signals ([[Autorouter blind spots]]). [[DRC]] passed, but the boost [[Hot loop|hot loop]] was 9 mm long and 5 A ran on 0.5 mm traces ([[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces|FND-001]]).
  - **Why did DRC not catch it?** DRC checks legality ([[Clearance|clearances]], connections), not quality. See [[DRC passes is not the same as good]].
    - **Why does that matter for every board?** Every board since was checked against its datasheet layout section, not just DRC.

## Status (as of 2026-12-12)
**r37** was ordered and built by JLC (assembled). r35 and r36 must not be ordered (r35: holes outside the [[Board outline|outline]], [[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1|FND-024]]). Pyro stays unpopulated or on 1 Ω [[Dummy load|dummy loads]] until an independent human reviewer checks the failure behaviour ([[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has|FND-016]]).

### First bench bring-up, 2026-12-06
Executed by bro on the first JLC-assembled board, bench supply 4.20 V into J_BATT1, no battery (record `05_verification/bench_bringup_2026-12-06.md` on branch claude/board1-bringup-2026-12-06, PR still open).
- No shorts on J_BATT1 +, 5V_SYS or 3V3.
- 0.35 A with Teensy and radio removed; 0.45-0.47 A with Teensy 4.1 + RFM96W fitted. 5 V and 3.3 V present (exact values not recorded).
- Sensor ID check: BMI088 accel and gyro, ADXL375, BMP581, MMC5983MA and the GPS NMEA stream all PASS, 0 failures.
- **Open, not verified:** the 0.35 A idle current is higher than expected (suspected [[TPS61088]] forced-PWM at no load, not measured); rail voltages and ripple not recorded; radio, SD, buzzer, CAN, charger (4.35 V [[LiHV cell|LiHV]]), GPS fix, SYNC, load switches and pyro not tested yet. J_BATT1 has temporary pins: replace them with a fused pigtail before any cell ([[B1 FND-035 No reverse-polarity protection and no fuse on LIHV_BAT_POS|FND-035]]).

### Next board (started 2026-12-12)
Bro approved a new, separate flight computer for a 3 in rocket (narrow rectangle on a sled, about 60 mm wide). r37 stays unchanged for the 4 in airframe. Sourcing rule for all new boards (bro, 2026-12-12): JLC assembles as much as possible, only true through-hole parts are hand-soldered, DigiKey/Mouser parts kept to a minimum, and if JLC lacks a part, ask them to substitute an equivalent instead of skipping it (on r37 they skipped about 10 resistors). No design files exist for it yet.

Order spec: 4 layers, 1.6 mm, [[JLC04161H-7628 stackup|JLC04161H-7628]], 1 oz / 1 oz, [[ENIG]], [[Tented via|tented vias]], stencil.

## Every record for this board
### Requirements (24)
- [[B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1]]\n- [[B1 CAN-002 J_SIG pinout 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N, 6]]\n- [[B1 ENV-001 Operating environment (temperature, vibration, shock]]\n- [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V]]\n- [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout]]\n- [[B1 PWR-001 Battery 1S LiHV 680 mAh BETAFPV Lava II on BT2.0 pigtail]]\n- [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell]]\n- [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated]]\n- [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch]]\n- [[B1 PWR-005 3V3 buck feeds sensors, GPS and radio only; Teensy 3.3 V]]\n- [[B1 PWR-006 J_PWR pinout pins 1,2 = 5V_SYS, 3,4 = GND (Micro-Fit 3.0]]\n- [[B1 PYRO-001 Two pyro channels powered from a separate 3S HV pack via]]\n- [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a]]\n- [[B1 PYRO-003 Pyro fire pulse 50 ms]]\n- [[B1 PYRO-004 FET self-test 330k pull-up from PYRO_ARMED_12V to FET]]\n- [[B1 PYRO-005 TVS with 14 V standoff on PYRO_BATT_RAW_12V]]\n- [[B1 PYRO-006 Pyro return must never be tied to the static-test box ground]]\n- [[B1 RF-001 Radio slot takes the Adafruit RFM96W breakout (3073) on 0.1]]\n- [[B1 RF-002 Radio runs FSK, compatible with the LilyGO SX1278 ground]]\n- [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581]]\n- [[B1 SENS-002 Barometer range 300-1250 hPa is sufficient for the testbed]]\n- [[B1 SYS-001 Board 1 provides power, radio telemetry, GPS, navigation]]\n- [[B1 SYS-002 Pyro control stays on Board 1 and is never reachable over]]\n- [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final]]\n\n### Design decisions (13)
- [[B1 DEC-001 The pyro limiter is 2x Bourns CRM2512-JW-4R7ELF in parallel]]\n- [[B1 DEC-002 CAN transceiver is TJA1051T3 instead of TCAN1042V]]\n- [[B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =]]\n- [[B1 DEC-004 Stackup is JLC04161H-7628 with 1 oz inner copper (bro]]\n- [[B1 DEC-005 Teardrops are generated by a script as KiCad teardrop]]\n- [[B1 DEC-006 Charger switch node moves to In2, so the PMID cap GND can]]\n- [[B1 DEC-007 No copper, vias or mask on F.Cu under the BMI088 and BMP581]]\n- [[B1 DEC-008 Magnetometer stays where it is; its DC error from board]]\n- [[B1 DEC-009 Wire strain-relief holes at the pyro battery and arm pads]]\n- [[B1 DEC-010 Order REV-B r37 now as a bench, firmware and static-test]]\n- [[B1 DEC-011 L_BOOST1 and L1 buy Coilcraft XGL4020-102MEC instead of]]\n- [[B1 DEC-012 Stock-driven buy changes for the r37 order (stock]]\n- [[B1 DEC-013 JLC cart for REV-B r37 (2026-11-16; Gerbers unchanged)]]\n\n### Findings and failures (38)
- [[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces]]\n- [[B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports]]\n- [[B1 FND-003 Charger no VBUS cap; SW as thin traces across layers]]\n- [[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A]]\n- [[B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag]]\n- [[B1 FND-006 Pyro limiter had no real part; single 2.2R parts]]\n- [[B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm]]\n- [[B1 FND-008 Load switch IN had no 100 nF]]\n- [[B1 FND-009 Pyro low side thin copper, no Schottkys]]\n- [[B1 FND-010 No teardrops]]\n- [[B1 FND-011 U8 CE via ring overlapped its pin]]\n- [[B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer]]\n- [[B1 FND-013 Most capacitors have no voltage ratingdielectric; derating]]\n- [[B1 FND-014 Boost FB divider 8 mm from FB pin (10.5 mm trace), 2.7 mm]]\n- [[B1 FND-015 Teensy and radio in friction sockets will walk out under]]\n- [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has]]\n- [[B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass]]\n- [[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm]]\n- [[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7]]\n- [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50]]\n- [[B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL]]\n- [[B1 FND-022 Assembly can crack MLCCs (board flex, thermal shock) and]]\n- [[B1 FND-023 CAF risk on 7628 glass between closely spaced vias at]]\n- [[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1]]\n- [[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track]]\n- [[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the]]\n- [[B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board]]\n- [[B1 FND-028 BQ25622 BAT pin leaves through a 0.2 mm x 1.3 mm neck that]]\n- [[B1 FND-029 Board had no board-level silkscreen text no battery or pyro]]\n- [[B1 FND-030 Three use notes that were not written down (1) do not plug]]\n- [[B1 FND-031 JLC DFM report on r36 (bro upload 2026-11-10 1239) Danger]]\n- [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket]]\n- [[B1 FND-033 No status LED on Board 1; only the Teensy pin 13 LED plus]]\n- [[B1 FND-034 No power switch on the logic supply]]\n- [[B1 FND-035 No reverse-polarity protection and no fuse on LIHV_BAT_POS]]\n- [[B1 FND-036 Radio supply noise from the boost (lesson in SRC-033 C1)]]\n- [[B1 FND-037 Pyro lessons in SRC-033 (C1C3) two-stage arm+fire, gate]]\n- [[B1 FND-038 Numbered FND-032 until 2026-11-14; renumbered because the]]\n\n### Changes (11)
- [[B1 CHG-001 Teardrops]]\n- [[B1 CHG-002 U8 CE via moved]]\n- [[B1 CHG-003 Capacitor voltage ratings]]\n- [[B1 CHG-004 Charger PMID loop]]\n- [[B1 CHG-005 KiCad 10 DRC fixes]]\n- [[B1 CHG-006 JLC DFM cleanup]]\n- [[B1 CHG-007 KiCad 10 schematic-parity sync]]\n- [[B1 CHG-008 Off-board holes and sensor no-go areas]]\n- [[B1 CHG-009 Silkscreen labels]]\n- [[B1 CHG-010 Berk Aero logo on silkscreen]]\n- [[B1 REV-B]]\n\n### Unknowns (11)
- [[B1 UNK-001 Flighttest environment vibration, shock, temperature range]]\n- [[B1 UNK-002 Board 23 real 5 V current]]\n- [[B1 UNK-003 PCB stackup at the fab]]\n- [[B1 UNK-004 E-match all-fire current and time]]\n- [[B1 UNK-005 CRM2512-JW-4R7ELF live stock and price]]\n- [[B1 UNK-006 Capacitor voltage ratings and dielectrics]]\n- [[B1 UNK-007 Derating limits to apply]]\n- [[B1 UNK-008 Mission altitude]]\n- [[B1 UNK-009 Who is the experienced reviewer for the pyrorecovery]]\n- [[B1 UNK-010 KiCad 10 shows the scripted teardrops]]\n- [[B1 UNK-011 Inner copper weight at the fab]]\n\n### Verification (12)
- [[B1 VER-CAN-001 check of CAN-001 CAN mid-bus, no termination]]\n- [[B1 VER-ENV-001 check of ENV-001 environment]]\n- [[B1 VER-GPS-001 check of GPS-001 GPS + active antenna]]\n- [[B1 VER-MECH-001 check of MECH-001 4x M3 holes]]\n- [[B1 VER-PWR-002 check of PWR-002 4.35 V LiHV termination]]\n- [[B1 VER-PWR-003 check of PWR-003 5V_SYS 3.13 A peak]]\n- [[B1 VER-PWR-004 check of PWR-004 port isolation]]\n- [[B1 VER-PWR-005 check of PWR-005 3V3 not on Teensy pin]]\n- [[B1 VER-PYRO-002 check of PYRO-002 fire current]]\n- [[B1 VER-PYRO-003 check of PYRO-003 50 ms fire]]\n- [[B1 VER-PYRO-004 check of PYRO-004 FET self-test levels]]\n- [[B1 VER-SENS-001 check of SENS-001 sensor set]]

## Diagram
![[Board 1 power tree.excalidraw]]

## Related
- [[VTVL avionics system]]
- [[Static test measurement box]]
- [[Pelican case integration]]
