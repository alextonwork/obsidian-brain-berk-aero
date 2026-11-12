from core import C
F = '20 Concepts/Signals and isolation'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('Ground loop', F, r'''
A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). The loop has area and resistance, so any current or changing magnetic field through it makes a voltage *between the two grounds*, which then appears in series with the signal.''',
how=[r'''Two boards each have a ground. Connect a sensor wire and its ground between them, and also connect both to a laptop by USB: now there are two ground paths in parallel, a closed loop.''',
     r'''Current that belongs to one board (a pyro pulse, a boost converter's ripple) splits between the paths in inverse proportion to their impedance, so some of it flows through the *signal* ground wire.''',
     r'''That current times the wire's resistance and inductance is a voltage, $V = I R + L\,di/dt$, added directly to the measured signal. For a load cell with about 2 mV/V full scale, a few mV of ground shift is a large error.'''],
why=[r'''The static test box measures microvolt-level bridge signals while Board 1 dumps about 4 A through its pyro channels and LC1 dumps up to 4.8 A into an igniter.''',
     r'''If the grounds were joined, even 10 mΩ of shared wire at 4 A is 40 mV, thousands of times the load cell's resolution, so the thrust trace would show a spike exactly at ignition, the moment you care about.''',
     r'''So the systems are joined only through [[Galvanic isolation]]: an [[Optocoupler]] for SYNC and Ethernet magnetics for UDP. On test day the box talks to the laptop only over Ethernet and Board 1 only over radio, because two USB cables to one laptop would tie the grounds again.'''],
math=r'''Error voltage from a shared ground path of resistance $R_g$ and inductance $L_g$:
$$V_{err} = I_{share} R_g + L_g \frac{dI_{share}}{dt}$$
Example: 4 A pyro pulse, 10 mΩ shared wire: $V_{err} = 4 \times 0.010 = 40$ mV. The load cell signal at 1 kg is roughly $20\,800$ counts; the ADS1220 at gain 128 has an LSB near $2 \times 2.5/128/2^{24} \approx 2.3$ nV, so 40 mV is millions of LSB.''',
used=r'''- **Box ↔ Board 1:** no shared conductor. SYNC crosses through a PC817 on the box side ([[SYNC link Board 1 to box]]).
- **Box ↔ LC1:** only Ethernet, isolated by the RJ45 magnetics ([[LC1 UDP link]], [[LC1 DEC-014|DEC-014]]).
- **Test-day rule:** box ↔ laptop by Ethernet only; Board 1 ↔ laptop by radio only.
- Cable shields are grounded at one end only (the box end), so the shield is not a loop.''',
fails=r'''- A shared ground wire between pyro and analog systems → spikes, offsets and possibly resets at ignition.
- Two USB cables into one laptop → hidden ground tie through the laptop, defeating the isolation.
- Shield grounded at both ends over a long run → shield current, hum.''',
alts=['Split AGND and DGND planes'],
sources=['NASA-HDBK-4001A Electrical grounding architecture', 'Box and Board 1 integration review', 'LC1 UDP packet spec'],
see=['Galvanic isolation', 'Common impedance coupling', 'Chassis bond', 'Separation of measurement and firing'],
tags=['grounding', 'emc'], aliases=['ground loops', 'ground tie'], boards=[B1, CV, LC])

C('Galvanic isolation', F, r'''
**Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a magnetic field (transformer) or an electric field (capacitive isolator).''',
how=[r'''An isolator has an input side and an output side with an insulating barrier between them, rated in volts it can withstand.''',
     r'''The signal is converted to something that crosses an insulator: photons in a [[Optocoupler]], flux in Ethernet magnetics, or a modulated carrier across a capacitor.''',
     r'''Because no current can flow across the barrier, each side keeps its own ground, and ground currents on one side cannot reach the other ([[Ground loop]]).'''],
why=[r'''Board 1 and LC1 move amps; the box measures microvolts. Isolation keeps those currents apart.''',
     r'''It also limits damage: a fault on the pyro side can't put battery voltage onto the box's ADC.''',
     r'''And it means the systems can't share a fault, which is a safety argument for keeping firing separate from measurement ([[Separation of measurement and firing]]).'''],
used=r'''- **SYNC (Board 1 → box):** PC817 opto on the box's perfboard.
- **UDP (LC1 ↔ box):** Ethernet's transformer magnetics in the WIZ850io and the Teensy 4.1 Ethernet kit. *Not verified:* the PJRC magnetics' isolation rating.
- **Board 1 ↔ laptop:** radio only on test day.''',
fails='If any wire bypasses the barrier (a shared GND pin, a USB cable, a bonded case) the isolation is gone, silently. Check with a meter: no beep between the box GND and Board 1 GND (combined test list item 3).',
sources=['NASA-HDBK-4001A Electrical grounding architecture', 'Sharp PC817 datasheet', 'Box and Board 1 integration review'],
see=['Optocoupler', 'Ground loop', 'LC1 UDP link', 'SYNC link Board 1 to box'],
tags=['grounding', 'isolation'], aliases=['isolation', 'isolated', 'isolation barrier'], boards=[B1, CV, LC])

C('Optocoupler', F, r'''
An **optocoupler** (opto-isolator) is an LED and a phototransistor in one package, facing each other across a clear insulating gap. Current through the LED makes light, the light makes the transistor conduct. The figure of merit is the **current transfer ratio**, $CTR = I_C/I_F$.''',
how=[r'''Drive the LED with a forward current $I_F$ through a series resistor; it drops about 1.2 V.''',
     r'''Photons hit the phototransistor's base region and generate base current, so the collector can sink $I_C = CTR \cdot I_F$.''',
     r'''On the output side the transistor pulls a pull-up resistor's node low. It switches cleanly only if $CTR \cdot I_F$ exceeds the current the pull-up supplies, so the design is a margin calculation on the *minimum* CTR.'''],
why=[r'''It is the simplest way to send one edge across an isolation barrier ([[Galvanic isolation]]).''',
     r'''CTR varies widely between parts, falls with age and at low LED current, so you design on the minimum and buy a ranked part (PC817 rank B or C).''',
     r'''The output inverts (LED on → output low), so firmware looks for a falling edge.'''],
math=r'''$$I_F = \frac{V_{drive} - V_F}{R_s},\qquad I_{C,min} = CTR_{min}\, I_F,\qquad I_{pullup} = \frac{V_{cc}}{R_{pu}}$$
SYNC link: $I_F = (3.3-1.2)/1\,\text{k}\Omega = 2.1$ mA. At $CTR_{min} = 50\%$: $I_C \ge 1.05$ mA, against $3.3/10\,\text{k} = 0.33$ mA, so about **3× margin**. With rank B (130 %): $2.7$ mA, about **8×**; rank C (200 %): about **13×**.''',
used=r'''- Box side of [[SYNC link Board 1 to box]]: PC817 LED from J_BOX1 (via Board 1's 1 kΩ), transistor pulling Teensy pin 7 to GND against a 10 kΩ pull-up to 3V3.
- Ordered as PC817 **rank B or C** for the CTR margin.''',
fails=r'''- LED on a shared bus clamps the bus at ~1.2 V: this is exactly the SYNC bus clamp Board 1 caught, which would have hidden the pulse from Boards 2/3 (integration review round 3).
- Low CTR part + low LED current → output never pulls fully low → missed or jittery edges.''',
sources=['Sharp PC817 datasheet', 'Box and Board 1 integration review'],
see=['Galvanic isolation', 'SYNC link Board 1 to box', 'Pull-up resistor'],
tags=['isolation', 'component'], aliases=['opto', 'PC817', 'opto-isolator', 'CTR', 'current transfer ratio', 'PC817C'], boards=[B1, CV])

C('Pull-up resistor', F, r'''
A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low.''',
how=[r'''An open-drain or open-collector output can only pull low; the pull-up provides the high.''',
     r'''The resistor value trades speed (the line's capacitance charges through it, $\tau = RC$) against current wasted when the line is low ($V/R$).''',
     r'''On a safety line, a pull-down guarantees the *off* state when the driver is unpowered or in reset.'''],
why=[r'''Floating CMOS inputs read random values, and a floating gate can half-turn-on a MOSFET.''',
     r'''That is why every ARM-domain gate and enable on the launch controller has a 100 kΩ pull-down: an unpowered domain must hold both fire switches off.''',
     r'''And why Board 1's SYNC_MCU has a 100 kΩ pull-down: it must stay low through boot and reset so the box logs no false sync.'''],
used=r'''- Box: 10 kΩ to 3V3 on the opto output (pin 7).
- Board 1: 100 kΩ pull-down on SYNC_MCU; Boards 2/3 must not load SYNC with less than 10 kΩ.
- LC1: 100 kΩ pull-downs on every ARM gate; 10k pull-ups on the view-knob encoder; TPS3430 WDO open-drain with a pull-up to MAIN.''',
fails='A floating input on the fire path is the classic unintended-fire mechanism: a nearby edge capacitively couples onto the gate ([[Capacitive coupling]]).',
see=['Optocoupler', 'Hardware sequencer', 'Floating input'],
tags=['signals'], aliases=['pull-up', 'pull-down', 'pull-downs', 'pull-ups', 'pull down', 'pull up'], boards=[B1, CV, LC])

C('Floating input', F, r'''
A logic or ADC input that is connected to nothing (or to a high-impedance source that is off). Its voltage drifts with leakage and coupled noise, so it reads garbage.''',
how=[r'''A CMOS input is a capacitor to the gate oxide with almost no DC current.''',
     r'''With nothing driving it, picoamps of leakage and stray capacitance to nearby nets decide its voltage.''',
     r'''The ADS1220 behaves the same way: an unconnected AIN or REFN pin drifts until the ADC reads at a rail.'''],
why=[r'''This was one of the bench debugging lessons: a floating signal or REFN pin makes the ADC read rail.''',
     r'''It is also why the load cell's 5th shield wire is GND, not a signal.''',
     r'''And on the launch controller, it is why every gate has a pull-down ([[Pull-up resistor]]).'''],
used='Prototype P2 debugging (load cell), ADS1220 wiring checks, LC1 pull-down rule.',
see=['Pull-up resistor', 'ADS1220', 'Static test box prototype stages'],
tags=['signals', 'debugging'], aliases=['floating pin', 'floating pins', 'floating'], boards=[CV, LC])

C('SYNC link Board 1 to box', F, r'''
The one-wire time-alignment link from [[Board 1]] (VTVL flight computer) to the static test box. At the ignition command Board 1 sends a ~10 ms high pulse; the box's Teensy timestamps the edge with `micros()` and writes a `sync` flag into its CSV, so thrust and flight-computer logs can be lined up.''',
how=[r'''Board 1: SYNC_MCU is Teensy pin 3, 100 kΩ pull-down. One branch goes through 100 Ω to the J_SIG SYNC bus (Boards 2/3); a second branch goes through **1 kΩ** to **J_BOX1** (JST-GH 2-pin: 1 = SYNC_BOX, 2 = GND).''',
     r'''Box: a short twisted JST-GH lead goes to an opto perfboard; the PC817 transistor pulls Teensy pin 7 (carrier J1 pad 9) low against a 10 kΩ pull-up, so the box sees a falling edge ([[Optocoupler]]).''',
     r'''Firmware on the box accepts only 5-20 ms pulses and only while recording, but logs every edge. Two Teensy crystals drift about 20 ppm (≈10 ms in 10 min, typical), so the fire-event pulse aligns the burn much better than free-running clocks.'''],
why=[r'''Thrust (box) and attitude/pressure (Board 1) are logged by different clocks; without a common event you can only line them up by eye.''',
     r'''The pulse must cross between a pyro system and a microvolt measurement system, so it goes through an opto ([[Galvanic isolation]]).''',
     r'''It is not safety-critical: if the wire fails, logs can still be aligned from thrust onset. So the design favours simplicity over redundancy.'''],
math=r'''Clock drift over a session: $\Delta t = \text{ppm} \times 10^{-6} \times T = 20\times10^{-6} \times 600\ \text{s} = 12$ ms.
Opto margin: see [[Optocoupler]] (≈3× at CTR 50 %, ≥8× with rank B).''',
used=r'''- Integration rounds 1-4 (2026-11-04): series resistor 470 Ω → bus clamp discovered → split into 100 Ω bus branch + 1 kΩ box branch.
- LOGGER_RDY (box → Board 1) was dropped: Board 1 had no free pin. The laptop enforces "box recording" with a checklist line.
- Bench tests: no sync edges through power-up/reset; exactly one sync per dry fire; SYNC at J_SIG still > 2.3 V high with the box connected.''',
fails=r'''- Opto LED directly on the shared bus → bus clamped at 1.2 V → Boards 2/3 miss SYNC.
- No pull-down → SYNC floats during boot → false sync rows.
- Shared GND instead of opto → [[Ground loop]] into the load cell.''',
sources=['Box and Board 1 integration review', 'Sharp PC817 datasheet', 'JST GH series catalogue'],
see=['Optocoupler', 'Galvanic isolation', 'Pelican case integration', 'Board 1', 'Carrier v3'],
tags=['interface', 'integration'], aliases=['SYNC', 'SYNC pulse', 'SYNC link', 'J_BOX1', 'SYNC_BOX', 'SYNC_MCU'], boards=[B1, CV])

C('LC1 UDP link', F, r'''
The Ethernet/UDP protocol between the static test box and the launch controller [[LC1]] (draft v0.2, 2026-11-12). The box broadcasts thrust and pressure on **port 9000**; LC1 sends **log-only** FIRE events to the box on **port 9001**. LC1 acts on nothing it receives.''',
how=[r'''Static IPs on 192.168.50.0/24: laptop .1, box .2, LC1 .30 (WIZ850io W5500 module). No DHCP. Little-endian integers.''',
     r'''Box datagram = 28-byte header (magic `STB1`, version, mode, n_records, dgram_seq, tare, counts/N, counts/kPa, pressure zero) + N × 16-byte records (t_us, thrust counts, pressure counts, rec_seq, status) + CRC32. IDLE sends 10/s (each record the mean of ~100 samples); RECORDING sends 1 kHz samples in 50-sample datagrams (20/s, 832 B).''',
     r'''LC1 drops any datagram with a bad magic, version or [[CRC32]] and shows NO DATA after 0.5 s of silence. Its FIRE event (`LC1E`, FIRE_START/FIRE_END/ABORT, countdown, loop mΩ, CRC) is sent 3 times 20 ms apart, and the box logs it with its own t_us.'''],
why=[r'''bro wanted live thrust on the launch controller's knob display.''',
     r'''But a network message must never be able to fire: so the protocol is one-way for anything that matters. The box never sends LC1 a command, and LC1 has no code path that fires from the network.''',
     r'''Ethernet's magnetics give isolation for free, so the box and LC1 share no conductor ([[Galvanic isolation]]).'''],
math=r'''Datagram size in RECORDING: $28 + 50\times16 + 4 = 832$ B. Data rate $= 20 \times 832 \times 8 \approx 133$ kbit/s, about 0.13 % of 100 Mbit Ethernet.
Thrust in newtons $= (\text{counts} - \text{tare})/\text{counts\_per\_N}$.''',
used=r'''- [[LC1 DEC-007|DEC-007]] (link), [[LC1 DEC-006|DEC-006]] (W5500 as a cabled module on J14), [[LC1 DEC-009|DEC-009]] (view knob pages thrust/pressure/loop/battery).
- Spec is DRAFT; neither side has firmware yet; needs the carrier thread's check and bro's OK.''',
fails=r'''- If LC1 could act on received packets, a spoofed or corrupted packet becomes a fire path.
- Without a sequence number, lost datagrams would be invisible; without CRC, corrupted numbers would display as real thrust.
- Decimating instead of averaging in IDLE would alias vibration into the live view.''',
sources=['LC1 UDP packet spec', 'WIZnet WIZ850io docs', 'PJRC Teensy 4.1 pinout cards'],
see=['CRC32', 'Static IP addressing', 'Galvanic isolation', 'LC1', 'Static test measurement box'],
tags=['interface', 'network'], aliases=['UDP link', 'UDP', 'UDP spec', 'port 9000', 'W5500', 'WIZ850io'], boards=[LC, CV])

C('CRC32', F, r'''
A 32-bit **cyclic redundancy check**: the remainder of dividing the message (as a polynomial over GF(2)) by a fixed generator polynomial. The receiver recomputes it; any mismatch means the data changed in transit.''',
how=[r'''Treat the bytes as a long binary polynomial $M(x)$.''',
     r'''Compute $R(x) = M(x)\,x^{32} \bmod G(x)$ with the IEEE 802.3 polynomial $G = \texttt{0x04C11DB7}$ (bit-reversed `0xEDB88320` in zlib's table form).''',
     r'''Append $R$. Any single burst error of 32 bits or less is always detected, and random corruption slips through with probability about $2^{-32}$.'''],
why=[r'''UDP's own 16-bit checksum is optional in IPv4 and weak; the spec adds its own check end to end.''',
     r'''A wrong thrust number on the launch controller display is misleading at exactly the moment the operator is watching.''',
     r'''Using the zlib/802.3 variant means the laptop can check it with Python's `zlib.crc32` in one line.'''],
math=r'''$$R(x) = \left(M(x)\cdot x^{32}\right) \bmod G(x),\quad G(x) = x^{32}+x^{26}+x^{23}+x^{22}+x^{16}+x^{12}+x^{11}+x^{10}+x^8+x^7+x^5+x^4+x^2+x+1$$
Undetected-error probability for random corruption $\approx 2^{-32} \approx 2.3\times10^{-10}$.''',
used='Every box datagram (port 9000) and every LC1 event (port 9001) ends in CRC32 over all preceding bytes.',
sources=['LC1 UDP packet spec'],
see=['LC1 UDP link'],
tags=['network', 'math'], aliases=['CRC', 'cyclic redundancy check'], boards=[LC, CV])

C('Static IP addressing', F, r'''
Each device is given a fixed IP address by hand instead of asking a DHCP server. On the test stand there is no router, so a static scheme is the only one that always works.''',
how=[r'''Pick a private subnet: 192.168.50.0/24 (netmask 255.255.255.0).''',
     r'''Assign laptop .1, box .2, LC1 .30. The box broadcasts to .255 so any listener receives it.''',
     r'''With no gateway and no DHCP, a cable plugged in is a working link within a second.'''],
why=['No WiFi is allowed in the box (bro\'s requirement), and the field has no network infrastructure.', 'Fixed addresses make firmware and the laptop script trivial.', 'Broadcast means LC1 and the laptop can both listen without the box knowing who is there.'],
used='Box ≤100 m Cat6 to the laptop; LC1 on the same subnet (UDP spec v0.2).',
sources=['LC1 UDP packet spec', 'Static Test Box Main Design'],
see=['LC1 UDP link', 'Ethernet'],
tags=['network'], aliases=['static IPs', 'static IP', '192.168.50.x'], boards=[CV, LC])

C('Ethernet', F, r'''
Wired 10/100 Mbit networking over twisted pairs, with a transformer ("magnetics") at each end of every link.''',
how=[r'''Each pair carries a differential signal; the receiver looks only at the difference ([[Differential signal]]).''',
     r'''The magnetics couple the signal through a transformer, so the two ends' grounds are isolated (typically rated 1500 V) ([[Galvanic isolation]]).''',
     r'''The PHY in the Teensy 4.1 (DP83825I with the PJRC kit) or the W5500 module handles encoding; firmware just sends UDP datagrams.'''],
why=['It reaches 100 m, which puts the operator a safe distance from the motor.', 'It is isolated by construction.', 'It carries the full 1 kHz data stream with huge margin.'],
used=r'''Static test box (P5, blocked on the kit order), LC1 via WIZ850io on J14. Cat6 shielding not yet verified.''',
fails='Bad crimps or unshielded runs past the pyro leads cause dropped datagrams; the dgram_seq gap counter reveals them.',
sources=['PJRC Teensy 4.1 pinout cards', 'WIZnet WIZ850io docs'],
see=['LC1 UDP link', 'Static IP addressing'],
tags=['network', 'interface'], aliases=['Ethernet magnetics', 'RJ45', 'Cat6'], boards=[CV, LC])

C('CAN bus', F, r'''
**Controller Area Network**: a two-wire differential, multi-drop bus where every node can transmit, and collisions are resolved bit by bit without losing the winning message (arbitration). Board 1 uses it to talk to Boards 2 and 3.''',
how=[r'''Two wires, CAN_H and CAN_L. A dominant bit drives them apart (about 3.5 V and 1.5 V); a recessive bit lets them float together at about 2.5 V.''',
     r'''Each node's transceiver (Board 1: TJA1051T/3) converts the MCU's TX/RX logic to that differential pair. Because any node driving dominant overrides recessive, the node sending the lower ID wins arbitration while others back off.''',
     r'''The bus is a single line terminated at **both physical ends** with 120 Ω ([[CAN bus termination]]); the termination absorbs reflections and sets the recessive state.'''],
why=[r'''The VTVL vehicle has three boards that must share sensor data and commands reliably in a noisy, vibrating environment.''',
     r'''Differential signalling rejects common-mode noise from the boost converter and pyro currents ([[Common-mode voltage]]).''',
     r'''CAN has built-in CRC, acknowledgement and error confinement, so a failing node takes itself off the bus instead of jamming it.'''],
math=r'''Bit time at 1 Mbit/s = 1 µs. The signal travels about 0.2 m/ns in cable, so a 30 cm bus is 1.5 ns: far below the bit time, which is why a 2.3 mm CAN_H/CAN_L length mismatch on Board 1 is irrelevant ([[Electrical length]]).''',
used=r'''- Board 1 U10 TJA1051T/3, placed next to J_SIG1/J_SIG2. CAN_H/CAN_L 34/37 mm on F.Cu, no vias.
- Board 1 is mid-bus, so it has **no** termination; Boards 2/3 must each carry 120 Ω.
- Same transceiver as the CAN Pal bench modules ([[B1 DEC-002|DEC-002]]).''',
fails=r'''- Missing termination → reflections → bit errors at 1 Mbit.
- Termination on Board 1 as well as the ends → three 120 Ω in parallel = 40 Ω, too heavy a load for the drivers.
- Stubs too long → reflections.''',
sources=['VTVL Avionics architecture and interface spec', 'TI SCAA082A High speed layout guidelines'],
see=['CAN bus termination', 'Differential signal', 'Common-mode voltage', 'Board 2 perception board', 'Board 3 gimbal board'],
tags=['bus', 'interface'], aliases=['CAN', 'TJA1051T/3', 'TJA1051', 'CAN_H', 'CAN_L', 'CAN transceiver'], boards=[B1])

C('CAN bus termination', F, r'''
A 120 Ω resistor across CAN_H and CAN_L at **each of the two physical ends** of the bus, matching the twisted pair's characteristic impedance so edges are absorbed instead of reflected.''',
how=[r'''A signal edge travelling down a line sees the line's impedance $Z_0$ (about 120 Ω for twisted pair).''',
     r'''At an unterminated end the impedance jumps to infinity and the edge reflects back with the same polarity ($\Gamma = +1$).''',
     r'''With $R = Z_0$ at the end, $\Gamma = 0$: the edge is absorbed. Two ends in parallel also give the 60 Ω the drivers are specified for.'''],
why=['Reflections at 1 Mbit can flip a sampled bit.', 'Too much termination overloads the drivers; too little lets the recessive state float.', 'So only the two ends terminate: Board 1, in the middle, does not.'],
math=r'''$$\Gamma = \frac{R_L - Z_0}{R_L + Z_0}$$ With $R_L = 120\,\Omega = Z_0$: $\Gamma=0$. Bus load: $120 \parallel 120 = 60\,\Omega$ (correct); a third terminator gives $40\,\Omega$.''',
used='Board 1: none (mid-bus). Boards 2/3: 120 Ω each (requirement passed to their designs).',
see=['CAN bus', 'Reflection'],
tags=['bus'], aliases=['120 Ω termination', 'termination resistor', 'termination'], boards=[B1])

C('Reflection', F, r'''
When a fast edge on a transmission line meets a change of impedance, part of it bounces back. The size and sign are set by the reflection coefficient.''',
how=[r'''Every trace or cable has a characteristic impedance $Z_0$ set by its geometry ([[Microstrip impedance]]).''',
     r'''An edge travels at $v \approx c/\sqrt{\varepsilon_{eff}}$; at a mismatch $\Gamma = (Z_L - Z_0)/(Z_L+Z_0)$ of it returns.''',
     r'''It matters only when the line is long compared with the edge's rise distance ([[Electrical length]]).'''],
why=['GPS at 1.575 GHz has a wavelength of about 10 cm on FR-4, so even a few cm of mismatched trace matters.', 'CAN at 1 Mbit needs termination because cables are metres long.', 'Short SPI at a few MHz does not care.'],
used='GPS feed redesigned to 51 Ω ([[B1 FND-007|B1 FND-007]]); CAN termination at the bus ends.',
see=['Microstrip impedance', 'Electrical length', 'CAN bus termination', 'GPS antenna feed'],
tags=['rf', 'signal-integrity'], aliases=['reflections', 'reflection coefficient', 'impedance mismatch'], boards=[B1])

C('Common-mode voltage', F, r'''
The **average** voltage of a differential pair relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signal.''',
how=[r'''Noise coupling onto both wires of a tightly twisted or closely routed pair raises both equally: that is common-mode.''',
     r'''A differential receiver (CAN transceiver, instrumentation amplifier, ADS1220 PGA) subtracts the two inputs, rejecting the common part by its CMRR.''',
     r'''It only works inside the receiver's allowed common-mode range: outside it, the input stage saturates and rejection collapses.'''],
why=['The load cell output sits at about half the 5 V excitation with only mV of difference: the ADC must reject 2.5 V of common-mode.', 'The ADS1220 PGA has a limited input range at high gain, which is why its inputs must stay within the rails minus headroom.', 'The INA333 on LC1 measures a small ohmic drop riding on FIRE+ with the same idea.'],
math=r'''$$V_{CM} = \frac{V_+ + V_-}{2},\quad V_{diff} = V_+ - V_-,\quad \text{CMRR} = 20\log_{10}\frac{A_{diff}}{A_{CM}}$$
Load cell at 5 V excitation: $V_{CM} \approx 2.5$ V while $V_{diff} \le 2\,\text{mV/V}\times5 = 10$ mV.''',
used='Load cell into ADS1220 #1; CAN; INA333 continuity sense on LC1.',
see=['Differential signal', 'Instrumentation amplifier', 'Wheatstone bridge', 'CAN bus'],
tags=['analog', 'signals'], aliases=['common-mode', 'common mode', 'CMRR', 'common-mode rejection'], boards=[B1, CV, LC])

C('Common impedance coupling', F, r'''
Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance becomes a voltage in the other.''',
how=[r'''Circuit A's return current $I_A$ flows through a shared impedance $Z$.''',
     r'''That produces $V = I_A Z$ across the shared piece.''',
     r'''Circuit B's reference is on that same piece, so B sees $V$ added to its signal.'''],
why=['It is the mechanism behind [[Ground loop]] errors and behind plane splits forcing return current through narrow necks ([[Plane splits]]).', 'The cure is to not share: separate return paths by placement over a solid plane, or isolate.', 'That is why carrier v3 uses one solid GND with analog/digital zoning, not split planes joined at a point that everyone shares.'],
math=r'''$$V_B = I_A\,(R + j\omega L)$$ Example: a 1 nH via shared by a buck's 1 A, 10 ns edge: $V = L\,di/dt = 1\,\text{nH}\times 10^8\,\text{A/s} = 0.1$ V.''',
used='Carrier v3 [[CV3 DEC-03|DEC-03]] (one GND, zoning), Board 1 pyro current kept in its own block over In1, LC1 [[LC1 DEC-014|DEC-014]].',
sources=['NASA-HDBK-4001A Electrical grounding architecture', 'TI SCAA082A High speed layout guidelines'],
see=['Ground loop', 'Return current path', 'Solid ground plane', 'Analog and digital zoning'],
tags=['grounding', 'emc'], aliases=['shared impedance', 'common-impedance coupling'], boards=[B1, CV, LC])

C('Chassis bond', F, r'''
A deliberate connection between a circuit's ground and the metal enclosure or frame (chassis). It sets where the enclosure's potential sits and gives fault and RF currents a defined path.''',
how=['Pick one point where circuit ground meets the chassis.', 'Cable shields terminate to chassis at the entry point, at one end, so shield currents stay out of the signal ground.', 'Everything else is insulated from the chassis so no loop forms.'],
why=['NASA-HDBK-4001A frames grounding as an architecture: decide where each return goes, deliberately.', 'The Pelican case is plastic, so there is no chassis to bond; shields end at the box end only.', 'If a metal base plate is added for the two boards, it must bond at one point, or it will join the grounds the opto was meant to separate.'],
used='Shield grounded at the box end only; no chassis bond (plastic case). Flagged for any future metal base plate.',
sources=['NASA-HDBK-4001A Electrical grounding architecture'],
see=['Ground loop', 'Pelican case integration'],
tags=['grounding'], aliases=['chassis ground', 'shield ground', 'single-point ground'], boards=[CV, B1])

C('SPI', F, r'''
**Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one chip-select per device. The master clocks bits; the selected slave answers on MISO.''',
how=['The master pulls one CS low to select a device.', 'It toggles SCK; both sides shift one bit per edge (mode 0/1/2/3 sets the clock polarity and phase).', 'Devices not selected must release MISO (tri-state), or they fight on the shared line.'],
why=['It is fast (MHz) and simple, ideal for ADCs (ADS1220), thermocouple chips (MAX31856), IMUs and the LoRa radio.', 'Each device needs its own CS pin, which is why the box pin map has CS 2/3/4/5 for the four MAX31856 and 0/6 for the ADS1220s.', 'A device that does not release MISO breaks the bus, which is why Board 1 puts a 74LVC1G32 OR gate on the ADXL375 SDI, as ADI recommends.'],
used=r'''- Box: SPI bus 13/12/11 (SCK/MISO/MOSI) for four MAX31856 and two ADS1220.
- Board 1: sensors on SPI; RFM96W radio on SPI1 (`SPI1.setMISO(39)`); SPI runs 50-70 mm, fine at a few MHz.
- LC1: Sharp memory LCD and W5500 on cabled SPI.''',
fails='CS miswire → device never answers; on the MAX31856 a CS fault read 0.00 °C with fault 0x00 (bench lesson).',
sources=['TI ADS1220 datasheet', 'Analog Devices MAX31856 datasheet', 'PJRC Teensy 4.1 pinout cards'],
see=['I2C', 'Chip select', 'ADS1220', 'MAX31856'],
tags=['bus'], aliases=['SPI bus', 'SPI1', 'MISO', 'MOSI', 'SCK'], boards=[B1, CV, LC])

C('Chip select', F, r'''
The active-low line that tells one SPI device "you are being addressed". Every other device on the bus must ignore the clock and release MISO.''',
how=['Each device has its own CS GPIO.', 'Firmware drives it low for a transaction and high after.', 'A pull-up keeps it deselected through reset.'],
why=['A wrong CS pin means the device never responds, or two devices answer at once.', 'Bench lesson: Teensy pin 0 is ADS1220 CS, not GND.', 'MAX31856 CS miswire gives 0.00 °C with fault 0x00, which looks like a valid reading.'],
used='Box: TC CS 2/3/4/5, ADS1220 #1 CS 0, ADS1220 #2 CS 6. Board 1: BMP581 SPI_CS tied to VDDIO to force I2C mode.',
see=['SPI', 'MAX31856', 'ADS1220'],
tags=['bus'], aliases=['CS', 'CS pin', 'chip-select'], boards=[CV, B1])

C('I2C', F, r'''
A two-wire bus (SDA data, SCL clock), open-drain with pull-ups, where each device has a 7-bit address.''',
how=['Lines are pulled high by resistors; any device can pull low.', 'The master sends a start, the address and read/write, and each byte is acknowledged.', 'Speed is limited by the pull-ups charging the bus capacitance (100/400 kHz typical).'],
why=['It needs only two pins for many slow devices: charger, baro, magnetometer.', 'Addresses must be unique: BQ25622 0x6B, BMP581 0x46, MMC5983MA 0x30.', 'It is slow and capacitive, so it tolerates the autorouted sensor-area traces on Board 1.'],
used=r'''- Board 1: BQ25622 (set VREG 4.35 V at every boot), BMP581 (SPI_CS tied high for I2C), MMC5983MA. I2C runs under U8, checked it doesn't cross the SW pour.''',
fails='Missing pull-ups → bus never goes high. Running SDA/SCL across a switch node couples edges into the data.',
sources=['TI BQ25622 datasheet', 'Bosch BMP581 datasheet', 'MEMSIC MMC5983MA datasheet'],
see=['SPI', 'Pull-up resistor', 'BQ25622'],
tags=['bus'], aliases=['I²C', 'SDA', 'SCL', 'I2C bus'], boards=[B1])

C('GPS antenna feed', F, r'''
The RF trace from Board 1's u.FL connector (J_GPS1) to the MAX-M10S GPS module's RF_IN pin, plus the antenna bias network (L3/R8/C14) that powers an active antenna through the same coax.''',
how=[r'''The 1.575 GHz signal must see a constant 50 Ω from connector to pin, or part of it reflects ([[Reflection]]).''',
     r'''On a microstrip, impedance is set by trace width over the distance to the In1 ground plane ([[Microstrip impedance]]): 0.36 mm on JLC04161H-7628 (0.2104 mm prepreg, εr 4.4) gives 51.0 Ω.''',
     r'''The bias inductor feeds DC to the antenna's LNA while blocking RF from the supply; the trace was cut from 18.0 mm to 6.1 mm by moving the u.FL to the board edge next to U6.'''],
why=['GPS signals arrive below the noise floor; every dB lost to mismatch costs fix time.', 'The original 0.2 mm trace was about 67-68 Ω over 18 mm, a measurable mismatch at 1.5 GHz ([[B1 FND-007|FND-007]]).', 'Teardrops were skipped on GPS_RF_IN so the width stays constant.'],
math=r'''See [[GPS microstrip calculation]]: Hammerstad–Jensen gives $Z_0 = 51.0\,\Omega$ for $w=0.36$ mm, $h=0.2104$ mm, $\varepsilon_r=4.4$, 35 µm copper. Wavelength on the board $\lambda \approx c/(f\sqrt{\varepsilon_{eff}}) \approx 3\times10^8/(1.575\times10^9 \times 1.82) \approx 105$ mm, so 6.1 mm is $\lambda/17$.''',
used='Board 1 r36: 5.9 mm at 0.36 mm plus a 0.23 mm neck at the pin. No via fence added. Valid only if bro picks JLC04161H-7628 at order (UNK-003).',
fails='Wrong stackup at order → different h → impedance off by tens of Ω. Teardrops on RF → impedance bump.',
alts=['Coplanar waveguide'],
sources=['JLCPCB JLC04161H-7628 stackup data', 'TI SCAA082A High speed layout guidelines'],
see=['Microstrip impedance', 'JLC04161H-7628 stackup', 'Via fence', 'Reflection', 'GPS microstrip calculation'],
tags=['rf'], aliases=['GPS feed', 'GPS_RF_IN', 'GPS RF trace', 'u.FL', 'MAX-M10S'], boards=[B1])

C('LoRa radio link', F, r'''
Board 1's telemetry radio: an RFM96W (Semtech SX1276 LoRa) breakout at 433 MHz on SPI1, sending to a ground station that bridges to the laptop on 127.0.0.1:9002.''',
how=['LoRa spreads each symbol over a chirp, trading data rate for sensitivity, so it works at low power over long range.', 'The module talks SPI; firmware sets frequency, spreading factor and power.', 'Its antenna goes outside the Pelican case on an RP-SMA bulkhead.'],
why=['Board 1 must talk to the laptop without a cable on test day (radio only, to keep grounds isolated).', '433 MHz near an unshielded ADS1220 can rectify into a µV offset: test by logging zero load while the radio transmits continuously.', 'Licensed ham operation (boss licensed) allows +20 dBm, but callsign must be sent ≤10 min (FCC Part 97; not independently verified). Run +10 dBm on test day unless range needs more.'],
used='RFM96W VIN fed from 3V3_D, so its on-board regulator runs in dropout: check 3.2-3.3 V at the module before first transmit. Rows 25.4 mm apart (fixed from 26.67 mm).',
fails='RF rectification into the load cell; brown-out at TX bursts on a weak rail.',
sources=['Box and Board 1 integration review', 'VTVL Avionics architecture and interface spec'],
see=['Board 1', 'Galvanic isolation', 'Pelican case integration'],
tags=['rf', 'interface'], aliases=['RFM96W', 'LoRa', 'radio', '433 MHz'], boards=[B1])

C('Quadrature encoder', F, r'''
A rotary knob with two switch outputs (A and B) 90° out of phase. The order in which they change tells the direction; the count of changes tells how far.''',
how=['Each detent closes and opens A and B in a Gray-code sequence 00→01→11→10.', 'Firmware (or a timer peripheral) decodes the sequence into ±1 steps.', 'Pull-ups (10k on LC1 J11) set the open state; an RC or software debounce removes contact bounce.'],
why=['bro asked for "a knob to display load cell and forces".', 'It pages the display: thrust (N and kgf), pressure, loop resistance, battery.', 'It is information only: no knob or display path can affect the fire path ("firmware owns information").'],
used='LC1 J11 VIEW KNOB with push switch, [[LC1 DEC-009|DEC-009]].',
see=['LC1', 'LC1 UDP link', 'Countdown dial'],
tags=['interface', 'ui'], aliases=['view knob', 'encoder', 'rotary encoder'], boards=[LC])

C('Countdown dial', F, r'''
LC1's 12-position selector that sets the firmware countdown: positions 1-6 are 10, 15, 20, 30, 45 and 60 s, read as an analog voltage from a resistor ladder; positions 7-12 and an open wiper read INVALID and firmware refuses to arm.''',
how=[r'''Seven 4.7 kΩ resistors in series form a ladder; the dial's wiper picks a tap, giving one of several distinct voltages on DIAL_ADC ([[Voltage divider]]).''',
     r'''Firmware maps each voltage band to a position; any voltage between bands, or the open-wiper reading, is INVALID.''',
     r'''The hardware floor is independent: COUNT_OK cannot rise before 8.3 s of continuous press no matter what the dial says ([[Fire window one-shot]], [[Hardware sequencer]]).'''],
why=['bro picked "Countdown dial, 10 s minimum" on 2026-11-12.', 'A ladder needs one ADC pin instead of four digital pins.', 'Making every unused position INVALID means a broken wire can never be read as a short countdown.'],
math=r'''Tap $k$ of an $n$-resistor ladder of equal $R$ across $V_{ref}$: $V_k = V_{ref}\,k/n$. With $n=7$: steps of $3.3/7 \approx 0.47$ V, easily separable by a 12-bit ADC (0.8 mV LSB).''',
used='LC1 J12, [[LC1 DEC-008|DEC-008]]; R102-R108 4.7k.',
see=['Voltage divider', 'Hardware sequencer', 'Launch controller state machine', 'LC1'],
tags=['interface', 'ui', 'safety'], aliases=['dial', 'countdown selector', 'DIAL_ADC'], boards=[LC])

C('Memory LCD', F, r'''
A Sharp memory-in-pixel LCD: each pixel holds its state in a tiny SRAM cell, so the display is reflective, needs no backlight and draws microwatts while static.''',
how=['Firmware writes lines over SPI.', 'Pixels stay set without refresh; a periodic VCOM toggle prevents DC damage to the liquid crystal.', 'It reads like paper in sunlight; lamps cover low light.'],
why=['Launch controllers are used outdoors in sun where backlit LCDs wash out.', 'Very low power on a 2S pack.', 'As a cabled module (Adafruit 4694) it adds no fine-pitch FPC to the PCB.'],
used='LC1 J13 DISPLAY, Adafruit 4694 2.7 in, [[LC1 DEC-006|DEC-006]].',
sources=['Adafruit 4694 Sharp memory display'],
see=['LC1', 'Quadrature encoder'],
tags=['ui'], aliases=['Sharp memory LCD', 'display', 'Adafruit 4694'], boards=[LC])

C('Status lamps', F, r'''
LC1's twelve front-panel LEDs in one row, in panel order: POWER, CHG, ARMED, HOT, SAFE, CONT green, CONT red, READY, HOLD, COUNTDOWN, ABORT, FAULT.''',
how=['Four are hardware-driven: POWER (MAIN rail), ARMED (ARM rail), HOT (FIRE+ above about 4.5 V) and CHG (charger STAT).', 'Seven are firmware-driven state lamps (CONT is bicolour, so eight LEDs).', 'They sit on the board edge so light pipes line up with one panel row.'],
why=['Hardware lamps tell the truth even if firmware is wrong: if HOT is lit, the terminals are live, whatever the display says.', 'This follows "hardware owns energy, firmware owns information".', 'Lamps work in low light where the reflective display does not.'],
used='LC1 D1-D20, [[LC1 DEC-016|DEC-016]], paper design changes item 5.',
see=['LC1', 'Memory LCD', 'Launch controller state machine'],
tags=['ui', 'safety'], aliases=['lamps', 'HOT lamp', 'LEDs', 'lamp row'], boards=[LC, LP])
