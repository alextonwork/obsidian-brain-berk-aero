"""System and board notes."""
from core import N, C
from records import IDX

def reclist(ns, prefix):
    items = sorted((k, v) for k, v in IDX[ns].items() if k.startswith(prefix))
    return r'\n'.join(f'- [[{v}]]' for k, v in items)

def recsec(ns):
    out = []
    for head, pre in (('Requirements', ('SYS', 'PWR', 'PYRO', 'SENS', 'GPS', 'RF', 'CAN', 'MECH', 'ENV', 'THR', 'TMP', 'PRS', 'SYNC', 'IF', 'TEST', 'FAB', 'LC1-', 'DL', 'Q-', 'FM')),
                      ('Design decisions', ('DEC', 'DEV', 'D')), ('Findings and failures', ('FND',)),
                      ('Changes', ('CHG', 'REV')), ('Unknowns', ('UNK',)), ('Verification', ('VER',))):
        items = sorted((k, v) for k, v in IDX[ns].items() if k.startswith(pre) and not k.startswith('DS') and v.startswith(ns + ' '))
        if head == 'Design decisions' and ns != 'LCP':
            items = [x for x in items if x[0].startswith(('DEC', 'DEV'))]
        if items:
            out.append(f'### {head} ({len(items)})\n' + r'\n'.join(f'- [[{v}]]' for k, v in items))
    return r'\n\n'.join(out)

N('Static test measurement box', '10 Systems and Boards', r'''
> [!abstract] What it is
> A Pelican-case data logger that measures a rocket motor on a static test stand: **thrust** (load cell), **chamber pressure** (transducer), **temperatures** (4 thermocouples). It logs to SD at 1 kHz and mirrors live data to a laptop over Ethernet. It never fires anything.

```mermaid
flowchart LR
  LC[Load cell QLMH-P 100 kg] --> ADC1[ADS1220 #1 24-bit]
  PT[Pressure transducer 0.5-4.5 V] --> DIV[7.5k/15k divider] --> A0[Teensy A0]
  PT -.future.-> ADC2[ADS1220 #2]
  TC[4x Type K thermocouples] --> MAX[4x MAX31856]
  ADC1 -->|SPI1| T[Teensy 4.1]
  ADC2 -->|SPI1| T
  MAX -->|SPI0| T
  A0 --> T
  T --> SD[microSD log 1 kHz]
  T -->|Ethernet UDP 9000| LAP[Laptop 192.168.50.1]
  B1[Board 1 SYNC] -->|PC817 opto| T
  T -->|UDP broadcast| LC1[LC1 launch controller]
```

## The boards that make it
- [[Carrier v1]]: first PCB, received 2026-11-10, being assembled.
- [[Carrier v2]]: added the SYNC opto input. Not ordered.
- [[Carrier v3]]: analog re-layout. Not ordered, waiting on bro's gates.

## Why it is built this way
- **Why a box at all?** A motor test only happens once per motor, so the data must be captured reliably: the SD card is the primary record and the Ethernet stream is a convenience.
  - **Why SD first?** Ethernet can drop packets; a local file at 1 kHz cannot be "lost in transit". P1 proved it: 1,797,685 rows in 30 min, 0 missing.
    - **Why does that matter?** Thrust curves need every sample for total impulse $I = \int F\,dt$; a gap biases the integral.
- **Why never fire from the box?** Keeping measurement and ignition in separate boxes means a measurement bug can never cause an ignition. See [[Separation of measurement and firing]].

## Prototype stages
P1 SD logging (done) → P2 thrust (working, kettlebell sign-off pending) → P3 temperatures (done) → P4 pressure (working) → P5 Ethernet (kit not ordered) → P6 in the case → P7 outdoor dry run. See [[Static test box prototype stages]].

## Key numbers
- Load cell slope about 20,800 counts/kg at 3.3 V excitation (see [[Load cell counts per kg derivation]]).
- Pressure transducer reads about 0.44 V at 0 psi (zeroed in software).
- Static IPs: box 192.168.50.2, laptop .1, LC1 .30.
''', tags=['system'], aliases=['static test box', 'test box', 'the box'], kind='system',
  links=['Carrier v1', 'Carrier v2', 'Carrier v3', 'Teensy 4.1', 'Pelican case integration', 'LC1 UDP link'])

N('VTVL avionics system', '10 Systems and Boards', r'''
> [!abstract] What it is
> The avionics for a civilian vertical-takeoff, vertical-landing (VTVL) rocket testbed: three boards on one CAN-FD bus and one 5 V power bus, all fed from [[Board 1]].

```mermaid
flowchart TB
  B1[Board 1 flight computer<br>Teensy 4.1, IMU, baro, mag, GPS, radio, pyro, power]
  B2[Board 2 perception<br>Pi Zero 2 W + STM32G431]
  B3[Board 3 gimbal<br>STM32G431 + 4x TMC2300]
  B1 == CAN-FD 1 Mbit/s + SYNC + FAULT_N ==> B2
  B1 == CAN-FD + MOTOR_EN ==> B3
  B1 -- 5V_SYS via load switch J_PWR1 --> B2
  B1 -- 5V_SYS via load switch J_PWR2 --> B3
  B1 -. 433 MHz FSK .-> GS[Ground station LilyGO LoRa32]
  B1 -- SYNC opto J_BOX1 --> BOX[Static test box]
```

## Boards
- [[Board 1]]: r37 built by JLC; first bench bring-up passed 2026-12-06 (power-up and sensor ID check). A separate smaller flight computer for a 3 in rocket was started 2026-12-12; r37 stays as is.
- [[Board 2 perception board]] (rev A, Pi Zero 2 W): cleared for fabrication on 2026-11-12 (gates 1-5 closed by the review thread under bro's delegation); kept as the test platform.
- [[Board 2 rev B perception board]] (Jetson Orin Nano kit beside a supervisor/battery-switch PCB): gates 1-5 closed 2026-11-30 for REL_279b764; not ordered.
- [[Board 3 rev B servo board]]: servo version, gates 1-5 closed 2026-11-14; order held until the airframe is final. The stepper [[Board 3 gimbal board]] (rev A) is superseded, do not order.

## Why one flight computer powers and commands the others
- **Why centralise power on Board 1?** One battery, one charger, one boost: fewer packs to manage on test day.
  - **Why the load switches then?** If Board 2 or 3 shorts, its port current-limits and Board 1 stays up ([[B1 PWR-004|PWR-004]]).
    - **Why does Board 1 staying up matter?** It owns the radio and the pyro channels, so it is the board that must survive to report and to stay safe.
- **Why can pyro never be commanded over CAN?** So a bug or a babbling node on the bus cannot fire a charge ([[B1 SYS-002|SYS-002]]).
''', tags=['system'], aliases=['VTVL', 'VTVL testbed', 'VTVL avionics'], kind='system',
  links=['Board 1', 'CAN bus', 'Pyro channel'])

import records as _rec

def _gates(ns):
    t = _rec.B23_STATUS.get(ns, '')
    rows = [l for l in t.split('\n') if l.startswith('|')]
    t = '\n'.join(rows).replace('STM32 ', '[[STM32G431|STM32]] ')
    return _rec.idlink(t, ns) if rows else '_Gate table not found in the repo._'

N('Board 2 perception board', '10 Systems and Boards', r'''
> [!abstract] What it is
> VTVL "Board 2", perception. A Raspberry Pi Zero 2 WH (face-down on a 2x20 socket) runs the OV5647 camera and the AMG8833 thermal camera; an STM32G431 supervisor reads the TF-Luna lidar, talks CAN-FD to [[Board 1]], takes SYNC, drives FAULT_N and can power-cycle the Pi. 110 x 52 mm, 4 layers, same fab spec as Board 1 (JLC04161H-7628, ENIG).

> [!success] Status (2026-11-12)
> Cleared for fabrication: gates 1-5 closed by the review thread under bro's delegation. Its files are on berk-aero-hardware main (board2/); order from the Gerbers of CI run 43193280153 (old avionics-board repo). Bro places the order. Bench bring-up (gate 6) and integration with Board 1 (gate 7) have not started.

![[board2_top_render.png]]

## How it connects
| Conn | Part | Pins | Mates with |
|---|---|---|---|
| J1 | Micro-Fit 3.0 2x2 | 1,2 = 5V_IN; 3,4 = GND | Board 1 J_PWR1 (5V_B2), 1:1 cable |
| J2 | JST-GH 8p | 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N | Board 1 J_SIG1 |
| J3 | 2x20 socket | Pi header | [[Raspberry Pi Zero 2 W]] |
| J4 | JST-SH 4p (Qwiic) | GND, 3V3 (Pi), SDA, SCL | [[AMG8833]] |
| J5 | JST-GH 6p | +5V, RXD, TXD, GND, -, MUX | [[TF-Luna]] lidar |
| J6 | 1x7 2.54 mm | SWD + debug UART | ST-Link |

## Why it is built this way
- **Why a separate STM32 supervisor next to the Pi?** The Pi boots in tens of seconds and can hang; the [[STM32G431]] is up in milliseconds, owns CAN to Board 1 and can cut the Pi's power through [[TPS22918]] ([[B2 DEC-203|DEC-203]]).
  - **Why is the Pi ON by default?** The switch's ON pin is pulled up, so a blank or crashed supervisor never blocks the Pi.
    - **Why does that matter?** Bring-up can start with the Pi alone, and a supervisor bug cannot blind the vehicle.
- **Why does Board 2 terminate the CAN bus?** Board 1 sits mid-bus, so the two ends (Boards 2 and 3) carry the 120 Ohm, split as 2 x 60.4 Ohm with 4.7 nF ([[B2 DEC-207|DEC-207]], [[CAN bus termination]]).
- **Why an 8 MHz crystal?** FDCAN needs an accurate clock; the internal RC is not good enough ([[B2 DEC-206|DEC-206]]).
- **Why FDCAN on PA11/PA12, not PB8/PB9 like the bench boards?** PB8 is BOOT0; firmware must change the pin mux ([[B2 DEC-205|DEC-205]]).

## Effect on Board 1
Its estimated peak current set the J_PWR1 limit R21 = 53.6k on Board 1 ([[B1 DEC-003|DEC-003]]); the budget is 1.48 A against a 1.58 A design peak ([[B2 VER-REQ-B2-002|power budget check]]).

## Gates
''' + _gates('B2') + r'''

Records: [[MOC Board 2 perception board]].
''', tags=['system'], aliases=['Board 2', 'Boards 2/3', 'Boards 2 and 3', 'Board 2 perception'], kind='board',
  links=['VTVL avionics system', 'CAN bus termination', 'Board 3 gimbal board'])

N('Board 3 gimbal board', '10 Systems and Boards', r'''
> [!abstract] What it is
> VTVL "Board 3", gimbal. An [[STM32G431]] drives four [[TMC2300]] stepper drivers (STEP/DIR, UART config) for four [[GW12T-10BY stepper]] motors that move the vanes, and reads four remote [[AS5048A]] magnetic encoders over SPI. CAN-FD and MOTOR_EN come from [[Board 1]]. 90 x 56 mm, 4 layers (In1 GND, In2 VMOT), 123 placed parts.

> [!danger] Superseded 2026-11-14: do not order
> bro chose the servo version on 2026-11-14 ([[Board 3 rev B servo board]]). The GW12T-10BY steppers hold about 0.05 N m, roughly ten times less than the ~0.68 N m per vane of the cited MIT jet-vane rig ([[B3 FND-308|FND-308]]). Their magnets could also disturb the Board 1 magnetometer ([[B3 FND-309|FND-309]]). This rev A stays on file for reference.

> [!note] Earlier status (2026-11-12)
> Gates 1-5 had been closed by the review thread under bro's delegation (board content c18dcc5) before the torque problem was found.

## How it connects
| Conn | Pins | Mates with |
|---|---|---|
| J1 Micro-Fit 2x2 | 1,2 = 5V; 3,4 = GND | Board 1 J_PWR2 |
| J2 JST-GH 8p | 1 CAN_H, 2 CAN_L, 3 GND, 4 SYNC, 5 FAULT_N, 6 MOTOR_EN | Board 1 J_SIG2 |
| J4-J7 PicoBlade 4p | 1 B2, 2 B1, 3 A1, 4 A2 | Motors 1-4 |
| J8-J11 JST-GH 6p | 1 3V3_ENC, 2 SCK, 3 GND, 4 MISO, 5 MOSI, 6 CSn | Encoders 1-4 |
| J3 2x5 1.27 mm | SWD | ST-Link |

## Why it is built this way
- **Why does Board 1 keep a hardware veto over the motors?** The driver enable is MOTOR_EN from Board 1 AND the MCU's own enable, in one 74LVC1G08 ([[B3 DEC-303|DEC-303]]).
  - **Why AND both?** A Board 3 crash or reset also drops the enable, and Board 1 can stop the motors without trusting Board 3 firmware.
    - **Why is it safe to float the outputs?** The worm gear self-locks, so the vanes hold position with the drivers off.
- **Why 5 V motors with a DNP boost?** The steppers are rated for 5 V; the MT3608 boost (8 V) is only fitted if bench tests show skipped steps ([[B3 DEC-304|DEC-304]]). Never fit R1 and R2 together.
- **Why a separate 3.3 V regulator for the encoders?** A shorted encoder lead then cannot brown out the MCU ([[B3 DEC-306|DEC-306]]).
- **Why one step timer per motor?** Each motor gets its own hardware timer channel, so step pulses never jitter from software ([[B3 DEC-302|DEC-302]]).

## Effect on Board 1
Board 1 allows 1.19 A for Board 3 (limit R23 = 68.1k, 1.39 A min). Worst-case Board 3 draw is 1.29 A, accepted with a firmware current cap ([[B3 FND-301|FND-301]]).

## Gates
''' + _gates('B3') + r'''

Records: [[MOC Board 3 gimbal board]].
''', tags=['system'], aliases=['Board 3', 'Board 3 gimbal', 'Board 3 rev A'], kind='board', links=['VTVL avionics system', 'Load switch', 'Board 2 perception board', 'Board 3 rev B servo board'])

N('Board 3 rev B servo board', '10 Systems and Boards', r'''
> [!abstract] What it is
> VTVL "Board 3" rev B, the servo version that replaces the stepper [[Board 3 gimbal board]] (rev A). An [[STM32G431]] drives four standard hobby servos with one hardware timer channel each (PWM1..4 on TIM1-TIM4 CH1, buffered to 5 V), keeps the four remote [[AS5048A]] encoders, and takes CAN-FD and MOTOR_EN from [[Board 1]]. The servos run from their own 2S LiPo through an XT30 plug, a fuse, a reverse-blocking PFET and a buck to 6 V; nothing for the servos comes from Board 1's 5 V port ([[B3B B3B-002|B3B-002]]). 158 x 36 mm, 4 layers (JLC04161H-7628), all parts on top.

> [!success] Status (2026-11-14)
> Gates 1-5 closed by the review thread under bro's delegation, for board commit 66277e5. Ordering is bro's and is held until the airframe is final. Before ordering: pick the servo (stall current at 6 V of 3 A or less, [[B3B UNK-B01|UNK-B01]]), confirm the vane torque with Hunter/David, and get the mounting holes placed ([[B3B UNK-B03|UNK-B03]], [[B3B FND-B13|FND-B13]]). Records read from branch claude/project-thread-ixy8w2 until it merges.

## Why rev B exists
- **Why servos instead of steppers?** The rev A micro steppers hold about 0.05 N m; the MIT four-vane rig needed about 0.68 N m per vane on a smaller motor ([[B3 FND-308|FND-308]]). Standard servos give that class of torque from a stock part.
  - **Why their own battery?** Four stalled servos can pull several amps, more than Board 1's load-switched 5 V port allows for Board 3, so a servo fault cannot brown out the flight computer.
    - **Why a reverse-blocking FET on the XT30?** A reversed pack then shows as "nothing powers up", not damage ([[B3B UNK-B05|UNK-B05]]).
- **Why 2S only?** A 3S pack would conduct the SMBJ10A and exceed the buck's input range ([[B3B UNK-B02|UNK-B02]]).
- **Why keep the encoders and the MOTOR_EN veto?** Same reasons as rev A: Board 1 can stop the actuators without trusting Board 3 firmware, and the encoders report the real vane angle.

## Gates
''' + _gates('B3B') + r'''

Records: [[MOC Board 3 rev B servo board]].
''', tags=['system'], aliases=['Board 3 rev B', 'Board 3b', 'Board 3 servo'], kind='board',
  links=['VTVL avionics system', 'Board 3 gimbal board', 'Board 1'])

N('Board 2 rev B perception board', '10 Systems and Boards', r'''
> [!abstract] What it is
> VTVL "Board 2" rev B. The AI computer is a bought NVIDIA Jetson Orin Nano Super Developer Kit that sits beside this PCB ([[B2B DEC-251|DEC-251]], [[B2B DEC-252|DEC-252]]). The PCB is a supervisor and perception-battery switch board: an [[STM32G431]] runs the lidar (TF02-Pro, [[B2B DEC-260|DEC-260]]), is the CAN-FD link to [[Board 1]], and switches and measures the computer's own 4S LiPo. The camera and the thermal core plug into the computer, not into this board. 110 x 52 mm, 4 layers, same outline, holes and fab spec as rev A ([[B2B DEC-265|DEC-265]]).

![[board2b_top_copper.png]]
*Top copper of rev B (render from the repo).*

> [!success] Status (2026-11-30)
> Gates 1-5 closed by the review thread under bro's delegation, for release REL_279b764 (REL_6a8212e is superseded, do not order). Nothing is ordered; ordering is bro's, with one JLCDFM upload before paying. Gates 6-7 (bring-up, integration) not started. Rev A ([[Board 2 perception board]], release e9a55e2) stays valid as the test platform. Records read from branch claude/project-thread-287ypa until it merges.

## Battery path
J7 XT30 (battery) -> F1 5 A fuse -> Q2 reverse-polarity P-FET -> R30 10 mOhm shunt -> Q3 high-side switch with soft start -> J8 XT30 (computer) ([[B2B DEC-254|DEC-254]]).
- **Why its own battery?** The kit can draw 25 W; Board 1's 5 V port gives about 9 W at most. A 3S pack falls to 9 V at empty, right at the kit's minimum, so 4S ([[B2B DEC-253|DEC-253]]).
  - **Why does only the supervisor run from Board 1?** The MCU, CAN transceiver and lidar need about 0.43 A at 5 V ([[B2B REQ-B2B-001|REQ-B2B-001]]); the two supplies share ground at one place, this board.
- **Why is the TVS after the reverse FET?** A TVS ahead of Q2 would conduct on a reversed pack and blow the fuse every time ([[B2B DEC-255|DEC-255]]).
  - **Why no bulk capacitor at the battery plug?** A bulk capacitor at a battery connector rings to about twice the pack voltage on hot-plug ([[B2B DEC-255|DEC-255]]).
- **Why is the computer rail OFF with no firmware?** Rev A's Pi switch was fail-on; a 25 W load on a LiPo should not start just because the pack is plugged in. JP1 forces it on for bench work only ([[B2B DEC-258|DEC-258]]).
- **Why measure current on the high side?** It keeps the computer's ground solid; the INA180 gives 0.5 V/A into the STM32 ADC ([[B2B DEC-257|DEC-257]]).

## Where it differs from bro's list
No mechanical zoom (one fixed M12 lens, [[B2B DEC-261|DEC-261]]); sapphire window for the visible camera only, because sapphire blocks thermal IR ([[B2B DEC-262|DEC-262]]); the computer sends estimates and hazard flags over CAN-FD and Board 1 decides ([[B2B DEC-263|DEC-263]]). Bro can still overrule these.

## Gates
''' + _gates('B2B') + r'''

Records: [[MOC Board 2 rev B perception board]].
''', tags=['system'], aliases=['Board 2 rev B', 'Board 2b', 'Board 2 Jetson', 'Jetson perception board'], kind='board',
  links=['VTVL avionics system', 'Board 2 perception board', 'Board 1'])

N('Board 1', '10 Systems and Boards', r'''
> [!abstract] What it is
> The VTVL flight computer, "Board 1". 74 × 140 mm, 4 layers, about 195 parts, revision **r36** (REV-B). Teensy 4.1 in sockets; BMI088 IMU, ADXL375 high-g accel, BMP581 baro, MMC5983MA magnetometer, MAX-M10S GPS, RFM96W 433 MHz radio, two pyro channels, BQ25622 charger, TPS61088 5 V boost, TLV62569 3.3 V buck, two TPS2557 load switches, TJA1051T/3 CAN.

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
Top edge: CAN/power ports and load switches → left edge J_BOX1 → radio → sensors in the quiet middle → GPS at the right edge → pyro block middle-right → power converters at the bottom → Teensy lower-left. See [[Board 1 layout walkthrough]] and [[Placement by noise and function]].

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
- **Why was there a rework at all?** The autorouter treated power nets like signals ([[Autorouter blind spots]]). DRC passed, but the boost hot loop was 9 mm long and 5 A ran on 0.5 mm traces ([[B1 FND-001|FND-001]]).
  - **Why did DRC not catch it?** DRC checks legality (clearances, connections), not quality. See [[DRC passes is not the same as good]].
    - **Why does that matter for every board?** Every board since was checked against its datasheet layout section, not just DRC.

## Status (as of 2026-12-12)
**r37** was ordered and built by JLC (assembled). r35 and r36 must not be ordered (r35: holes outside the outline, [[B1 FND-024|FND-024]]). Pyro stays unpopulated or on 1 Ω dummy loads until an independent human reviewer checks the failure behaviour ([[B1 FND-016|FND-016]]).

### First bench bring-up, 2026-12-06
Executed by bro on the first JLC-assembled board, bench supply 4.20 V into J_BATT1, no battery (record `05_verification/bench_bringup_2026-12-06.md` on branch claude/board1-bringup-2026-12-06, PR still open).
- No shorts on J_BATT1 +, 5V_SYS or 3V3.
- 0.35 A with Teensy and radio removed; 0.45-0.47 A with Teensy 4.1 + RFM96W fitted. 5 V and 3.3 V present (exact values not recorded).
- Sensor ID check: BMI088 accel and gyro, ADXL375, BMP581, MMC5983MA and the GPS NMEA stream all PASS, 0 failures.
- **Open, not verified:** the 0.35 A idle current is higher than expected (suspected [[TPS61088]] forced-PWM at no load, not measured); rail voltages and ripple not recorded; radio, SD, buzzer, CAN, charger (4.35 V LiHV), GPS fix, SYNC, load switches and pyro not tested yet. J_BATT1 has temporary pins: replace them with a fused pigtail before any cell ([[B1 FND-035|FND-035]]).

### Next board (started 2026-12-12)
Bro approved a new, separate flight computer for a 3 in rocket (narrow rectangle on a sled, about 60 mm wide). r37 stays unchanged for the 4 in airframe. Sourcing rule for all new boards (bro, 2026-12-12): JLC assembles as much as possible, only true through-hole parts are hand-soldered, DigiKey/Mouser parts kept to a minimum, and if JLC lacks a part, ask them to substitute an equivalent instead of skipping it (on r37 they skipped about 10 resistors). No design files exist for it yet.

Order spec: 4 layers, 1.6 mm, JLC04161H-7628, 1 oz / 1 oz, ENIG, tented vias, stencil.

## Every record for this board
''' + recsec('B1'), tags=['board'], aliases=['VTVL Board 1', 'flight computer', 'Board 1 r36', 'Board 1 r37'], kind='board',
  links=['VTVL avionics system', 'Static test measurement box', 'Pelican case integration'])

N('Carrier v1', '10 Systems and Boards', r'''
> [!abstract] What it is
> The first static-test-box carrier PCB (routed 2026-11-02 with Freerouting, logo 2026-11-03). 2-layer, Teensy 4.1 plus breakout modules in sockets. **Boards arrived 2026-11-10** and bro is assembling v1.

![[carrier_v1_placement_map.png]]
![[carrier_v1_silk_logo.png]]

## What it carries
Teensy 4.1 (2 × 24 sockets), Olimex BB-ADS1220 (thrust), 4 × Adafruit MAX31856, 7.5k/15k pressure dividers with 10 nF caps on A0/A1, screw terminals (5 mm pitch: load cell 2+3 dovetailed, pressure, power), optional second ADS1220 socket, LP2985 5 V analog LDO footprint, AVDD select jumper, LEDs on pins 28-30.

## Bring-up so far (2026-11-10, minimal fit)
Teensy, ADS #1, 4 MAX, R1-R4, C6/C7, USB power, J4/J12/J13 bridged 1-2: ADS registers read back correctly at about 980 SPS, pressure and 5 V rail OK, T1 OK; T2-T4 show fault 0x02 until probes are fitted (expected: open thermocouple).

## Why v1 has no SYNC input
SYNC was agreed after v1 was ordered. The fix for v1 is a bodge wire from J1 pad 9 (Teensy pin 7) to a small opto perfboard ([[Box and Board 1 integration review|integration review]]). [[Carrier v2]] put it on the board.
''', tags=['board'], aliases=['carrier v1', 'v1 carrier'], kind='board', links=['Static test measurement box', 'Carrier v2', 'Carrier v3'])

N('Carrier v2', '10 Systems and Boards', r'''
> [!abstract] What it is
> Carrier v1 plus the Board 1 SYNC input: J19 JST-GH SM02B-GHS-TB → PC817C (U2) → Teensy pin 7 with a 10k pull-up and 10 nF (C9), an ISO netclass keeping B1_GND at least 0.8 mm from box copper. Built 2026-11-04, never ordered. Backed up 2026-11-08 (SHA256SUMS).

![[carrier_v2_top.png]]

## Why it was replaced by v3
The geometry check ([[Carrier v3]] `checks.py` on v2) found the load-cell pair ran 106/102 mm across both layers with vias, and both layers carried about 1.5 m of track each, so neither GND pour was a real plane ([[CV3 FND-01|FND-01]], [[CV3 FND-03|FND-03]]).
- **Why does a 100 mm analog trace matter?** The load cell gives 6.6 mV full scale; every mm of trace is antenna and every via a discontinuity ([[Critical analog track]]).
  - **Why does a cut-up ground hurt?** Return current has to detour around cuts, widening the loop that picks up noise ([[Return current path]]).
    - **Why is that worse for a 24-bit ADC?** At gain 128, 1 count is about $3.3/2^{23}/128 \approx 3$ nV referred to input, so microvolts of pickup are thousands of counts.
''', tags=['board'], aliases=['carrier v2', 'v2'], kind='board', links=['Carrier v1', 'Carrier v3', 'Optocoupler'])

N('Carrier v3', '10 Systems and Boards', r'''
> [!abstract] What it is
> The analog re-layout of the static test box carrier (2026-11-08). 150 × 100 mm, **2 layers** (bro's pick), B.Cu kept as a near-solid ground plane, ADS1220 #1 moved next to the load-cell terminal. Draft Gerbers r2 in `release_UNAPPROVED/`. **No gate closed, not ordered.**

![[carrier_v3_top.png]]
![[carrier_v3_bottom.png]]
![[carrier_v3_routing_plot.png]]

## Zones (left to right)
| Zone | Contents |
|---|---|
| Digital x 50-118 | Teensy, LEDs, LED header, SYNC opto block |
| Dividers x 117-135 | R1-R4, C6, C7 at the Teensy A0/A1 end |
| Power x 140-195 | J3 5 V in, D1, C1 (DNP), J5 battery, U1 LP2985 |
| Analog 1 x 160-200 | ADS1220 #1, C8, J8 load cell, J4 AVDD select, J20 shield jumper |
| Analog 2 x 120-146 | ADS1220 #2, D2 clamp, R5 |
| Thermocouple row y 127 | 4 MAX31856 |

## v2 → v3 in numbers
| Metric | v2 | v3 |
|---|---|---|
| Load-cell pair length | 106 / 102 mm, both layers, vias | **9.5 / 9.5 mm, F.Cu only, 0 vias** |
| Excitation AVDD_SEL | 109 mm, 0.47 mm from edge | 37.7 mm |
| B.Cu track (plane cuts) | 1569 mm | 214 mm |
| GND fill F / B | 0.81 / 0.76 | 0.53 / **0.89** |

## Why 2 layers and not 4
See [[CV3 DEC-01|DEC-01]] and [[4-layer carrier board]]. Nothing on the carrier is fast; the hard part is one low-level analog pair, and that is solved by placement (9.5 mm), not by layer count.

## Every record for this board
''' + recsec('CV3'), tags=['board'], aliases=['carrier v3', 'v3 carrier', 'the carrier', 'carrier board'], kind='board',
  links=['Static test measurement box', 'Carrier v2', 'Analog and digital zoning'])

N('LC1', '10 Systems and Boards', r'''
> [!abstract] What it is
> The launch controller PCB, LC1 (2026-11-12): the [[LC paper design]] turned into a real 4-layer 130 × 100 mm board, generated from a netlist written as code (`lc1/gen/design.py`). STM32G071RBT6, TPS26636 eFuse, 2 × AO3400A low side, BQ25886 2S charger, S-8252 pack protection, hardware sequencer (74HC4060 timer, 74LVC1G74 USED flip-flop, TLV7031 window comparator, two SN74LV21A AND gates), TPS3430 window watchdog, INA333 continuity amplifier, cabled Sharp display and WIZ850io Ethernet, a countdown dial and a view knob.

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
- **Countdown dial**: 12-way selector, positions 10/15/20/30/45/60 s, anything else refuses to arm ([[LC1 DEC-008|DEC-008]]).
- **View knob**: encoder paging thrust, pressure, loop resistance, battery ([[LC1 DEC-009|DEC-009]]).
- **Live thrust** from the static test box over UDP ([[LC1 UDP link]]).

## Status
Gate 5 in progress; **do not order** until bro closes it. Dummy loads only until an independent reviewer checks the fire path ([[LC1 FND-016|FND-016]]).

## Every record for this board
''' + recsec('LC1'), tags=['board'], aliases=['launch controller', 'LC1 board', 'LC1 PCB'], kind='board',
  links=['LC paper design', 'Dead bus fire path', 'Hardware sequencer', 'Static test measurement box'])

N('LC paper design', '10 Systems and Boards', r'''
> [!abstract] What it is
> bro's frozen submission for the Berk Aerospace Systems electrical-engineer exercise: a rechargeable rocket launch controller, delivered as a PDF built from a single number ledger, with a Monte Carlo of the timers, an exhaustive formal model of the sequencer, ngspice decks and simulated reviewer rounds. **Thesis: hardware owns energy and time; firmware owns information.**

![[lcp_fig_states.svg]]
![[lcp_fig_sequencer.svg]]
![[lcp_fig_timing.svg]]
![[lcp_fig_panel.svg]]
![[lcp_fig_schematic.svg]]
![[lcp_fig_mc.svg]]

## The thesis, three whys deep
- **Why should hardware own energy and time?** Because firmware can hang, reset or be wrong, and the one failure that matters (an unintended launch) must not depend on code being right.
  - **Why time as well as energy?** A switch that is "on" for too long dumps energy into a shorted loop; bounding the window in hardware (1.2-1.8 s) bounds the energy (see [[Fire window one-shot]]).
    - **Why then let firmware do anything?** Firmware is great at information: classifying continuity, showing state, logging. It is allowed to *deny* a fire, never to *cause* one alone ([[Cut set]]).

## How it was checked
- [[Number ledger]]: every printed number comes from `analysis/ledger.json`; a release gate fails if the PDF prints a number not in the ledger.
- [[Monte Carlo tolerance analysis]]: 10,000 runs of the timers.
- [[Formal model checking]]: exhaustive model of the sequencer and state machine with fault injection.
- [[Simulated design review]]: reviewer rounds 1-3 that produced D35-D72.

## Every record
''' + recsec('LCP'), tags=['board', 'design'], aliases=['paper design', 'Berk submission', 'launch controller paper design'],
  kind='board', links=['LC1', 'Launch controller state machine', 'Hardware sequencer'])

N('Pelican case integration', '10 Systems and Boards', r'''
> [!abstract] What it is
> Both [[Board 1]] and the static-test-box carrier live in **one Pelican case** on test day. Interior measured about 425 × 327 mm (16¾ × 12⅞ in); Board 1 is 74 × 140 mm, carrier 150 × 100 mm, so both fit with room.

## Rules that come from sharing a case
1. **Grounds never tie.** The only link is SYNC through an optocoupler ([[Galvanic isolation]]).
2. **Board 1 left of the carrier, rotated 180°**, so J_BOX1 faces carrier J19 and the GH lead is 80-100 mm.
3. **No USB to either Teensy on test day.** Two USB cables to one laptop would tie the grounds through the laptop ([[Ground loop]]). Box talks over Ethernet (transformer-isolated), Board 1 over radio.
4. **Radio antenna on an RP-SMA bulkhead**, about +10 dBm, so 433 MHz does not rectify into the ADS1220 front end.
5. **Pyro leads twisted, in their own gland**, away from load-cell and thermocouple cables.
6. About 25 mm height above Board 1 on M3 standoffs.

## Combined bench tests before the first live fire
1. No SYNC edges while Board 1 is unpowered, booting, reset.
2. One fire-command dry run gives exactly one sync in the box CSV.
3. No continuity between box GND and Board 1 GND or pyro negative.
4. Radio transmitting continuously: zero shift below about ±1 g.
5. Pyro dry fire into a dummy load: no spike on load cell or thermocouples.
6. 30 min closed case in the sun: no resets, files complete.
7. SYNC at J_SIG above 2.3 V when high with the box connected.
8. Board 1 bench current check.

Template to cut the tray: `/mnt/project-files/vtvl-avionics/case_layout_template.pdf` (print at 100 %, check the 100 mm bar).
''', tags=['system', 'integration'], aliases=['one Pelican case', 'case integration', 'Pelican case'], kind='system',
  links=['SYNC link Board 1 to box', 'Board 1', 'Carrier v3'])
