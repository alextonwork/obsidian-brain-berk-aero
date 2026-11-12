---
aliases:
  - "launch controller"
  - "LC1 board"
  - "LC1 PCB"
tags:
  - board
type: board
cssclasses:
  - bk-board
---

# LC1

> [!abstract] What it is
> The launch controller PCB, LC1 (2026-11-12): the [[LC paper design]] turned into a real 4-layer 130 × 100 mm board, generated from a netlist written as code (`lc1/gen/design.py`). STM32G071RBT6, [[TPS26636]] [[eFuse]], 2 × [[MOSFET|AO3400A]] low side, [[BQ25886]] 2S charger, [[S-8252]] [[Battery protection IC|pack protection]], [[Hardware sequencer|hardware sequencer]] ([[Ripple counter timer|74HC4060]] timer, 74LVC1G74 USED flip-flop, [[Window comparator|TLV7031]] window comparator, two SN74LV21A AND gates), [[Window watchdog|TPS3430]] window watchdog, [[Instrumentation amplifier|INA333]] continuity amplifier, cabled Sharp display and WIZ850io [[Ethernet]], a [[Countdown dial|countdown dial]] and a [[Quadrature encoder|view knob]].

![[lcp_fig_block.svg]]

## The fire path in one line
```mermaid
flowchart LR
  BAT[2S pack 6.0-8.4 V] --> F1[8 A fuse] --> KEY[Key NO contact] --> AB[ABORT NC contact] --> VINT((VINT))
  VINT --> EF[TPS26636 eFuse ~4.8 A limit<br>EN = HS_EN] --> FP[FIRE+] --> IGN[[igniter]] --> FN[FIRE-] --> LS[2x AO3400A<br>gate = LS_GATE] --> SH[10 mOhm shunt] --> GND
  VINT --> LDO[ARM LDO 3.3 V] --> SEQ[Hardware sequencer]
  SEQ --> EF
  SEQ --> LS
```

## What bro added to the paper design
- **Countdown dial**: 12-way selector, positions 10/15/20/30/45/60 s, anything else refuses to arm ([[LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1|DEC-008]]).
- **View knob**: encoder paging thrust, pressure, [[Continuity sense|loop resistance]], battery ([[LC1 DEC-009 View knob a quadrature encoder with push on J11 (10k|DEC-009]]).
- **Live thrust** from the [[Static test measurement box|static test box]] over UDP ([[LC1 UDP link]]).

## Status
[[Gate status|Gate 5]] in progress; **do not order** until bro closes it. [[Dummy load|Dummy loads]] only until an independent reviewer checks the [[Dead bus fire path|fire path]] ([[LC1 FND-016 Independent reviewer must check fire-path failure behavior|FND-016]]).

## Every record for this board
### Requirements (20)
- [[LC1 LC1-001 Fire path is a dead bus high-side current-limited eFuse and]]\n- [[LC1 LC1-002 Key NO contact and ABORT NC contact carry fire current in]]\n- [[LC1 LC1-003 Hardware count timer high side cannot enable earlier than]]\n- [[LC1 LC1-004 Fire window is a once-per-arming one-shot, 1.2 to 1.8 s]]\n- [[LC1 LC1-005 Window watchdog (TPS3430) must be kicked for either switch]]\n- [[LC1 LC1-006 Fire current limited to about 4.8 A; all-fire budget 2.0 A]]\n- [[LC1 LC1-007 Continuity sense current stays below the 0.10 A no-fire]]\n- [[LC1 LC1-008 USB charger present (VBUS) forces ARM off in hardware]]\n- [[LC1 LC1-009 Countdown dial sets the launch countdown; no position gives]]\n- [[LC1 LC1-010 View knob (rotary encoder) pages the display between live]]\n- [[LC1 LC1-011 Live thrust and pressure arrive from the static test box]]\n- [[LC1 LC1-012 No galvanic connection to Board 1 or to the box ground]]\n- [[LC1 LC1-013 No radio transmitter on LC1; switching noise and igniter]]\n- [[LC1 LC1-014 Board passes KiCad 10.0.8 DRCERC with 0 errors and JLC]]\n- [[LC1 LC1-015 All SMD parts on top; THT parts hand-soldered]]\n- [[LC1 LC1-016 POWER, ARMED, HOT and CHG lamps are hardware-driven]]\n- [[LC1 LC1-017 2S Li-ion pack protected (S-8252) and charged from 5 V]]\n- [[LC1 LC1-018 Fire output terminals have a bidirectional TVS and a]]\n- [[LC1 LC1-019 LC1 sends a FIRE event to the box (log only, UDP 9001); the]]\n- [[LC1 LC1-020 Generated KiCad files reproduce the netlist in]]\n\n### Design decisions (32)
- [[LC1 DEC-001 The KiCad schematic and PCB are generated from]]\n- [[LC1 DEC-002 High-side eFuse TPS259470L replaced by TPS26636PWP]]\n- [[LC1 DEC-003 Low-side switch IRLHS6342 replaced by two AO3400A in]]\n- [[LC1 DEC-004 Pack protection FETs SiS444DN replaced by CSD17577Q3A (SON]]\n- [[LC1 DEC-005 MCU fixed as STM32G071RBT6 (LQFP-64). 11 ADC taps, each]]\n- [[LC1 DEC-006 Display (Adafruit 4694 Sharp 2.7 in) and Ethernet (WIZ850io]]\n- [[LC1 DEC-007 Ethernet link to the static test box LC1 is 192.168.50.30]]\n- [[LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1]]\n- [[LC1 DEC-009 View knob a quadrature encoder with push on J11 (10k]]\n- [[LC1 DEC-010 Battery connector XT30PW-M. Pad 1 is - (BATN) and pad 2 is]]\n- [[LC1 DEC-011 Charger TS network 9.09 kohm from REGN and 174 kohm to GND]]\n- [[LC1 DEC-012 Net classes FIRE 0.8 mm 0.2 mm clearance 1.0-0.5 mm vias]]\n- [[LC1 DEC-013 4 layers In1 and In2 are solid GND, top and bottom have GND]]\n- [[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The]]\n- [[LC1 DEC-015 Fine-pitch fire pins (U5 0.65 mm, Q1Q2 SON, Q4Q5 SOT-23)]]\n- [[LC1 DEC-016 Front-panel lamp row of 12 LEDs on the board edge, in panel]]\n- [[LC1 DEC-017 U8 TLV3201AIDBVR replaced by TLV7031DBVR (SOT-23-5, same]]\n- [[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %]]\n- [[LC1 DEC-019 FB1FB2 (fire leads) changed from BLM31KN601SN1L to]]\n- [[LC1 DEC-020 Buzzer BZ1 is a Huaneng TMB12A03 (3 V active, LCSC C96222]]\n- [[LC1 DEC-021 Placement the bulk caps on U2 SYS, PMID, VBUS and REGN, U3]]\n- [[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of]]\n- [[LC1 DEC-023 Lamp output L_HOLD moved from U13 pin 61 to pin 10 (PF0]]\n- [[LC1 DEC-024 Hand fan-out at U3 right side SW (pin 9) leaves straight]]\n- [[LC1 DEC-025 KEY_SENSE (key NO to abort NC, carries all fire current) is]]\n- [[LC1 DEC-026 D22 PMEG4030ER (Nexperia, 40 V 3 A Schottky, SOD-123W) from]]\n- [[LC1 DEC-027 Shunt sense is Kelvin R34 now connects to R33 pad 1 by a]]\n- [[LC1 DEC-028 R59 (9.76 MOhm window resistor) moved from (113.5, 53) to]]\n- [[LC1 DEC-029 Three small protections R128 10k in series from CHG_STAT to]]\n- [[LC1 DEC-030 Q6 (HOT lamp) and Q7 (buzzer) are AO3400A instead of 2N7002]]\n- [[LC1 DEC-031 Berk Aero logo on F.SilkS 21 x 11.3 mm at (81.5, 85), the]]\n- [[LC1 DEC-032 J5 (KEY NO), J6 (ABORT NC) and J7 (PAD LEADS) rotated 180]]\n\n### Findings and failures (39)
- [[LC1 FND-001 BQ25886 pin 1 the pin table says D-, while other text in]]\n- [[LC1 FND-002 BQ25886 exposed pad assumed 2.6 x 2.6 mm (KiCad QFN-24 4x4]]\n- [[LC1 FND-003 S-8252 VDD filter (470 ohm 100 nF) placement follows the]]\n- [[LC1 FND-004 TPS26636 SHDN internal pull-up default state not confirmed]]\n- [[LC1 FND-005 TPS26636 RON (about 30-53 mOhm) and two AO3400A in parallel]]\n- [[LC1 FND-006 L1 (1 uH MD-4040) saturation current vs BQ25886 peak switch]]\n- [[LC1 FND-007 Buzzer BZ1 part and pin pitch not verified against a]]\n- [[LC1 FND-008 AO3400A and CSD17577Q3A pin maps taken from KiCad]]\n- [[LC1 FND-009 STM32G071RBT6 pin assignments taken from the KiCad symbol]]\n- [[LC1 FND-010 WIZ850io J1J2 header pin order not confirmed; J14 is a]]\n- [[LC1 FND-011 Adafruit 4694 header pin order not fetched; J13 is a cable]]\n- [[LC1 FND-012 NFPA 1127 full text not read; launch-control rules taken]]\n- [[LC1 FND-013 Hardware count floor (8.3 s worst case) is below the 10 s]]\n- [[LC1 FND-014 Terminal block and XT30 orientation (wire entry toward]]\n- [[LC1 FND-015 Static test box firmware for UDP does not exist yet]]\n- [[LC1 FND-016 Independent reviewer must check fire-path failure behavior]]\n- [[LC1 FND-017 Pack protection IC set to S-8252AAH (0.200 V overcurrent)]]\n- [[LC1 FND-018 TLV3201AIDBVR shows no authorized distributor stock on]]\n- [[LC1 FND-019 FB1FB2 in the fire path were listed as BLM31KN601SN1L '6]]\n- [[LC1 FND-020 Window capacitor C28 was a 1 uF +-20 % acrylic film]]\n- [[LC1 FND-021 Continuity test current vs the range-safety limit (110 of]]\n- [[LC1 FND-022 NASA firing-circuit guidance asks for shielded firing leads]]\n- [[LC1 FND-023 MLCC flexthermal cracking risk for large chips near edges]]\n- [[LC1 FND-024 Continuity monitor open-circuit voltage at the pad]]\n- [[LC1 FND-025 R-01 all fire current ran through 9.6 mm of 0.2 mm track on]]\n- [[LC1 FND-026 R-02 no Schottky from eFuse OUT (FIRE_P) to GND; TPS2663]]\n- [[LC1 FND-027 R-03 shunt sense not Kelvin; R34 tapped SHUNT_P at Q5]]\n- [[LC1 FND-028 R-04 9.76 MOhm window node CW was 38 mm long because R59]]\n- [[LC1 FND-029 R-05 CHG_STAT went straight into U13 pin 41; REGN]]\n- [[LC1 FND-030 R-06 with MODE open, TPS26636 limits for 129-202 ms then]]\n- [[LC1 FND-031 R-07 HOT lamp, buzzer driver used 2N7002 (Vgs(th) up to 2.5]]\n- [[LC1 FND-032 R-08 POWER switch harness (J4) unfused; only the pack]]\n- [[LC1 FND-033 R-09 eFuse SHDN has an internal pull-up; one 10k was the]]\n- [[LC1 FND-034 R-10 counter reset CNT_MR was RELEASED minus a 1N4148 drop]]\n- [[LC1 FND-035 R-11 one 10 Ohm gate resistor shared by Q4 and Q5 (DEC-003]]\n- [[LC1 FND-036 R-12 hardware count 8.3-12.5 s against the 10 s dial]]\n- [[LC1 FND-037 R-13 fire copper is 0.8 mm; Q4 source leg runs on In2 (0.5]]\n- [[LC1 FND-038 R-14 PA8, PB15, PD0, PD2 are UCPD CC pins and can show a]]\n- [[LC1 FND-039 R-15 committed board had no fill stored on the F.Cu and]]\n\n### Unknowns (6)
- [[LC1 UNK-001 Initiator (igniter e-match) actual model and all-fire]]\n- [[LC1 UNK-002 Battery pack cell and capacity]]\n- [[LC1 UNK-003 Panel hardware key switch, ABORT mushroom, LAUNCH button]]\n- [[LC1 UNK-004 Static test box firmware for UDP thrust broadcast]]\n- [[LC1 UNK-005 Enclosure and front panel layout]]\n- [[LC1 UNK-006 Firmware for LC1]]\n\n### Verification (11)
- [[LC1 VER-LC1-003 check of LC1-003 Count timer floor]]\n- [[LC1 VER-LC1-004 check of LC1-004 Fire window]]\n- [[LC1 VER-LC1-005 check of LC1-005 Watchdog gating]]\n- [[LC1 VER-LC1-006 check of LC1-006 Fire current]]\n- [[LC1 VER-LC1-008 check of LC1-008 Charger interlock]]\n- [[LC1 VER-LC1-009 check of LC1-009 Dial positions]]\n- [[LC1 VER-LC1-010 check of LC1-010 View knob pages]]\n- [[LC1 VER-LC1-011 check of LC1-011 UDP receive]]\n- [[LC1 VER-LC1-014 check of LC1-014 DRCERC KiCad 10.0.8]]\n- [[LC1 VER-LC1-014-2 check of LC1-014 JLC capability precheck]]\n- [[LC1 VER-LC1-020 check of LC1-020 Netlist parity]]

## Diagram
![[LC1 fire path.excalidraw]]

## Related
- [[LC paper design]]
- [[Dead bus fire path]]
- [[Hardware sequencer]]
- [[Static test measurement box]]
