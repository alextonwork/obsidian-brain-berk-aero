---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Verification

> [!tip] Every verification record, generated from the evidence files in the three repos.

## Board 1
12 records.

- [[B1 VER-CAN-001 check of CAN-001 CAN mid-bus, no termination]]
- [[B1 VER-ENV-001 check of ENV-001 environment]]
- [[B1 VER-GPS-001 check of GPS-001 GPS + active antenna]]
- [[B1 VER-MECH-001 check of MECH-001 4x M3 holes]]
- [[B1 VER-PWR-002 check of PWR-002 4.35 V LiHV termination]]
- [[B1 VER-PWR-003 check of PWR-003 5V_SYS 3.13 A peak]]
- [[B1 VER-PWR-004 check of PWR-004 port isolation]]
- [[B1 VER-PWR-005 check of PWR-005 3V3 not on Teensy pin]]
- [[B1 VER-PYRO-002 check of PYRO-002 fire current]]
- [[B1 VER-PYRO-003 check of PYRO-003 50 ms fire]]
- [[B1 VER-PYRO-004 check of PYRO-004 FET self-test levels]]
- [[B1 VER-SENS-001 check of SENS-001 sensor set]]

## Carrier v3
15 records.

- [[CV3 VER-01 v3 netlist covers every v2 function (netlist diff)]]
- [[CV3 VER-02 Outline 150 x 100, 4 corner holes, keepouts LR-03LR-04]]
- [[CV3 VER-03 LC_SIG+- length, layers, vias, over-plane fraction]]
- [[CV3 VER-04 KiCad DRC with schematic parity, ISO netclass rule]]
- [[CV3 VER-05 KiCad ERC]]
- [[CV3 VER-06 Derating table]]
- [[CV3 VER-07 Bench AVDD_SEL = 3.30 V (J4 1-2) and 5.0 V (J4 2-3) at TP8]]
- [[CV3 VER-08 Bench zero-load noise 10 s at 1 kSPS vs breadboard baseline]]
- [[CV3 VER-09 Bench 4 TC read with 0 faults; 4 cold-junction temps within]]
- [[CV3 VER-10 Bench A0 voltage at 03060 psi vs gauge; A1 = 5 V rail 3]]
- [[CV3 VER-11 Integration tests 1-8 (box-vtvl-integration.md), incl]]
- [[CV3 VER-12 Every test point probes the right rail (meter, power on)]]
- [[CV3 VER-13 Continuity J8.5 to J20.2; J20.3 to H3 barrel; J20.1 to GND]]
- [[CV3 VER-14 Fit check in the case with the printed layout; staking]]
- [[CV3 VER-15 Stand watch the thrust zero at 1 kSPS while the igniter]]

## LC1
13 records.

- [[LC1 VER-LC1-003 check of LC1-003 Count timer floor]]
- [[LC1 VER-LC1-004 check of LC1-004 Fire window]]
- [[LC1 VER-LC1-005 check of LC1-005 Watchdog gating]]
- [[LC1 VER-LC1-006 check of LC1-006 Fire current]]
- [[LC1 VER-LC1-008 check of LC1-008 Charger interlock]]
- [[LC1 VER-LC1-009 check of LC1-009 Dial positions]]
- [[LC1 VER-LC1-010 check of LC1-010 View knob pages]]
- [[LC1 VER-LC1-011 check of LC1-011 UDP receive]]
- [[LC1 VER-LC1-014 check of LC1-014 DRCERC KiCad 10.0.8]]
- [[LC1 VER-LC1-014-2 check of LC1-014 JLC capability precheck]]
- [[LC1 VER-LC1-020 check of LC1-020 Netlist parity]]
- [[LC1 VER-LC1-021 check of LC1-021 Switching transients at the pad (FND-043)]]
- [[LC1 VER-LC1-022 check of LC1-022 Fire current at low pack (FND-042)]]

## Board 2 perception board
13 records.

- [[B2 VER-REQ-B2-001 check of REQ-B2-001 J1 pin map vs Board 1 J_PWR1 (board1.py]]
- [[B2 VER-REQ-B2-002 check of REQ-B2-002 Power budget Pi 1.2 A (UNK-201) +]]
- [[B2 VER-REQ-B2-003 check of REQ-B2-003 J2 pin map vs Board 1 J_SIG1]]
- [[B2 VER-REQ-B2-003-2 check of REQ-B2-003 CAN-FD frames with Board 1 at 1 Mbits]]
- [[B2 VER-REQ-B2-004 check of REQ-B2-004 SYNC network 10k series + 100k pull-down]]
- [[B2 VER-REQ-B2-005 check of REQ-B2-005 FAULT_N via 2N7002 Q1]]
- [[B2 VER-REQ-B2-005-2 check of REQ-B2-005 Unpowered Board 2 on the bus FAULT_N]]
- [[B2 VER-REQ-B2-006 check of REQ-B2-006 PI_EN low cuts 5V_PI to 0.5 V within 10]]
- [[B2 VER-REQ-B2-007 check of REQ-B2-007 STM32 blank Pi boots]]
- [[B2 VER-REQ-B2-009 check of REQ-B2-009 Schematic netlist (kicad-cli export) vs]]
- [[B2 VER-REQ-B2-009-2 check of REQ-B2-009 KiCad 7 DRC (local)]]
- [[B2 VER-REQ-B2-009-3 check of REQ-B2-009 KiCad 10.0.8 DRCERCparity (CI)]]
- [[B2 VER-REQ-B2-010 check of REQ-B2-010 Stock snapshot of every ICconnector line]]

## Board 3 gimbal board
8 records.

- [[B3 VER-B3-001 check of B3-001 Netlist parity]]
- [[B3 VER-B3-002 check of B3-002 Encoder link]]
- [[B3 VER-B3-003 check of B3-003 CAN]]
- [[B3 VER-B3-004 check of B3-004 5V_IN current]]
- [[B3 VER-B3-005 check of B3-005 Motor veto]]
- [[B3 VER-B3-006 check of B3-006 Unpowered board]]
- [[B3 VER-B3-010 check of B3-010 DRCERC KiCad 10.0.8]]
- [[B3 VER-B3-010-2 check of B3-010 JLC capability precheck]]

## Board 3 rev B servo board
12 records.

- [[B3B VER-B3B-001 check of B3B-001 Netlist parity]]
- [[B3B VER-B3B-003 check of B3B-003 Rail voltage and load]]
- [[B3B VER-B3B-003-2 check of B3B-003 Buck temperature]]
- [[B3B VER-B3B-004 check of B3B-004 Reverse battery]]
- [[B3B VER-B3B-004-2 check of B3B-004 Q3 turn-on inrush (FND-B15)]]
- [[B3B VER-B3B-005 check of B3B-005 Servo veto]]
- [[B3B VER-B3B-006 check of B3B-006 ADC channels]]
- [[B3B VER-B3B-007 check of B3B-007 Encoder link]]
- [[B3B VER-B3B-008 check of B3B-008 CAN]]
- [[B3B VER-B3B-009 check of B3B-009 5V_IN current]]
- [[B3B VER-B3B-012 check of B3B-012 DRCERC KiCad 10.0.8]]
- [[B3B VER-B3B-012-2 check of B3B-012 JLC capability precheck]]

## Board 2 rev B perception board
28 records.

- [[B2B VER-REQ-B2B-001 check of REQ-B2B-001 J1 pin map vs Board 1 J_PWR1; 5 V]]
- [[B2B VER-REQ-B2B-001-2 check of REQ-B2B-001 Measure the 5 V current with the lidar]]
- [[B2B VER-REQ-B2B-002 check of REQ-B2B-002 J2 pin map and CAN circuit identical]]
- [[B2B VER-REQ-B2B-002-2 check of REQ-B2B-002 CAN-FD exchange with Board 1 at 1]]
- [[B2B VER-REQ-B2B-003 check of REQ-B2B-003 Battery path copper at the 5 A fuse]]
- [[B2B VER-REQ-B2B-003-2 check of REQ-B2B-003 Load test 3 A for 10 minutes from a]]
- [[B2B VER-REQ-B2B-003-3 check of REQ-B2B-003 Meter J8 + and the barrel plug centre]]
- [[B2B VER-REQ-B2B-004 check of REQ-B2B-004 Reverse-polarity analysis Q2 gate at]]
- [[B2B VER-REQ-B2B-004-2 check of REQ-B2B-004 Reverse the bench supply (12 V, 0.5 A]]
- [[B2B VER-REQ-B2B-005 check of REQ-B2B-005 Default-off and hot-plug analysis 470k]]
- [[B2B VER-REQ-B2B-005-2 check of REQ-B2B-005 Scope VJET at pack plug-in (must stay]]
- [[B2B VER-REQ-B2B-005-3 check of REQ-B2B-005 Hot-plug the real 4S pack and lead at]]
- [[B2B VER-REQ-B2B-006 check of REQ-B2B-006 ADC scaling dividers 470k82k (16.8 V]]
- [[B2B VER-REQ-B2B-006-2 check of REQ-B2B-006 Compare ADC readings with a meter at 2]]
- [[B2B VER-REQ-B2B-007 check of REQ-B2B-007 Netlist check lidar, MCU and CAN are]]
- [[B2B VER-REQ-B2B-007-2 check of REQ-B2B-007 Lidar frames on CAN with the pack]]
- [[B2B VER-REQ-B2B-008 check of REQ-B2B-008 J5 pin map vs TF02-Pro manual (red +5]]
- [[B2B VER-REQ-B2B-009 check of REQ-B2B-009 Shutdown sequence and low-battery cut]]
- [[B2B VER-REQ-B2B-009-2 check of REQ-B2B-009 SYNC and UART levels at the computer]]
- [[B2B VER-REQ-B2B-009-3 check of REQ-B2B-009 Bench UART check run the computer link]]
- [[B2B VER-REQ-B2B-010 check of REQ-B2B-010 Netlist check no PWM, servo, pyro or]]
- [[B2B VER-REQ-B2B-011 check of REQ-B2B-011 Trigger and strobe with the chosen]]
- [[B2B VER-REQ-B2B-012 check of REQ-B2B-012 Outline 110 x 52 mm and holes H1-H4 at]]
- [[B2B VER-REQ-B2B-012-2 check of REQ-B2B-012 Fit of the whole perception set in the]]
- [[B2B VER-REQ-B2B-013 check of REQ-B2B-013 KiCad 10 CI DRC, ERC, parity]]
- [[B2B VER-REQ-B2B-013-2 check of REQ-B2B-013 Live stock on every assembled line]]
- [[B2B VER-REQ-B2B-014 check of REQ-B2B-014 Power and mass budgets]]
- [[B2B VER-REQ-B2B-014-2 check of REQ-B2B-014 Measure power (shunt) and weigh every]]
