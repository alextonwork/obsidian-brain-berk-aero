---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Requirements

> [!tip] Every requirements record, generated from the evidence files in the three repos.

## Board 1
24 records.

- [[B1 CAN-001 CAN-FD at 1 Mbits arbitration on Teensy CAN3; Board 1]]
- [[B1 CAN-002 J_SIG pinout 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N, 6]]
- [[B1 ENV-001 Operating environment (temperature, vibration, shock]]
- [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V]]
- [[B1 MECH-001 Four M3 mounting holes with 2 mm keepout]]
- [[B1 PWR-001 Battery 1S LiHV 680 mAh BETAFPV Lava II on BT2.0 pigtail]]
- [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell]]
- [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated]]
- [[B1 PWR-004 Each J_PWR port sits behind a current-limited load switch]]
- [[B1 PWR-005 3V3 buck feeds sensors, GPS and radio only; Teensy 3.3 V]]
- [[B1 PWR-006 J_PWR pinout pins 1,2 = 5V_SYS, 3,4 = GND (Micro-Fit 3.0]]
- [[B1 PYRO-001 Two pyro channels powered from a separate 3S HV pack via]]
- [[B1 PYRO-002 Each channel uses two AO3400A in series (arm + fire) with a]]
- [[B1 PYRO-003 Pyro fire pulse 50 ms]]
- [[B1 PYRO-004 FET self-test 330k pull-up from PYRO_ARMED_12V to FET]]
- [[B1 PYRO-005 TVS with 14 V standoff on PYRO_BATT_RAW_12V]]
- [[B1 PYRO-006 Pyro return must never be tied to the static-test box ground]]
- [[B1 RF-001 Radio slot takes the Adafruit RFM96W breakout (3073) on 0.1]]
- [[B1 RF-002 Radio runs FSK, compatible with the LilyGO SX1278 ground]]
- [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581]]
- [[B1 SENS-002 Barometer range 300-1250 hPa is sufficient for the testbed]]
- [[B1 SYS-001 Board 1 provides power, radio telemetry, GPS, navigation]]
- [[B1 SYS-002 Pyro control stays on Board 1 and is never reachable over]]
- [[B1 SYS-003 Board 1 rev A outline is provisional 74 x 140 mm; final]]

## Carrier v3
23 records.

- [[CV3 ENV-001 Environment outdoor, inside a closed case in sun for = 30]]
- [[CV3 FAB-001 2-layer FR4 1.6 mm, 1 oz, leaded HASL, green mask, tented]]
- [[CV3 IF-001 Keep Teensy USB, microSD and the Ethernet 6-pin header]]
- [[CV3 IF-002 Field terminals (load cell, pressure, power) on one edge]]
- [[CV3 MECH-001 Parts 5 g are staked (RTV) and the socketed Teensy is held]]
- [[CV3 PRS-001 Pressure on Teensy ADC transducer - 7.5k15k - A0 with 10]]
- [[CV3 PRS-002 Future pressure path on ADS1220 2 (CS 6, DRDY 8) with 1k]]
- [[CV3 PWR-001 Power USB bank via Teensy USB (prototype) or J3 5V IN via]]
- [[CV3 PWR-002 +5VA from VBAT (2S, 8.4 V max) through LP2985-5.0 (optional]]
- [[CV3 PWR-003 AVDD select J4 ADS1220 1 AVDD + REFP + load-cell excitation]]
- [[CV3 SYNC-001 Board 1 SYNC input J19 JST-GH 2-pin - PC817C - Teensy pin 7]]
- [[CV3 SYS-001 The carrier interconnects a socketed Teensy 4.1, Olimex]]
- [[CV3 SYS-002 Board outline = 160 x 100 mm (main design reserves 160 x]]
- [[CV3 SYS-003 Four M3 corner holes for nylon standoffs on the 3 mm]]
- [[CV3 SYS-004 Hand assembly by bro through-hole wherever a THT part]]
- [[CV3 SYS-005 Do not damage the Teensy no Teensy pin sees more than 3.3 V]]
- [[CV3 TEST-001 Test access labelled test points for GND (x3), 3V3, +5V]]
- [[CV3 THR-001 Load cell on ADS1220 1 AIN1AIN2, gain 128, 1000 SPS]]
- [[CV3 THR-002 Load-cell signal path is highly critical (LR-20) LC_SIG+]]
- [[CV3 THR-003 Zero-load noise on the PCB is no worse than on the]]
- [[CV3 THR-004 Load-cell shield (5th wire) is not used as a signal return]]
- [[CV3 TMP-001 4 x MAX31856 (Type K) on SPI0 (111213), CS 2345]]
- [[CV3 TMP-002 Carrier heat sources do not bias the cold-junction sensors]]

## LC1
20 records.

- [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and]]
- [[LC1 LC1-002 Key NO contact and ABORT NC contact carry fire current in]]
- [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than]]
- [[LC1 LC1-004 Fire window is a once-per-arming one-shot, 1.2 to 1.8 s]]
- [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch]]
- [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A]]
- [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire]]
- [[LC1 LC1-008 USB charger present (VBUS) forces ARM off in hardware]]
- [[LC1 LC1-009 Countdown dial sets the launch countdown; no position gives]]
- [[LC1 LC1-010 View knob (rotary encoder) pages the display between live]]
- [[LC1 LC1-011 Live thrust and pressure arrive from the static test box]]
- [[LC1 LC1-012 No galvanic connection to Board 1 or to the box ground]]
- [[LC1 LC1-013 No radio transmitter on LC1; switching noise and igniter]]
- [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC]]
- [[LC1 LC1-015 All SMD parts on top; THT parts hand-soldered]]
- [[LC1 LC1-016 POWER, ARMED, HOT and CHG lamps are hardware-driven]]
- [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V]]
- [[LC1 LC1-018 Fire output terminals have a bidirectional TVS and a]]
- [[LC1 LC1-019 LC1 sends a FIRE event to the box (log only, UDP 9001); the]]
- [[LC1 LC1-020 Generated KiCad files reproduce the netlist in]]

## LC paper design
55 records.

- [[LCP DL1 System block diagram showing MCU battery charger regulation]]
- [[LCP DL10 Short design rationale]]
- [[LCP DL2 State machine covering Power-up Safe Armed Ready]]
- [[LCP DL3 Electrical design power architecture input protection]]
- [[LCP DL4 Firmware architecture main loop state machine timers]]
- [[LCP DL5 User interface sketch with rationale for button key]]
- [[LCP DL6 Power budget typical and peak current itemized operating]]
- [[LCP DL7 FMEA table with at least 10 failure modes with effect]]
- [[LCP DL8 Verification and test plan covering the listed tests and]]
- [[LCP DL9 Answers to Design Questions A to H]]
- [[LCP FM1 Accidental button activation]]
- [[LCP FM10 Electrical component failure]]
- [[LCP FM11 Unexpected power-up state]]
- [[LCP FM12 Removalinsertion of the arming key]]
- [[LCP FM13 Operator releasing the launch button]]
- [[LCP FM14 Fault occurring during countdown]]
- [[LCP FM2 Stuck launch button]]
- [[LCP FM3 Stuck abort button]]
- [[LCP FM4 Loss of continuity]]
- [[LCP FM5 Unexpected continuity changes]]
- [[LCP FM6 Loss of battery power]]
- [[LCP FM7 Low battery]]
- [[LCP FM8 Firmware crash]]
- [[LCP FM9 Microcontroller reset]]
- [[LCP GC1 Key places system into armed state; SAFEDISARMED ARMED]]
- [[LCP GC2 Continuity presentabsentfault-indeterminate; test circuit]]
- [[LCP GC3 Launch button held 3 s before countdown; early release]]
- [[LCP GC4 10 s countdown with feedback; behavior when a condition]]
- [[LCP GC5 Dedicated ABORT returns to safe state; manual reset or]]
- [[LCP GC6 Operator can determine power disarmed armed continuity]]
- [[LCP GC7 Battery technology voltage charging method connector charge]]
- [[LCP GC8 Defaults to a safe state after power-up reset or detected]]
- [[LCP Q-A Safest default state and how it is guaranteed after reset]]
- [[LCP Q-B Prevent the continuity-test circuit from activating the]]
- [[LCP Q-C Continuity lost halfway through the countdown]]
- [[LCP Q-D Arming key removed during the countdown]]
- [[LCP Q-E Software failure cannot leave the output active]]
- [[LCP Q-F Distinguish legitimate operator action from stuck or failed]]
- [[LCP Q-G Which functions enforced in hardware rather than firmware]]
- [[LCP Q-H Safety-critical aspects and independent verification]]
- [[LCP TP1 Normal startup]]
- [[LCP TP10 Reset during operation]]
- [[LCP TP11 Button faults]]
- [[LCP TP12 Continuity faults]]
- [[LCP TP13 Charging]]
- [[LCP TP14 Repeated operating cycles]]
- [[LCP TP15 Statement of which tests use a non-energetic simulated load]]
- [[LCP TP2 Arming]]
- [[LCP TP3 Disarming]]
- [[LCP TP4 Continuity detection]]
- [[LCP TP5 Launch-button timing]]
- [[LCP TP6 Countdown]]
- [[LCP TP7 Abort]]
- [[LCP TP8 Power loss]]
- [[LCP TP9 Low battery]]

## Board 2 perception board
10 records.

- [[B2 REQ-B2-001 Run from Board 1 J_PWR1 5V_B2 (4.75-5.25 V) through a 11]]
- [[B2 REQ-B2-002 Peak draw = 1.58 A (Board 1 TPS2557 limit 1.80 A min)]]
- [[B2 REQ-B2-003 CAN-FD 1 Mbits node on Board 1 J_SIG1 pinout; Board 2]]
- [[B2 REQ-B2-004 SYNC input high-Z (no pull-down stronger than 10k) to both]]
- [[B2 REQ-B2-005 FAULT_N open-drain on the wired-OR bus; never clamps the]]
- [[B2 REQ-B2-006 STM32 can cut and restore Pi 5 V (power-cycle on missed]]
- [[B2 REQ-B2-007 Pi stays powered when the STM32 is unprogrammed or in reset]]
- [[B2 REQ-B2-008 TF-Luna on STM32 UART at 115200 3.3 V; AMG8833 + OV5647 on]]
- [[B2 REQ-B2-009 DRCERC clean in KiCad 10.0.8 (CI) and JLC capability]]
- [[B2 REQ-B2-010 All BOM lines in stock and deliverable before 2026-11-30]]

## Board 3 gimbal board
12 records.

- [[B3 B3-001 Drive four 2-phase steppers (GW12T-10BY, 39 ohm, 128 mA)]]
- [[B3 B3-002 Read four remote AS5048A absolute encoders over SPI on 305]]
- [[B3 B3-003 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (120 ohm]]
- [[B3 B3-004 Run from Board 1 J_PWR2 (5V_B3, TPS2557 limit 1.39-1.82 A)]]
- [[B3 B3-005 Motors cannot run unless Board 1 MOTOR_EN is high AND the]]
- [[B3 B3-006 Board 3 shall not load shared lines (FAULT_N]]
- [[B3 B3-007 Report a Board 3 fault on the wired-OR FAULT_N line]]
- [[B3 B3-008 Receive the SYNC pulse from Board 1 on a timer capture input]]
- [[B3 B3-009 Keep a footprint-only option to raise motor voltage to 8 V]]
- [[B3 B3-010 Manufacturable at JLCPCB with the same stackup and finish]]
- [[B3 B3-011 Every BOM line in stock at an authorized distributor (bro]]
- [[B3 B3-012 Debug and programming through SWD with a UART on the same]]

## Board 3 rev B servo board
14 records.

- [[B3B B3B-001 Drive four hobby servos (standard 3-wire, 50-333 Hz PWM)]]
- [[B3B B3B-002 Power the servos from their own 2S LiPo through an XT30]]
- [[B3B B3B-003 Supply each servo pair with 6.0 V +-3 % at up to 3.4 A]]
- [[B3B B3B-004 Survive a reversed battery, a 2S battery transient and a]]
- [[B3B B3B-005 Servos cannot move unless Board 1 MOTOR_EN is high AND the]]
- [[B3B B3B-006 Measure the servo battery voltage, the servo supply current]]
- [[B3B B3B-007 Read four remote AS5048A absolute encoders over SPI on 305]]
- [[B3B B3B-008 Join the VTVL CAN-FD bus at 1 Mbits as a bus end (unchanged]]
- [[B3B B3B-009 Logic runs from Board 1 J_PWR2 (TPS2557 limit 1.39-1.82 A)]]
- [[B3B B3B-010 Board 3 shall not load shared lines (FAULT_N, SYNC]]
- [[B3B B3B-011 Fit inside the 2 in airframe tube with every connector]]
- [[B3B B3B-012 Manufacturable at JLCPCB with Board 1's stackup and finish]]
- [[B3B B3B-013 Every BOM line in stock at an authorized distributor and]]
- [[B3B B3B-014 Debug and programming through SWD with a UART on the same]]

## Board 2 rev B perception board
14 records.

- [[B2B REQ-B2B-001 Supervisor, CAN and lidar run from Board 1 J_PWR1 5V_B2]]
- [[B2B REQ-B2B-002 CAN-FD 1 Mbits node on Board 1 J_SIG1 pinout; Board 2]]
- [[B2B REQ-B2B-003 Switch a 9-17.4 V perception battery to the computer; carry]]
- [[B2B REQ-B2B-004 A reversed battery plug does no damage and does not blow]]
- [[B2B REQ-B2B-005 Computer rail is off with a blank or resetting supervisor]]
- [[B2B REQ-B2B-006 Supervisor measures battery voltage, computer-rail voltage]]
- [[B2B REQ-B2B-007 Lidar altitude reaches Board 1 over CAN with the computer]]
- [[B2B REQ-B2B-008 Lidar 40 m class (TF02-Pro) on USART2; TF-Luna footprint]]
- [[B2B REQ-B2B-009 Before cutting computer power the supervisor raises the]]
- [[B2B REQ-B2B-010 The computer sends estimates only (hazard flags]]
- [[B2B REQ-B2B-011 Camera frames can be time-stamped against SYNC trigger out]]
- [[B2B REQ-B2B-012 110 x 52 mm, four M3 mounting holes on a 103 x 45 mm]]
- [[B2B REQ-B2B-013 Manufacturable at JLCPCB 4-layer JLC04161H-7628, KiCad 10]]
- [[B2B REQ-B2B-014 Budgets computer = 25 W from the perception battery]]
