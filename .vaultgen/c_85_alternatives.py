from core import A
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

A('15 A eFuse that never limits',
  'Use an eFuse whose current limit (about 15 A) sits far above any fire current, so it acts only as a switch and a short-circuit cut-off.',
  r'''Igniters need about 2 A. A limit at 15 A never acts in normal use, so every part downstream (key and ABORT contacts, fuse, shunt, low-side FET, pack protection) must then be rated for 15 A pulses. The LC paper's parts review sized two FETs and the S-8252AAE for that earlier 15 A choice ([[LCP D38]]); a 5 A-class limit let one FET stay under 80 °C and the pack trip only above 15.8 A.''',
  r'''A 5 A-class limit: TPS259470L at about 4.8 A in the paper ([[LCP D23]]), TPS26636 at 4.81 A on LC1 ([[LC1 DEC-002|DEC-002]]). In a low-resistance loop it limits only for the milliseconds the bridge takes to burn; a loop that stays shorted ends in thermal shutdown and latch-off.''',
  context='Loads that genuinely need high current (motor drives, many parallel igniters), where current limiting would starve the load.',
  boards=[LP, LC], sources=['TI TPS2663x eFuse datasheet', 'Berk launch controller paper design'], see=['eFuse', 'Current limiting', 'eFuse limit dissipation calculation'])

A('TPS259470L eFuse',
  'The paper design\'s original high-side eFuse (TI TPS25947 family, R_ILM 698 Ω, about 4.8 A).',
  r'''Its dual exposed-pad land pattern could not be verified for KiCad, and a wrong thermal pad on the fire switch is a real risk ([[LC1 DEC-002|DEC-002]]).''',
  r'''[[TPS26636]] (HTSSOP-20) with a KiCad symbol and footprint and the same active current limit. Cost: RON 30-53 mΩ, about 2 % of fire-current margin.''',
  context='If a verified footprint becomes available; it stays the paper design\'s part of record.',
  boards=[LP, LC], sources=['TI TPS2663x eFuse datasheet'], see=['eFuse', 'TPS26636', 'Land pattern verification'])

A('Relay and MCU launch controller',
  'The common hobby design: a microcontroller runs the countdown and closes a relay (or one MOSFET) that connects the battery to the igniter.',
  r'''Every failure of the MCU (bug, reset glitch, stuck pin) or of the single switch (welded relay, shorted FET) is a direct path to the igniter: a first-order [[Cut set]]. The LC paper's D1 keeps the dead-bus architecture because it "removes every first-order path to the initiator that a relay-and-MCU design has".''',
  r'''[[Dead bus fire path]]: two series switches with separate enables from a [[Hardware sequencer]], key and ABORT in the fire path, firmware only supplies information. Formal search: no first-order cut set.''',
  context='Low-energy model rocketry with a physical safety key and short leads, where simplicity matters more and range rules accept it.',
  boards=[LP, LC], sources=['Berk launch controller paper design', 'NAR safety codes'], see=['Dead bus fire path', 'Formal model checking', 'Cut set'])

A('3S pack for the launch controller',
  'Use a three-cell (11.1 V nominal, 12.6 V full) Li-ion pack instead of 2S.',
  r'''2S already gives a worst-case cold, low-battery fire current above the all-fire budget (2.18 A vs 2.0 A). 3S roughly doubles eFuse dissipation in current limit (47 W vs 25 W at the low-loop corner) and needs a buck-boost charger instead of a simple 5 V boost charger ([[LCP D24]]).''',
  r'''2S1P 18650 ([[Li-ion 2S pack]]) with the BQ25886 boost charger.''',
  context='Very long leads or multiple igniters in series, where 2S cannot reach all-fire current.',
  boards=[LP, LC], sources=['Berk launch controller paper design'], see=['Li-ion 2S pack', 'Fire current worst case calculation', 'eFuse limit dissipation calculation'])

A('2S battery for Board 1',
  'Run the VTVL flight computer from a 2S pack and buck down to 5 V and 3.3 V instead of boosting from 1S.',
  r'''The VTVL vehicle's battery is a 1S LiHV (the BETAFPV Lava II), the BQ25622 charges 1S from USB directly, and the airframe budget favours one small cell. A 2S pack would need a 2S charger and balance, and a different connector in the vehicle.''',
  r'''1S LiHV → [[BQ25622]] power path → [[TPS61088]] boost to 5 V, [[TLV62569]] buck to 3.3 V. The cost is the boost's large input current (5-7 A) and the layout care it needs.''',
  context='If Board 1 had to drive servos or higher-voltage loads, or if boost layout problems could not be fixed.',
  boards=[B1], sources=['VTVL Avionics architecture and interface spec'], see=['Boost converter', 'LiHV cell', 'Battery current vs BATFET limit'])

A('Linear regulator for 5 V from 1S',
  'Make 5 V from the single cell with a linear regulator.',
  r'''Impossible: a linear regulator can only drop voltage, and the cell is 3.3-4.35 V, below 5 V.''',
  r'''A [[Boost converter]] (TPS61088).''',
  context='Only when the source is above the output plus dropout, and the current is small ([[LDO]]).',
  boards=[B1], see=['Boost converter', 'LDO', 'Dropout voltage'])

A('LDO for the 3.3 V rail',
  'Make Board 1\'s or LC1\'s 3.3 V with an LDO instead of a buck.',
  r'''On LC1, 8.4 V → 3.3 V linearly wastes over 60 % of the power, draining the pack and heating the board. On Board 1 the efficiency gap is smaller, but the 3.3 V load includes the radio's transmit bursts and GPS.''',
  r'''Bucks: [[TLV62569]] (Board 1), [[TPS62177]] (LC1), with a ferrite-filtered branch for analog on Board 1. LDOs are kept for the small, quiet rails: [[LP2985]] (carrier analog 5 V), [[TPS70933]] (LC1 ARM rail).''',
  context='Small currents or where switching noise is unacceptable.',
  boards=[B1, LC], see=['Buck converter', 'LDO', 'LDO dissipation calculation'])

A('ADP7118 low-noise LDO',
  'An ultra-low-noise, high-PSRR LDO class (e.g. ADI ADP7118) for the carrier\'s analog 5 V rail.',
  r'''The load cell is read ratiometrically, so supply noise and drift common to excitation and reference cancel in the ratio ([[Ratiometric measurement]]). The rail carries about 17 mA. A premium LDO would add cost and a new footprint for little measurable gain (Claude's reasoning; not tested on the bench).''',
  r'''[[LP2985]]-5.0 with C5 = 4.7 µF for stability ([[CV3 FND-12|FND-12]]).''',
  context='Non-ratiometric precision measurements, or references fed from the rail.',
  boards=[CV], see=['LDO', 'Ratiometric measurement', 'LP2985'])

A('4-layer carrier board',
  'Make carrier v3 a 4-layer board with internal ground and power planes.',
  r'''About 2-3× the JLC board cost and none of the carrier's signals is fast. The hard problem (one low-level analog pair) was solved by placement: 9.5 mm traces on F.Cu with a solid B.Cu ground ([[CV3 DEC-01|DEC-01]], bro's pick).''',
  r'''2-layer, B.Cu kept as a continuous GND plane, signals on F.Cu, B.Cu only for short hops and never in the analog zones ([[CV3 DEC-02|DEC-02]]). Result: bottom layer 89 % ground (was 76 %).''',
  context='Fast digital or RF on the carrier, or if placement could not keep the analog pair short.',
  boards=[CV], sources=['ECSS-Q-ST-70-12C Design rules for PCBs', 'TI SCAA082A High speed layout guidelines'], see=['Solid ground plane', 'Stackup', 'Carrier v3'])

A('Split AGND and DGND planes',
  'Cut the ground plane into an analog part and a digital part, joined at one point (often under the ADC).',
  r'''The ADS1220 modules each have one GND pin, so a split would force digital return current across the join or make the module straddle it. A split also forces any trace crossing it to return the long way round, creating loop area ([[Plane splits]], TI SCAA082A). The carrier v3 decision is one GND net with zoning ([[CV3 DEC-03|DEC-03]]).''',
  r'''One solid ground; analog on the right, Teensy and digital on the left, thermocouples on the bottom row ([[Analog and digital zoning]]).''',
  context='Mixed-signal boards with true separate analog and digital grounds on the converter, and strict routing discipline so nothing crosses the split.',
  boards=[CV, B1], sources=['TI SCAA082A High speed layout guidelines', 'ECSS-Q-ST-70-12C Design rules for PCBs', 'NASA-HDBK-4001A Electrical grounding architecture'], see=['Solid ground plane', 'Plane splits', 'Analog and digital zoning', 'Ground loop'])

A('Long shielded pair to the ADS1220',
  'Keep the ADS1220 module next to the Teensy and run the load-cell signal to it as a long (shielded or guarded) pair.',
  r'''That was carrier v2: 106/102 mm on both layers with vias ([[CV3 FND-01|FND-01]]). Every mm is pickup and thermocouple-EMF opportunity, and a PCB "shield" is never as good as just being short.''',
  r'''Move the ADC to the load-cell terminal: AIN1/AIN2 are 5-7 mm from J8, F.Cu only, no vias ([[CV3 DEC-05|DEC-05]]). The long run is SPI, which is digital and robust.''',
  context='When the sensor must be far from the converter (then use a twisted shielded cable, not a PCB trace).',
  boards=[CV], sources=['ECSS-Q-ST-70-12C Design rules for PCBs'], see=['Critical analog track', 'Load cell', 'ADS1220'])

A('Move load switches to the bottom edge',
  'Rework option (b) in the Board 1 audit: put the TPS2557 load switches and J_PWR ports at the bottom edge next to the boost, so the 5 V run is short.',
  r'''It changes the case cabling (ports move), and the alternative fixed the same problem: wide copper for 5V_SYS and switches next to their ports. The original problem was 107 mm of thin trace to the ports ([[B1 FND-002|FND-002]]).''',
  r'''Kept the ports where the harness expects them; widened the 5 V path and placed the switches 8.6 mm from their ports.''',
  context='A fresh layout with no fixed harness.',
  boards=[B1], see=['Load switch', 'IR drop', 'Power pours'])

A('Thermal relief everywhere',
  'Use thermal-relief spokes on every pad connected to a pour, SMD included.',
  r'''Spokes add resistance and inductance. SMD pads are reflowed, so heat sinking into the plane is not a soldering problem, and power pads need solid connections. Spokes also produce starved-thermal DRC errors where tracks cut them ([[Starved thermal relief]]).''',
  r'''SMD solid, THT with thermal relief (they are hand soldered with an iron, which a solid plane would heat-sink away).''',
  context='All-THT boards hand-soldered with a small iron.',
  boards=[B1, CV], see=['Thermal relief', 'Starved thermal relief', 'Hand soldering'])

A('Untented vias per ECSS',
  'Leave vias uncovered by solder mask, as ECSS-Q-ST-70-12C prefers for space (no trapped contaminants under mask).',
  r'''For hand assembly, exposed vias next to pads invite solder bridges, and the board will not see vacuum. The carrier records tenting as a deviation rather than complying ([[CV3 DEV-01|DEV-01]]).''',
  r'''[[Tented via]]s by default.''',
  context='Flight hardware for vacuum, where outgassing and trapped flux matter.',
  boards=[CV, B1], sources=['ECSS-Q-ST-70-12C Design rules for PCBs'], see=['Tented via', 'Solder mask'])

A('Coplanar waveguide for GPS',
  'Route the GPS feed as grounded coplanar waveguide (signal with ground pour on both sides) instead of plain microstrip.',
  r'''At 6.1 mm long (λ/17) the feed is too short for the difference to matter, and microstrip is simpler to calculate against the JLC stackup (51.0 Ω at 0.36 mm). No via fence was added.''',
  r'''[[Microstrip impedance|Microstrip]] at 0.36 mm over In1 ([[B1 DEC-004|DEC-004]]).''',
  context='Longer RF runs, or where a pour must run close to the trace anyway.',
  boards=[B1], see=['Coplanar waveguide', 'GPS antenna feed', 'Via fence'])

A('TCAN1042V CAN transceiver',
  'TI TCAN1042V, a common CAN FD transceiver, for Board 1.',
  r'''Board 1 uses the TJA1051T/3 because the CAN Pal bench modules use the same chip, so bench tests transfer directly ([[B1 DEC-002|DEC-002]]).''',
  r'''[[CAN bus|TJA1051T/3]].''',
  context='If CAN FD or a different supply arrangement were needed.',
  boards=[B1], see=['CAN bus'])

A('Single 2.2 Ω pyro limiter',
  'One 2.2 Ω 2512 resistor per pyro channel, as the original Board 1 spec said ("2.2 Ω 3 W pulse 2512").',
  r'''About 34 W for 50 ms is about 12 % margin on the CRM2512 pulse curve (39 W at 50 ms) and fails outright for the CRCW-HP ([[B1 FND-006|FND-006]]). The other option, one part with a 20 ms firmware limit (1.8× margin), depends on firmware and on the e-match firing in 20 ms.''',
  r'''2× CRM2512-JW-4R7ELF in parallel (2.35 Ω), 16.8 W each, about 2.3× margin ([[B1 DEC-001|DEC-001]]).''',
  context='Shorter pulses (fast initiators with a hardware time limit).',
  boards=[B1], sources=['Bourns CRM2512 datasheet'], see=['Pyro current limiting resistor', 'Pulse power rating'])

A('HASL surface finish for Board 1',
  'Order Board 1 with JLC\'s default lead-free HASL.',
  r'''Uneven solder domes on fine-pitch LGA/QFN pads under a stencil ([[B1 FND-021|FND-021]]).''',
  r'''[[ENIG]] (bro's call), accepting the black-pad risk.''',
  context='Through-hole and coarse SMD boards like the carrier.',
  boards=[B1], sources=['Sood Building reliable PCBs lessons learned'], see=['Surface finish', 'HASL', 'ENIG'])

A('1 µF film timing capacitor',
  'The paper design\'s fire-window capacitor: 1 µF film, ±20 %, with R_W 2.15 MΩ.',
  r'''Out of stock at LCSC and ±20 %. bro asked for in-stock parts arriving before month end ([[LC1 DEC-018|DEC-018]]).''',
  r'''220 nF C0G 5 % (KEMET, 1210) with R_W 9.76 MΩ and a BAS116 low-leakage discharge diode: nominal 1.49 s, worst case 1.37-1.73 s.''',
  context='When available; film caps also have very low leakage and no DC-bias loss.',
  boards=[LP, LC], sources=['KEMET C0G MLCC catalog'], see=['Fire window one-shot', 'C0G dielectric', 'Fire window calculation'])
