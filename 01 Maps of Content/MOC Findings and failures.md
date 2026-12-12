---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Findings and failures

> [!tip] Every findings and failures record, generated from the evidence files in the three repos.

## Board 1
38 records.

- [[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces]]
- [[B1 FND-002 5V_SYS ran about 107 mm on thin traces to the ports]]
- [[B1 FND-003 Charger no VBUS cap; SW as thin traces across layers]]
- [[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A]]
- [[B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag]]
- [[B1 FND-006 Pyro limiter had no real part; single 2.2R parts]]
- [[B1 FND-007 GPS RF trace 18 mm at about 67-68 ohm]]
- [[B1 FND-008 Load switch IN had no 100 nF]]
- [[B1 FND-009 Pyro low side thin copper, no Schottkys]]
- [[B1 FND-010 No teardrops]]
- [[B1 FND-011 U8 CE via ring overlapped its pin]]
- [[B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer]]
- [[B1 FND-013 Most capacitors have no voltage ratingdielectric; derating]]
- [[B1 FND-014 Boost FB divider 8 mm from FB pin (10.5 mm trace), 2.7 mm]]
- [[B1 FND-015 Teensy and radio in friction sockets will walk out under]]
- [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has]]
- [[B1 FND-017 I2C SCLSDA leave U8 between the IC and L1, so they pass]]
- [[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm]]
- [[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7]]
- [[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50]]
- [[B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL]]
- [[B1 FND-022 Assembly can crack MLCCs (board flex, thermal shock) and]]
- [[B1 FND-023 CAF risk on 7628 glass between closely spaced vias at]]
- [[B1 FND-024 4 NPTH 3.5 mm wire-relief holes of J_PYRO_BATT1J_PYRO_ARM1]]
- [[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track]]
- [[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the]]
- [[B1 FND-027 DC field at the magnetometer (U5 MMC5983MA) from board]]
- [[B1 FND-028 BQ25622 BAT pin leaves through a 0.2 mm x 1.3 mm neck that]]
- [[B1 FND-029 Board had no board-level silkscreen text no battery or pyro]]
- [[B1 FND-030 Three use notes that were not written down (1) do not plug]]
- [[B1 FND-031 JLC DFM report on r36 (bro upload 2026-11-10 1239) Danger]]
- [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket]]
- [[B1 FND-033 No status LED on Board 1; only the Teensy pin 13 LED plus]]
- [[B1 FND-034 No power switch on the logic supply]]
- [[B1 FND-035 No reverse-polarity protection and no fuse on LIHV_BAT_POS]]
- [[B1 FND-036 Radio supply noise from the boost (lesson in SRC-033 C1)]]
- [[B1 FND-037 Pyro lessons in SRC-033 (C1C3) two-stage arm+fire, gate]]
- [[B1 FND-038 Numbered FND-032 until 2026-11-14; renumbered because the]]

## Carrier v3
18 records.

- [[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the]]
- [[CV3 FND-02 Excitationreference AVDD_SEL is 109 mm long, 69 mm of it on]]
- [[CV3 FND-03 Both layers carry about 1.5 m of track each, so neither GND]]
- [[CV3 FND-04 Load-cell shield (5th wire) is tied to signal GND at J8.5]]
- [[CV3 FND-05 26 vias are 0.6 mm pad 0.3 mm drill (+0.3); LR-06 asks for]]
- [[CV3 FND-06 All 2.54 mm socketheader pads are 1.7 mm on a 1.0 mm hole]]
- [[CV3 FND-07 Two starved thermal reliefs (J6.8, U1.2) were accepted in]]
- [[CV3 FND-08 No test points]]
- [[CV3 FND-09 C1 (2200 uF hold-up, footprint only) sits on +5V, which is]]
- [[CV3 FND-10 Capacitor voltage ratings and dielectrics are not in the]]
- [[CV3 FND-11 Teensy sockets and screw terminals have no stakinghold-down]]
- [[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985]]
- [[CV3 FND-13 found by KiCad DRC on v3) 7 starved thermal reliefs on]]
- [[CV3 FND-14 found by KiCad DRC on v3) 14 silk overlaps, 6 silk over]]
- [[CV3 FND-15 JLC DFM on r1 gerbers, run by bro 2026-11-08) 0]]
- [[CV3 FND-16 found on v1 bring-up 2026-11-10) J4, J12, J13 are 3-pin]]
- [[CV3 FND-17 library review 2026-11-14) Load-cell inputs LC_SIG+- have]]
- [[CV3 FND-18 library review 2026-11-14) Thermocouple probe type is not]]

## LC1
46 records.

- [[LC1 FND-001 BQ25886 pin 1 the pin table says D-, while other text in]]
- [[LC1 FND-002 BQ25886 exposed pad assumed 2.6 x 2.6 mm (KiCad QFN-24 4x4]]
- [[LC1 FND-003 S-8252 VDD filter (470 ohm 100 nF) placement follows the]]
- [[LC1 FND-004 TPS26636 SHDN internal pull-up default state not confirmed]]
- [[LC1 FND-005 TPS26636 RON (about 30-53 mOhm) and two AO3400A in parallel]]
- [[LC1 FND-006 L1 (1 uH MD-4040) saturation current vs BQ25886 peak switch]]
- [[LC1 FND-007 Buzzer BZ1 part and pin pitch not verified against a]]
- [[LC1 FND-008 AO3400A and CSD17577Q3A pin maps taken from KiCad]]
- [[LC1 FND-009 STM32G071RBT6 pin assignments taken from the KiCad symbol]]
- [[LC1 FND-010 WIZ850io J1J2 header pin order not confirmed; J14 is a]]
- [[LC1 FND-011 Adafruit 4694 header pin order not fetched; J13 is a cable]]
- [[LC1 FND-012 NFPA 1127 full text not read; launch-control rules taken]]
- [[LC1 FND-013 Hardware count floor (8.3 s worst case) is below the 10 s]]
- [[LC1 FND-014 Terminal block and XT30 orientation (wire entry toward]]
- [[LC1 FND-015 Static test box firmware for UDP does not exist yet]]
- [[LC1 FND-016 Independent reviewer must check fire-path failure behavior]]
- [[LC1 FND-017 Pack protection IC set to S-8252AAH (0.200 V overcurrent)]]
- [[LC1 FND-018 TLV3201AIDBVR shows no authorized distributor stock on]]
- [[LC1 FND-019 FB1FB2 in the fire path were listed as BLM31KN601SN1L '6]]
- [[LC1 FND-020 Window capacitor C28 was a 1 uF +-20 % acrylic film]]
- [[LC1 FND-021 Continuity test current vs the range-safety limit (110 of]]
- [[LC1 FND-022 NASA firing-circuit guidance asks for shielded firing leads]]
- [[LC1 FND-023 MLCC flexthermal cracking risk for large chips near edges]]
- [[LC1 FND-024 Continuity monitor open-circuit voltage at the pad]]
- [[LC1 FND-025 R-01 all fire current ran through 9.6 mm of 0.2 mm track on]]
- [[LC1 FND-026 R-02 no Schottky from eFuse OUT (FIRE_P) to GND; TPS2663]]
- [[LC1 FND-027 R-03 shunt sense not Kelvin; R34 tapped SHUNT_P at Q5]]
- [[LC1 FND-028 R-04 9.76 MOhm window node CW was 38 mm long because R59]]
- [[LC1 FND-029 R-05 CHG_STAT went straight into U13 pin 41; REGN]]
- [[LC1 FND-030 R-06 with MODE open, TPS26636 limits for 129-202 ms then]]
- [[LC1 FND-031 R-07 HOT lamp, buzzer driver used 2N7002 (Vgs(th) up to 2.5]]
- [[LC1 FND-032 R-08 POWER switch harness (J4) unfused; only the pack]]
- [[LC1 FND-033 R-09 eFuse SHDN has an internal pull-up; one 10k was the]]
- [[LC1 FND-034 R-10 counter reset CNT_MR was RELEASED minus a 1N4148 drop]]
- [[LC1 FND-035 R-11 one 10 Ohm gate resistor shared by Q4 and Q5 (DEC-003]]
- [[LC1 FND-036 R-12 hardware count 8.3-12.5 s against the 10 s dial]]
- [[LC1 FND-037 R-13 fire copper is 0.8 mm; Q4 source leg runs on In2 (0.5]]
- [[LC1 FND-038 R-14 PA8, PB15, PD0, PD2 are UCPD CC pins and can show a]]
- [[LC1 FND-039 R-15 committed board had no fill stored on the F.Cu and]]
- [[LC1 FND-040 Continuity sense current vs no-fire data in the new library]]
- [[LC1 FND-041 MSFC-SPEC-3635C forbids fuses in firing circuits and]]
- [[LC1 FND-042 MSFC asks for = 1.5 x all-fire at the initiator. With the]]
- [[LC1 FND-043 MSFC no pulses = 1 V for = 50 us on the EED during]]
- [[LC1 FND-044 Build-blog safety features (weld detection, auto-disarm]]
- [[LC1 FND-045 Robot Room prefers a relay over MOSFETs (body diode]]
- [[LC1 FND-046 Low-cost DAQ paper shorts both igniter terminals to ground]]

## Board 2 perception board
14 records.

- [[B2 FND-201 KiCad 7 local DRC silk_overlap 3 silk_over_copper 2]]
- [[B2 FND-202 lib_footprint_issues (87) in KiCad 7 local DRC footprint]]
- [[B2 FND-203 WeAct bench STM32G431 boards use PB8PB9 for CAN; Board 2]]
- [[B2 FND-204 SMAJ5.0A and the 2x20 socket stock not verified]]
- [[B2 FND-205 Independent review B2-01 Pi 5 V path 122 mOhm on Board 2]]
- [[B2 FND-206 Independent review B2-02 J3 pin 2 fed from pin 4 through 10]]
- [[B2 FND-207 Independent review B2-04 SMAJ5.0A working voltage 5.0 V]]
- [[B2 FND-208 Independent review B2-03 3V3 routed at 0.2 mm (U1-U3.24]]
- [[B2 FND-209 Independent review B2-05 OSC_IN crosses In2 with 2 vias]]
- [[B2 FND-210 Independent review B2-06 FAULT_N fails silent]]
- [[B2 FND-211 Independent review B2-07 Pi face-down SoC faces Board 2]]
- [[B2 FND-212 Independent review B2-08 DEC-203 PB4PB6 have USB-PD]]
- [[B2 FND-213 Library review (SRC-213 sec. C1 BPS.space Landing Model]]
- [[B2 FND-214 Full read of Avionics Board Files (SRC-213 all 16]]

## Board 3 gimbal board
9 records.

- [[B3 FND-301 Worst-tolerance peak 5V_IN load 1.29 A (all four motors]]
- [[B3 FND-302 STM32G431 pin functions taken from the KiCad symbol (ST]]
- [[B3 FND-303 TMC2300 datasheet read only as search-engine text extracts]]
- [[B3 FND-304 AP2112 output capacitor requirement taken from the typical]]
- [[B3 FND-305 DNP boost parts (MT3608, SRN4018-220M, SS34) not checked]]
- [[B3 FND-306 Encoder SPI over 305 mm cable AS5048A MISO is rated for 50]]
- [[B3 FND-307 TPD4E05U06DQAR (TI) shows stock only at Arrow (3k MOQ) and]]
- [[B3 FND-308 Actuator torque may be far too low for jet vanes]]
- [[B3 FND-309 Stepper motors carry permanent magnets. The Hoverjet team]]

## Board 3 rev B servo board
16 records.

- [[B3B FND-B01 Buck switch-node neck between the input-capacitor pads is]]
- [[B3B FND-B02 AO4407A RDS(on) at VGS -6 V not read from the AOS]]
- [[B3B FND-B03 Buck thermal about +30 C at 3.4 A, about +78 C at 6 A]]
- [[B3B FND-B04 10 A 1206 time-lag fuse its time-current curve was not]]
- [[B3B FND-B05 STM32G431 ADC and timer pin functions for the new rev B]]
- [[B3B FND-B06 TPS566247 stock at LCSC is 160 (C5219274); two per board]]
- [[B3B FND-B07 INA180 sense lines must be Kelvin-connected to the 5 mOhm]]
- [[B3B FND-B08 Servo stall at the buck current limit makes the rail]]
- [[B3B FND-B09 B3B-R1 J9-J12 side-entry GH opened over the long edges 0.2]]
- [[B3B FND-B10 B3B-R2 no board-level silkscreen (battery polarity, 2S]]
- [[B3B FND-B11 B3B-R4 PB4 resets as NJTRST with about 40k pull-up; against]]
- [[B3B FND-B12 B3B-R5 fab zip was a KiCad 7.0.11 export; the other boards]]
- [[B3B FND-B13 B3B-R6 tube fit only checked as width; headroom for the]]
- [[B3B FND-B14 B3B-R10 BOM marked THT parts 'stencil + hot plate'; shunt]]
- [[B3B FND-B15 Q3 turn-on the 10 nF gate cap sets the gate ramp, not the]]
- [[B3B FND-B16 No .kicad_dru min-width guard on BAT_RAW..VS_IN, VSA, VSB]]

## Board 2 rev B perception board
12 records.

- [[B2B FND-251 KiCad 7 local DRC 115 lib_footprint_issues (footprint]]
- [[B2B FND-252 INA180 common-mode absolute maximum is 26 V; the SMAJ18A]]
- [[B2B FND-253 F1 interrupts 300 A at 32 VDC. The short-circuit current of]]
- [[B2B FND-254 Q3 turns off in about 70 ms (1 uF gate capacitor). The]]
- [[B2B FND-255 No hardware under-voltage cut-off. If firmware leaves the]]
- [[B2B FND-256 The Jetson developer kit is not built for flight vibration]]
- [[B2B FND-257 Stock J2 SM08B-GHS-TB 0 at LCSC (2026-11-29) and 1 at JLC]]
- [[B2B FND-258 trace_check on the first route the 2.0 mm battery trunk]]
- [[B2B FND-259 Review R1 the SYNC copy to the computer went through 10k]]
- [[B2B FND-260 Review R2 1k on the lines this board drives into the header]]
- [[B2B FND-261 Review R5 J8 has no polarity protection toward the]]
- [[B2B FND-262 Review R6, R7, R9 notes this board costs about 40 mV at 0.3]]
