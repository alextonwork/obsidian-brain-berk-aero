from core import C
F = '20 Concepts/Power'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('Boost converter', F, r'''
A switching regulator that makes an output voltage **higher** than its input by storing energy in an inductor while a low-side switch is on, then releasing it into the output (through a diode or a synchronous switch) when the switch turns off.''',
how=[r'''The low-side switch closes: the input voltage sits across the inductor, so its current ramps up ($di/dt = V_{in}/L$) and energy $\tfrac12 L i^2$ builds in the magnetic field.''',
     r'''The switch opens: the inductor resists any change in current, so its voltage flips and adds to $V_{in}$, pushing current through the high-side switch into the output capacitor. In steady state the volt-seconds across the inductor balance over one cycle, which fixes the ratio $V_{out}/V_{in} = 1/(1-D)$.''',
     r'''A controller (here the TPS61088's peak-current-mode loop) adjusts the duty cycle $D$ every cycle to hold the feedback pin at its reference; the compensation network sets how fast it reacts without oscillating ([[Compensation network]]).'''],
why=[r'''[[Board 1]] runs from one LiHV cell (3.3 to 4.35 V) but the Teensy, Boards 2/3 and the CAN bus need 5 V, so the voltage must go *up*.''',
     r'''A linear regulator cannot raise voltage at all, and charge pumps cannot deliver 3 A, so an inductor-based boost is the only practical choice.''',
     r'''Because the input current is pulsed and large (about 6.7 A peak at 3.3 V in, 3.1 A out), the layout of its loops decides whether it works, heats up or radiates ([[Hot loop]]).'''],
math=r'''Ideal conversion ratio and input current:
$$\frac{V_{out}}{V_{in}} = \frac{1}{1-D},\qquad I_{in} = \frac{V_{out} I_{out}}{\eta V_{in}}$$
Worked example (Board 1, worst case $V_{in}=3.3$ V, $V_{out}=5.0$ V, $I_{out}=3.1$ A, $\eta \approx 0.9$):
$$D = 1-\frac{3.3}{5.0} = 0.34,\qquad I_{in} = \frac{5.0 \times 3.1}{0.9 \times 3.3} \approx 5.2\ \text{A}$$
Inductor ripple (1 µH, 600 kHz): $\Delta i = \frac{V_{in} D}{L f} = \frac{3.3 \times 0.34}{1\,\mu\text{H}\times 600\,\text{kHz}} \approx 1.9$ A, so the peak is $5.2 + 1.9/2 \approx 6.2$ A (the audit used 6.7 A with a margin). See [[Boost converter current calculation]].''',
used=r'''- **Board 1 U9 TPS61088**: 5.0 V / 3.1 A from VSYS, forced PWM (MODE = GND), 600 kHz, R_ILIM 56.2k, 1 µH XAL4020-102, three 22 µF 16 V output caps. See [[TPS61088]].
- The first layout failed the datasheet's layout rules ([[B1 FND-001]]); the rework put the output caps 1.8/4.1/6.4 mm from VOUT on one copper bar.
![[board1_power_before.png]]
![[board1_power_after.png]]''',
fails=r'''- Output caps far from the pins → the switched current loop is large → ringing on SW, radiated noise, and voltage spikes that can exceed the IC's ratings.
- Thin traces → $I^2R$ heating and voltage drop ([[IR drop]]).
- Inductor saturates → inductance collapses, current spikes to the current limit ([[Inductor saturation]]).
- Too little output capacitance after DC bias → more ripple and a less stable loop ([[MLCC DC bias derating]]).''',
alts=['Linear regulator for 5 V from 1S', '2S battery for Board 1'],
sources=['TI TPS61088 datasheet', 'TI SLVA773 Five steps to a good boost layout'],
see=['Hot loop', 'Switch node', 'Inductor saturation', 'Forced PWM mode', 'Buck converter', 'Power path charger'],
tags=['power', 'converter'], aliases=['boost', 'boost regulator', 'step-up converter'], boards=[B1])

C('Buck converter', F, r'''
A switching regulator that makes a **lower** output voltage: a high-side switch chops the input, and an LC filter averages the chopped waveform to $V_{out} = D\,V_{in}$.''',
how=[r'''The high-side switch connects the inductor to $V_{in}$; current ramps up into the load and output cap.''',
     r'''The switch opens and the low-side switch (or diode) carries the inductor current as it ramps down; the average inductor voltage over a cycle is zero, so $V_{out} = D\,V_{in}$.''',
     r'''Here the pulsed current is on the **input** side, so the input capacitor and its ground connection form the hot loop ([[Hot loop]]); the Bhargava paper shows that a flat, one-layer input loop over a plane radiates least.'''],
why=[r'''Sensors, GPS and radio need 3.3 V from a 3.3-4.35 V cell (Board 1) or from a 6-8.4 V pack (LC1).''',
     r'''A buck wastes far less than an LDO at large drops: LC1's 8.4 V to 3.3 V in an LDO would waste over 60 % of the power.''',
     r'''But a buck makes switching noise, so on Board 1 the analog sensors get a ferrite-filtered branch (3V3_A) instead of the raw output.'''],
math=r'''$$V_{out} = D\,V_{in},\qquad \Delta i_L = \frac{(V_{in}-V_{out})\,D}{L f}$$
TLV62569 feedback: $V_{out} = 0.6\,\text{V}\,(1 + R_{top}/R_{bot})$, giving 3.32 V on Board 1.''',
used=r'''- **Board 1 U11 [[TLV62569]]**: 3V3_D for GPS, radio; ferrite to 3V3_A for sensors. Input cap C21 2.6-2.8 mm away on the same F.Cu ground; output caps C22/C23 pulled in during REV-B.
- **LC1 U3 [[TPS62177]]**: MAIN 3.3 V from the 2S pack; input cap at VIN/GND (DEC-013); output cap moved from 10.9 to 3.1 mm (DEC-021).''',
fails='Input cap far away → large hot loop → EMI and input spikes; feedback divider near SW → noisy regulation.',
alts=['LDO for the 3.3 V rail'],
sources=['Bhargava 2011 Buck converter EMI reduction by layout', 'TI TPS62177 buck datasheet'],
see=['Boost converter', 'LDO', 'Ferrite bead', 'Analog and digital supply split'],
tags=['power', 'converter'], aliases=['buck', 'step-down converter', 'buck regulator'], boards=[B1, LC])

C('LDO', F, r'''
A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low dropout" means it keeps regulating with only a small difference between input and output.''',
how=[r'''An error amplifier compares a divided-down output against an internal reference.''',
     r'''It drives the pass transistor's gate (or base) so the transistor's resistance makes exactly $V_{in} - V_{out}$ across it.''',
     r'''The loop needs an output capacitor of the right value and ESR to stay stable; that requirement is in the datasheet and is the cause of [[CV3 FND-12]].'''],
why=[r'''An LDO makes no switching noise, so it is the cleanest supply for an analog reference or load-cell excitation.''',
     r'''That cleanliness costs efficiency: power lost is $(V_{in}-V_{out})I$, so it only suits small currents.''',
     r'''On the carrier the load is about 17 mA, so 8.4 V → 5 V wastes only 58 mW, a 12 °C rise: perfectly fine.'''],
math=r'''$$P_D = (V_{in}-V_{out})\,I_{out},\qquad T_J = T_A + P_D\,\theta_{JA}$$
Carrier U1: $P_D = (8.4-5.0)\times 17\,\text{mA} = 58\ \text{mW}$; $\Delta T = 58\,\text{mW}\times 205.4\,^\circ\text{C/W} \approx 12\,^\circ\text{C}$. See [[LDO dissipation calculation]].''',
used=r'''- **Carrier U1 [[LP2985]]-5.0**: +5VA analog rail from the 2S VBAT for 5 V load-cell excitation. C5 raised to 4.7 µF so it is stable for both die versions ([[CV3 FND-12]]).
- **LC1 U4 [[TPS70933]]**: the ARM rail, fed from VINT after the key and ABORT, enabled only when no USB VBUS is present ([[Charger interlock]]).
- **Board 1**: the RFM96W breakout's own LDO runs in dropout from 3V3_D ([[Dropout voltage]]).''',
fails='Too little effective output capacitance → oscillation; too much drop × current → overheating; input below $V_{out}+V_{drop}$ → output sags (dropout).',
alts=['ADP7118 low-noise LDO'],
sources=['TI LP2985 datasheet', 'TI TPS709 LDO datasheet', 'JPL PD-ED-1226 Thermal design practices'],
see=['Dropout voltage', 'MLCC DC bias derating', 'Buck converter', 'Junction temperature'],
tags=['power', 'regulator'], aliases=['linear regulator', 'low-dropout regulator', 'LDOs'], boards=[CV, LC, B1])

C('Dropout voltage', F, r'''
The minimum input-to-output difference at which an [[LDO]] still regulates. Below it the pass element is fully on and the output just follows the input minus $I \cdot R_{on}$.''',
how=['The pass FET is a resistor at full gate drive; at the regulated current that resistance makes a minimum drop.',
     'Datasheets give dropout at a stated current (e.g. TPS709: about 0.2 V class used in the LC ledger).',
     'In dropout the regulator stops rejecting input ripple, so noise on the input passes straight through.'],
why=['It decides the lowest battery voltage at which a rail is still valid.',
     'On LC1 the ARM LDO must still make 3.3 V while the pack sags during the fire pulse: the ledger shows 0.96 V of headroom at fire.',
     'On Board 1 the RFM96W breakout regulator sits in dropout from 3.3 V, so bro checks 3.2-3.3 V at the module before transmitting ([[B1 FND-030]]).'],
math=r'''$$V_{in,min} = V_{out} + V_{dropout}$$ LC1 ARM LDO: headroom at fire $= V_{INT,fire} - (3.3 + 0.2) \approx 0.96$ V.''',
tags=['power'], aliases=['dropout'], see=['LDO', 'Battery sag'], boards=[LC, B1])

C('Power path charger', F, r'''
A battery charger IC that sits **between** the input (USB), the system rail and the battery, so the system can run from USB while the battery charges, or from the battery when USB is unplugged, with an internal switch (the [[BATFET]]) controlling battery current.''',
how=['A switching stage converts USB 5 V down to the system/charge voltage (BQ25622 is a buck-boost family charger; on Board 1 it bucks from 5 V).',
     'The BATFET connects SYS to BAT; when charging it limits current into the cell, when discharging it lets the cell carry the load.',
     'A digital state machine walks the charge through pre-charge, constant current (CC) and constant voltage (CV) phases, ending at the VREG termination voltage set over I2C.'],
why=['One chip gives charging, power-path switching and protection in a 0.4 mm-pitch package.',
     'Its default VREG is 4.2 V but the Lava II is a LiHV cell that needs 4.35 V, so firmware must write VREG over I2C at every boot ([[LiHV cell]]).',
     'Its BATFET has a 6 A over-current limit, which became a system constraint on how much the load switches may draw ([[B1 FND-004]]).'],
used=r'''Board 1 U8 [[BQ25622]]: ILIM 1.65k for a 1.5 A input limit; TS divider 4.12k/17.4k for a β3950 NTC (0-60 °C window); 1 µH inductor; I2C address 0x6B. The layout went through REV-B and CHG-004 to put the PMID caps' ground on the IC layer ([[B1 FND-012]]).
![[board1_charger_before.png]]
![[board1_charger_after.png]]''',
fails='Wrong VREG → under-charged LiHV (lost capacity) or over-charged Li-ion (fire risk); PMID loop through layers → EMI and spikes; load beyond BATFET OCP → hiccup and brownout.',
sources=['TI BQ25622 datasheet', 'TI BQ25620 BQ25622 EVM user guide'],
see=['BATFET', 'Battery charging CC-CV', 'NTC temperature window', 'PMID capacitor loop', 'BQ25886'],
tags=['power', 'battery'], aliases=['battery charger', 'charger', 'charger IC'], boards=[B1, LC])

C('BATFET', F, r'''
The internal MOSFET in a power-path charger that connects the battery to the system rail. Its over-current protection (OCP) shuts it off if battery discharge current is too high.''',
how=['The charger measures current through the BATFET.',
     'BQ25622: above 6 A for about 50 ms the BATFET turns off (OCP) and retries in hiccup mode.',
     'The system rail then loses the battery and the boost converter browns out.'],
why=[r'It is the hidden current ceiling of the whole Board 1 power tree: every amp at 5 V costs about $5/(\eta V_{bat})$ amps at the cell.',
     'At 3.1 A out and a 3.3 V cell that is 5.2 A, only 13 % below the 6 A trip.',
     'So the port current limits were cut (R21 53.6k, R23 68.1k) and firmware must shed Board 2/3 loads below 3.5 V ([[Load shedding]]).'],
math=r'''$$I_{bat} = \frac{V_{out}\,I_{out}}{\eta\,V_{bat}}$$ Both ports at the old 2.68 A limit: $I_{out}\approx 5.4$ A → $I_{bat}\approx \frac{5\times5.4}{0.9\times3.3} \approx 9$ A, far above 6 A. See [[Battery current vs BATFET limit]].''',
sources=['TI BQ25622 datasheet'], see=['Load switch', 'Power budget', 'B1 DEC-003'],
tags=['power', 'protection'], aliases=['BATFET OCP', 'BATFET over-current'], boards=[B1])

C('Load switch', F, r'''
A small IC that switches a power rail on and off under logic control and limits the current through it, so a downstream short does not drag the source down.''',
how=['An internal MOSFET passes the rail when EN is high.',
     'It senses current and, above the limit set by an external R_ILIM, regulates the current (constant-current limit) and flags FAULT.',
     'If the fault lasts, thermal shutdown cycles it; TPS2557 also has soft start to limit inrush.'],
why=['Board 1 feeds Boards 2 and 3 from its own 5 V rail; a short on a harness must not brown out the flight computer ([[B1 PWR-004]]).',
     'Putting the switch at the connector means a shorted cable is current-limited before its current flows through the board.',
     r'The limit must sit just above each board\'s peak, or the sum can exceed the BATFET trip ([[BATFET]]).'],
math=r'''TPS2557 datasheet eq. 1 (min/max bands): with $R_{ILIM}=53.6$ kΩ → 1.80-2.28 A; 68.1 kΩ → 1.39-1.82 A; the original 45.3 kΩ gave 2.16-2.68 A. The relationship is roughly $I_{LIM} \propto 1/R_{ILIM}$. See [[TPS2557 current limit calculation]].''',
used='Board 1 U12/U13 [[TPS2557]]: EN active high with 100k pull-down (ports default off), 100 nF at IN added in REV-B ([[B1 FND-008]]), placed 8.6 mm from their ports.',
alts=['Move load switches to the bottom edge'],
sources=['TI BQ25622 datasheet'], see=['eFuse', 'Current limiting', 'Inrush current'],
tags=['power', 'protection'], aliases=['load switches', 'port switch'], boards=[B1])

C('eFuse', F, r'''
An "electronic fuse": an integrated high-side MOSFET with a precise, fast **active current limit**, under-voltage lockout, enable/shutdown pin and thermal shutdown. Unlike a fuse it does not blow; it limits, and then either retries or latches off.''',
how=['A sense element measures load current; above $I_{LIM}$ (set by R_ILIM) the gate is throttled so current stays at the limit.',
     'While limiting, the FET drops $V_{in} - I_{LIM}R_{load}$ and heats; a thermal sensor shuts it off near 154 °C.',
     'MODE selects auto-retry or latch-off; LC1 leaves MODE open for latch-off, so a loop that stays shorted ends off.'],
why=['On LC1 the eFuse is the high-side switch of the [[Dead bus fire path]]: it both switches and limits fire current to about 4.8 A.',
     'Limiting matters because igniters need only about 2 A; a 15 A eFuse that never limits would push contacts, fuse and shunt past their ratings for no benefit ([[LCP D23]]).',
     'And it latches off a sustained short instead of cooking the loop.'],
math=r'''TPS26636: $R_{ILIM} = 3.74$ kΩ → $I_{LIM}\approx 4.81$ A ±7 %. Power while limiting into the lowest PRESENT loop (paper design): $P = (V_{in} - I_{LIM}R)\,I_{LIM} \approx 25$ W, short: about 39 W, energy over the 1.8 s window up to 70 J. See [[eFuse limit dissipation calculation]].''',
used='LC1 U5 [[TPS26636]] (replaced TPS259470L, [[LC1 DEC-002]]); SHDN driven by HS_EN with a 10k pull-down ([[LC1 FND-004]]); UVLO 360k/100k ≈ 5.5 V.',
alts=['15 A eFuse that never limits', 'TPS259470L eFuse', 'Relay and MCU launch controller'],
sources=['TI TPS2663x eFuse datasheet', 'Berk launch controller paper design'],
see=['Current limiting', 'Load switch', 'Thermal shutdown', 'Under-voltage lockout'],
tags=['power', 'protection', 'pyro'], aliases=['eFuses', 'electronic fuse'], boards=[LC, LP])

C('Current limiting', F, r'''
Deliberately capping the current a source can deliver, so a fault (short, stall, low-resistance load) cannot draw destructive current.''',
how=['Passive: a series resistor ($I = V/R$) — Board 1 pyro limiter.',
     'Active: a sensed transistor regulates to a set current — eFuse, load switch, boost IC current limit.',
     'Protective: a device that opens on over-current — fuse, BATFET OCP, battery-protection IC.'],
why=['Every energy source here (LiHV cell, 3S pyro pack, 2S pack) can deliver tens of amps into a short.',
     'Wires, FETs, contacts and PCB traces are each rated for a fraction of that.',
     'So each board puts a limit between the source and the load, sized just above the real need.'],
used='Board 1 pyro: 2.35 Ω series limiter (3.78 A); Board 1 ports: TPS2557 1.4-2.3 A; Board 1 boost: R_ILIM 56.2k (6.7 A min); LC1: eFuse 4.8 A, 8 A fuse, S-8252 pack trip about 15.6 A.',
see=['eFuse', 'Load switch', 'Pyro current limiting resistor', 'Fuse', 'Battery protection IC'],
tags=['power', 'protection'], aliases=['current limit', 'current-limited'], boards=[B1, LC])

C('Hot loop', F, r'''
The current loop in a switching converter where current changes abruptly every cycle (high di/dt). Its area sets how much the converter radiates and how big its voltage spikes are.''',
img=['board1_power_audit.png'],
how=['In a boost, the switched current flows switch → output capacitor → ground → back to the switch; in a buck, input cap → high-side switch → low-side switch → ground → input cap.',
     r'A loop of area $A$ carrying a current that changes fast acts as a small loop antenna and has inductance $L \approx \mu_0 \ell$ per unit path length.',
     r'That inductance makes a voltage spike $V = L\,di/dt$ at every switching edge, and the loop field couples into nearby traces.'],
why=[r'A 10 nH loop with 6 A switched in 10 ns makes $V = 10\,\text{nH}\times 6\,\text{A}/10\,\text{ns} = 6$ V of spike.',
     r'Spikes eat the IC\'s voltage margin and ring at high frequency; the field couples into the IMU and radio.',
     'So datasheets put the critical capacitor *right* at the pins and keep the loop on one layer over a plane ([[TI SLVA773 Five steps to a good boost layout|SLVA773 step 1]], [[PMID capacitor loop]]).'],
math=r'''Spike from loop inductance: $$V_{spike} = L_{loop}\frac{di}{dt}$$ Loop inductance scales with length and the separation from its return; a loop over a solid plane is roughly halved compared with one that changes layers.''',
used=r'''- Board 1 boost: output caps moved from 8.8-9.7 mm to 1.8/4.1/6.4 mm ([[B1 FND-001]]).
- Board 1 charger: PMID cap loop now 0 layer changes (was 2) ([[B1 CHG-004]]).
- LC1: hot caps placed first and aimed at their pins ([[LC1 DEC-021]]).''',
fails='Long loop → ringing, EMI, over-voltage spikes on the switch, unstable regulation.',
sources=['TI SLVA773 Five steps to a good boost layout', 'Bhargava 2011 Buck converter EMI reduction by layout', 'TI BQ25622 datasheet'],
see=['Switch node', 'Boost converter', 'Buck converter', 'Decoupling capacitor', 'Loop inductance'],
tags=['power', 'layout', 'emc'], aliases=['hot loops', 'high di/dt loop', 'hot-loop'], boards=[B1, LC])

C('Switch node', F, r'''
The node between a converter's switch(es) and its inductor (SW). It swings between ground and the input/output voltage at the switching frequency with very fast edges.''',
how=['Each edge moves the node by several volts in nanoseconds (high dv/dt).',
     r'Any copper on it acts as one plate of a capacitor to neighbouring traces: $i = C\,dv/dt$ is injected into them.',
     'So the SW copper should be just big enough to carry the current, and nothing sensitive should run next to or under it.'],
why=['Too small and it overheats; too large and it radiates and couples.',
     'On Board 1 the I2C lines leave the charger right past SW, so their coupling was estimated (about 0.1 pF, a few mV) and accepted with a scope check at bring-up ([[B1 FND-017]]).',
     'The charger SW was moved to an In2 pour so the top layer could carry the PMID ground (BQ25622 §11.1 step 5).'],
math=r'''Coupled current: $i = C_c\,\frac{dV}{dt}$. With 0.1 pF and 5 V in 5 ns: $i = 0.1\,\text{pF}\times 1\,\text{V/ns} = 0.1$ mA, a short spike of a few mV on a pulled-up I2C line.''',
used='Board 1 boost SW 9 mm² on F.Cu; charger SW crosses on In2 (about 6 mm, 1.7-2.1 mm wide) with 3+4 vias ([[B1 CHG-004]], [[B1 FND-018]]).',
sources=['TI SLVA773 Five steps to a good boost layout', 'TI BQ25622 datasheet'],
see=['Hot loop', 'Capacitive coupling', 'Boost converter'], tags=['power', 'layout', 'emc'], aliases=['SW node', 'SW', 'switch-node'], boards=[B1])

C('PMID capacitor loop', F, r'''
In the BQ25622, PMID is the node between the input blocking FET and the high-side switch. The PMID capacitor and the IC's GND pin form the charger's highest-di/dt loop.''',
how=['TI §11.1 step 1: put the PMID caps closest, with their ground "close to the GND pin using the shortest copper trace or GND plane on the same layer as the IC".',
     'On r32 the SW pour on F.Cu blocked that top-layer path, so the loop went through In1 (two layer changes).',
     'CHG-004 moved SW to In2 and joined the 100 nF C5 GND pad to pin 15 on F.Cu: C5 PMID 1.63 mm and GND 1.91 mm from the pins, 0 layer changes.'],
why=['Layer changes add via inductance into the fastest loop.',
     'The 100 nF part sits closest because it handles the highest-frequency current; the 10 µF behind it handles the bulk.',
     'This was a must-fix found only when the TI and Bhargava documents were read closely ([[B1 FND-012]]).'],
img=['board1_charger_after.png'],
sources=['TI BQ25622 datasheet', 'Bhargava 2011 Buck converter EMI reduction by layout', 'TI BQ25620 BQ25622 EVM user guide'],
see=['Hot loop', 'Power path charger', 'B1 DEC-006', 'Via inductance'], tags=['power', 'layout'], aliases=['PMID loop', 'PMID'], boards=[B1])

C('Decoupling capacitor', F, r'''
A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the inductance of the supply traces.''',
how=['When a chip switches it draws a short current pulse.',
     'The trace from the regulator has inductance and cannot deliver it instantly, so without a local cap the pin voltage dips.',
     'A nearby capacitor delivers the pulse and is recharged slowly; its own loop (pin → cap → ground → pin) must be short to keep the inductance low.'],
why=['Supply dips at a sensor or ADC appear directly as noise in the measurement.',
     'Different values cover different frequencies (100 nF for fast edges, µF for slower bulk).',
     r'That is why the placement scripts put each IC\'s caps first and as close as possible to the pin they serve.'],
used='Board 1 TJA1051T/3: 100 nF 2.6 mm + 4.7 µF 3.7 mm on VCC, 100 nF 2.2 mm on VIO. Carrier: C8 differential cap at the ADS1220 pins. LC1: 22 × 100 nF 50 V X7R.',
sources=['TI SCAA082A High speed layout guidelines'], see=['Hot loop', 'Bulk capacitance', 'MLCC'],
tags=['power', 'layout'], aliases=['decoupling', 'bypass capacitor', 'decoupling caps', 'bypass cap'], boards=[B1, CV, LC])

C('Bulk capacitance', F, r'''
Larger capacitors (µF to mF) on a rail that hold up the voltage during slower load steps and supply the low-frequency part of a converter's ripple current.''',
how=['They store charge $Q = CV$ and give it back when the load steps up.',
     r'For a step $\Delta I$ lasting until the regulator responds ($\Delta t$), the sag is $\Delta V = \Delta I\,\Delta t / C$.',
     'They also slow down how fast a rail can rise at plug-in, which is the inrush problem ([[Inrush current]]).'],
why=['Too little and the rail dips on every radio transmit or SD write.',
     'Too much on a USB-fed rail and the USB host sees a big inrush at plug-in.',
     r'That trade-off is why the carrier\'s 2200 µF C1 stayed DNP ([[CV3 DEC-08]]).'],
math=r'$$\Delta V = \frac{\Delta I\,\Delta t}{C}$$ e.g. 0.5 A step for 50 µs on 47 µF: $\Delta V = 0.5\times 50\,\mu s / 47\,\mu F \approx 0.53$ V.',
see=['Decoupling capacitor', 'Inrush current', 'Hold-up capacitor'], tags=['power'], aliases=['bulk cap', 'bulk caps'], boards=[CV, B1])

C('Inrush current', F, r'''
The current spike when a discharged capacitor is suddenly connected to a supply: $i = C\,dv/dt$, limited only by source and wiring resistance.''',
how=['At plug-in the cap looks like a short.',
     r'The current is set by the source impedance and the cable: $I_{peak}\approx V/R_{path}$.',
     'Soft-start circuits ramp the voltage so $dv/dt$, and hence $i$, stays small.'],
why=['USB hosts limit inrush; a 2200 µF cap on the Teensy VIN (= VUSB unless the pad is cut) would hit the laptop port with a big spike ([[CV3 FND-09]]).',
     'Large inrush can also trip a protection circuit or arc a connector.',
     'Hence soft start on the TPS61088 (47 nF → 11 ms) and on the TPS2557.'],
math=r'$$I = C\frac{dV}{dt}$$ TPS61088 soft start 11 ms to 5 V on 66 µF: $I = 66\,\mu F \times 5\,V/11\,ms \approx 30$ mA extra — negligible.',
see=['Bulk capacitance', 'Teensy VIN VUSB pad', 'Soft start'], tags=['power'], aliases=['inrush'], boards=[CV, B1])

C('Soft start', F, r'''
A converter or switch feature that ramps its output up slowly at turn-on.''',
how=['A capacitor on the SS pin is charged by a small current source.', 'The reference the regulator follows rises with the SS voltage.', 'So the output climbs over milliseconds instead of microseconds.'],
why=['It limits inrush into output capacitors.', 'It prevents the input from sagging and resetting the system at turn-on.', 'Board 1: 47 nF on TPS61088 SS gives about 11 ms.'],
see=['Inrush current', 'Boost converter'], tags=['power'], aliases=['soft-start'], boards=[B1])

C('Feedback divider', F, r'''
Two resistors that scale a regulator's output down to its internal reference voltage; their ratio sets the output voltage.''',
how=[r'The regulator servos its FB pin to $V_{ref}$.', r'With $R_{top}$ from output to FB and $R_{bot}$ from FB to ground, $V_{out}=V_{ref}(1+R_{top}/R_{bot})$.', 'The FB node is high impedance, so it picks up noise if it is long or runs next to SW.'],
why=['It defines the rail.', 'Its resistor tolerance sets the output tolerance.', 'Its trace is sensitive, so SLVA773 step 4 says keep it short and away from SW ([[B1 FND-014]]).'],
math=r'''$$V_{out} = V_{ref}\left(1+\frac{R_{top}}{R_{bot}}\right)$$ TPS61088 ($V_{ref}$ = 1.212 V class): $178\text{k}/56.2\text{k}$ → $1.212\times(1+3.167)\approx 5.05$ V; the README quotes 5.02 V with the datasheet reference.''',
see=['Boost converter', 'Switch node'], tags=['power'], aliases=['FB divider', 'feedback resistors'], boards=[B1])

C('Compensation network', F, r'''
The resistor-capacitor network on a converter's COMP pin that shapes the control loop's gain and phase so it responds fast but does not oscillate.''',
how=['The power stage plus error amplifier form a feedback loop with a crossover frequency $f_c$ where loop gain = 1.',
     'A type-II network (R + C in series, plus a small C in parallel) adds a zero to boost phase near $f_c$ and a pole to roll off noise.',
     'In a boost there is a right-half-plane (RHP) zero, which adds lag the loop cannot correct; $f_c$ must stay well below it (Board 1: below 1/5 of the RHP zero).'],
why=['Too fast → oscillation; too slow → big droop on load steps.', 'The RHP zero moves down as duty cycle and load rise, so the worst case is low $V_{in}$ and full load.', 'That is why the worst case (3.3 V in, 3.1 A) was used for every TPS61088 calculation.'],
math=r'''Boost RHP zero: $$f_{RHPZ} = \frac{R_{load}(1-D)^2}{2\pi L}$$ At 3.3 V in, 5 V/3.1 A ($R_{load}=1.61\,\Omega$, $D=0.34$, $L=1\,\mu H$): $f_{RHPZ}=\frac{1.61\times0.436}{2\pi\times1\,\mu H}\approx 112$ kHz. Board 1 picked $f_c = 20$ kHz, about 1/5.6 of it, with 13k + 2.7 nF and 15 pF (eq. 18-20).''',
see=['Boost converter', 'Right-half-plane zero'], tags=['power', 'control'], aliases=['compensation', 'loop compensation', 'type-II compensation'], boards=[B1])

C('Right-half-plane zero', F, r'''
A feature of boost (and buck-boost) converter dynamics: when the duty cycle increases to raise the output, the output first **drops** (because the switch is on longer and less energy reaches the output that cycle) before it rises.''',
how=['Increasing D lengthens the on-time, during which the output is disconnected from the inductor.', 'So the immediate response has the wrong sign, which in the transfer function is a zero in the right half of the s-plane.', 'It adds 90° of phase lag with rising gain, which no compensation can cancel.'],
why=['It limits how fast a boost loop can be.', 'Crossing over above it would oscillate.', r'Hence $f_c \le f_{RHPZ}/5$ on Board 1.'],
math=r'$$f_{RHPZ} = \frac{R_{load}(1-D)^2}{2\pi L}$$', see=['Compensation network', 'Boost converter'], tags=['power', 'control'], aliases=['RHP zero'], boards=[B1])

C('Forced PWM mode', F, r'''
A converter mode that keeps switching at a fixed frequency even at light load (versus "PFM/auto" modes that skip pulses to save power).''',
how=['MODE pin tied to GND on the TPS61088.', 'The converter runs continuous at 600 kHz at all loads.', 'Ripple frequency is therefore fixed and predictable.'],
why=['A fixed frequency is easier to filter and keeps noise out of the sensor and radio bands.', 'Pulse-skipping makes noise at unpredictable low frequencies that can alias into measurements.', 'The cost is a few mA more quiescent current, irrelevant on a 3 A rail.'],
see=['Boost converter', 'Switching frequency'], tags=['power'], aliases=['forced PWM', 'MODE = GND'], boards=[B1])

C('Switching frequency', F, r'''
How many times per second a converter switches. Set on the TPS61088 by R_FREQ (270k → about 600 kHz).''',
how=['An internal oscillator charges a cap with a current set by R_FREQ.', 'Higher frequency → smaller inductor and caps but more switching loss.', 'Lower → bigger parts, less loss.'],
why=['It sets ripple, efficiency and where the noise sits in the spectrum.', '600 kHz with a 1 µH inductor keeps ripple about 1.9 A on Board 1.', 'Keeping it away from sensitive bands (e.g. the ADC sample rate harmonics) avoids aliasing.'],
math=r'$$\Delta i_L = \frac{V_{in}D}{Lf}$$', see=['Boost converter', 'Forced PWM mode', 'Inductor saturation'], tags=['power'], aliases=['fsw', 'R_FREQ'], boards=[B1])

C('Inductor saturation', F, r'''
When the current through an inductor gets so high that its core cannot store more magnetic flux, its inductance collapses and current rises very steeply.''',
how=['The core material has a maximum flux density $B_{sat}$.', r'Flux is proportional to current ($\Phi = L i / N$); past $I_{sat}$ the permeability falls.', 'With less L, $di/dt = V/L$ explodes and the current jumps to the IC current limit.'],
why=['Saturation in normal operation means huge current spikes and heat.', 'The inductor must have $I_{sat}$ above the worst-case peak current.', 'Board 1: XAL4020-102 $I_{sat}$ 8.7 A > 6.7 A worst-case peak, but < 9.4-10.5 A max IC limit, which only matters in a short. LC1: MDMK4040T1R0MM 5.0 A vs the BQ25886 need of ≥4 A ([[LC1 FND-006]]).'],
math=r'$$I_{peak} = I_{in,avg} + \frac{\Delta i_L}{2} < I_{sat}$$', see=['Boost converter', 'Current limiting'], tags=['power', 'magnetics'], aliases=['Isat', 'saturation current'], boards=[B1, LC])

C('LiHV cell', F, r'''
A "lithium high-voltage" lithium-polymer cell that charges to **4.35 V** instead of the standard 4.2 V, for about 5-10 % more energy.''',
how=['A different cathode/electrolyte chemistry tolerates the higher voltage.', 'Charging follows CC then CV at 4.35 V.', 'Charging a LiHV cell to 4.2 V is safe but leaves capacity unused; charging a standard cell to 4.35 V is dangerous.'],
why=['Board 1 uses a 1S 680 mAh BETAFPV Lava II LiHV on a BT2.0 pigtail.', 'The BQ25622 defaults to 4.2 V, so firmware must set VREG = 4.35 V over I2C at every boot ([[B1 PWR-002]]).', 'If the firmware forgets, nothing dangerous happens — the pack is just under-charged.'],
see=['Battery charging CC-CV', 'Power path charger', 'BETAFPV Lava II 680 mAh LiHV'], tags=['power', 'battery'], aliases=['LiHV', 'LiHV pack', '1S LiHV'], boards=[B1])

C('Battery charging CC-CV', F, r'''
The standard lithium charge profile: constant current (CC) until the cell reaches its termination voltage, then constant voltage (CV) while the current tapers, ending when it falls below a termination current.''',
how=['Pre-charge at low current if the cell is deeply discharged.', 'CC at the set charge current.', 'CV at VREG until current tapers to the termination threshold.'],
why=['CC charges fast while the cell can accept it.', 'CV prevents over-voltage, which damages lithium cells and can cause fire.', 'The temperature window (NTC/TS) stops charging when the cell is too cold or hot ([[NTC temperature window]]).'],
see=['LiHV cell', 'Power path charger', 'BQ25886'], tags=['power', 'battery'], aliases=['CC-CV', 'CC/CV'], boards=[B1, LC])

C('NTC temperature window', F, r'''
A thermistor (negative temperature coefficient) on the battery, read by the charger's TS pin through a resistor divider, so charging only happens between a cold and a hot threshold.''',
how=[r'The NTC resistance falls with temperature: $R(T)=R_{25}\,e^{\beta(1/T-1/T_{25})}$.',
     'A divider from REGN (or a reference) to ground with the NTC makes a TS voltage that falls as temperature rises.',
     'The charger compares TS to fixed fractions of the reference; the two divider resistors move those crossings to the wanted temperatures.'],
why=['Lithium cells plate lithium if charged below 0 °C and degrade above 45-60 °C.', r'The charger thresholds are fixed, so the divider is what maps them to a cell\'s rating.', 'On LC1 the first suggestion gave 0-57 °C; it was re-solved to 9.09k/174k for 0-45 °C ([[LC1 DEC-011]]).'],
math=r'''$$R_{NTC}(T) = R_{25}\exp\!\left[\beta\left(\frac1T-\frac1{298.15}\right)\right]$$
Board 1: TS 4.12k/17.4k with a β3950 10k NTC → 0-60 °C. LC1/paper: 9.09k from REGN, 174k to GND with a 10k β3435 NTC → about 0-45 °C. See [[NTC divider calculation]].''',
sources=['TI BQ25622 datasheet', 'TI BQ25886 datasheet'], see=['Battery charging CC-CV', 'Voltage divider'], tags=['power', 'battery', 'thermal'], aliases=['TS pin', 'NTC', 'thermistor', 'TS network'], boards=[B1, LC])

C('Battery protection IC', F, r'''
A small IC on a lithium pack that watches each cell and the pack current, and opens two back-to-back MOSFETs on over-charge, over-discharge or over-current.''',
how=['It measures each cell voltage (2 cells for S-8252) and the voltage across the FETs (as a current sense).', 'Thresholds trip the charge FET (over-charge) or discharge FET (over-discharge, over-current, short).', 'Back-to-back FETs with a common drain can block current in either direction.'],
why=['The pack is the largest energy store on LC1; a short must be cut at the pack.', 'The trip current is $V_{trip}/R_{DS(on),total}$, so it depends on the FETs chosen.', 'S-8252AAH with 0.200 V and 2 × CSD17577Q3A gives roughly 15.6 A, far above the 4.8 A eFuse limit, so it only acts on real shorts ([[LC1 FND-017]]).'],
math=r'$$I_{trip} = \frac{V_{OC}}{2R_{DS(on)}} = \frac{0.200}{2\times 6.4\,m\Omega}\approx 15.6\ \text{A}$$',
sources=['ABLIC S-8252 datasheet', 'TI CSD17577Q3A datasheet'], see=['Current limiting', 'S-8252', 'Back-to-back MOSFETs'], tags=['power', 'battery', 'protection'], aliases=['pack protection', 'S-8252 protection'], boards=[LC])

C('Back-to-back MOSFETs', F, r'''
Two N-channel MOSFETs in series with their drains (or sources) joined, so their body diodes point opposite ways and the pair can block current in **both** directions.''',
how=['A single MOSFET always conducts through its body diode in one direction.', 'Putting a second one reversed blocks that diode path.', 'The protection IC drives each gate separately: one for charge, one for discharge.'],
why=['A pack must be able to stop both charging and discharging.', 'Common-drain lets both sources sit at the low side for easy gate drive.', 'LC1 uses 2 × CSD17577Q3A ([[LC1 DEC-004]]).'],
see=['Battery protection IC', 'MOSFET'], tags=['power'], aliases=['common-drain FETs'], boards=[LC])

C('Power budget', F, r'''
A table of every load's typical and peak current on each rail, used to size regulators, switches, traces and batteries.''',
how=['List each board/part with typ and peak current.', 'Sum per rail and convert to battery current with efficiency.', 'Compare against every limit in the chain (IC limits, BATFET OCP, inductor Isat, trace capacity, battery C-rating).'],
why=[r'Board 1\'s 3.13 A estimated peak exactly equalled the boost design point (3.1 A) — no margin.', 'The budget exposed the BATFET problem ([[B1 FND-004]]).', 'Because Boards 2/3 do not exist, it is an estimate to re-measure ([[B1 UNK-002]]).'],
extra=r'''| Board | Typ | Peak |
|---|---|---|
| Board 1 | 0.17 A | 0.37 A |
| Board 2 | 0.82 A | 1.58 A |
| Board 3 | 0.59 A | 1.19 A |
| **Total 5V_SYS** | **1.58 A** | **3.13 A** |''',
see=['BATFET', 'Boost converter', 'Energy budget'], tags=['power', 'analysis'], aliases=['power-budget'], boards=[B1, LC])

C('Energy budget', F, r'''
How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing.''',
how=['Start from the datasheet minimum capacity, not typical.', 'Apply a usable fraction (LC paper: 80 %) and a cold fraction (70 %).', 'Add a mission margin (25 %).'],
why=['A budget on typicals runs out early on a cold morning.', 'LC paper: 2S 2.9 Ah min → 20.9 Wh, 16.7 Wh usable, 11.7 Wh cold.', 'Board 1 estimate: about 0.3 A, 1.5-2 h on 680 mAh.'],
math=r'$$E = V_{nom}\,C_{min} = 7.2\,\text{V}\times 2.9\,\text{Ah} = 20.9\ \text{Wh}$$ $$E_{cold} = 20.9\times0.8\times0.7 = 11.7\ \text{Wh}$$',
see=['Power budget', 'Li-ion 2S pack'], tags=['power', 'battery', 'analysis'], aliases=['runtime'], boards=[LC, LP, B1])

C('Li-ion 2S pack', F, r'''
Two lithium-ion cells in series (2S), 6.0-8.4 V, nominal 7.2-7.4 V. LC1 uses a 2S1P 18650 pack (assumed 2.9 Ah minimum).''',
how=['Series doubles voltage, same capacity.', 'Each cell must be protected and balanced, hence the S-8252.', 'Charged from 5 V USB by a boost charger (BQ25886).'],
why=['2S gives enough voltage that the worst cold, low-battery fire current still exceeds the 2 A all-fire budget ([[LCP D24]]).', '3S would double eFuse dissipation in limit and need a buck-boost charger.', r'The carrier\'s optional VBAT is also 2S (8.4 V max) feeding the LP2985.'],
see=['Battery protection IC', 'BQ25886', '3S pack for the launch controller'], tags=['power', 'battery'], aliases=['2S pack', '2S Li-ion', '2S1P'], boards=[LC, CV])

C('Battery sag', F, r'''
The drop in battery terminal voltage under load because of the cell's internal resistance: $V = V_{oc} - I R_{int}$, worse when cold.''',
how=['Each cell has an internal resistance (LC ledger: 0.04-0.3 Ω for the pack, cold worst).', 'At fire current the terminal voltage drops.', 'Firmware thresholds (warn 7.4, not-ready 7.0, abort 6.8 V) are set on resting voltage with this in mind.'],
why=['The fire current is computed at the lowest voltage firing is still allowed (6.8 V, cold) — 2.18 A, 9 % above all-fire.', 'During FIRE, battery checks are suspended because the pack sags by design ([[LCP D56]]).', 'The buck must still see ≥ 4.75 V at fire: 5.15 V, 0.40 V margin.'],
math=r'$$I_{fire} = \frac{V_{bat}}{R_{bat}+R_{path}+R_{loop}}$$', see=['Fire current worst case calculation', 'Li-ion 2S pack'], tags=['power', 'battery'], aliases=['sag', 'internal resistance'], boards=[LC, LP])

C('Load shedding', F, r'''
Turning off non-essential loads when the battery runs low, to keep the essential ones (and the battery current) within limits.''',
how=['Firmware reads the cell voltage.', 'Below a threshold it disables the TPS2557 ports for Boards 2/3.', 'Board 1 keeps the radio and safety functions.'],
why=['Below 3.5 V the battery current at the 3.13 A peak exceeds about 5 A, approaching the 6 A BATFET trip.', 'A trip would brown out everything, including pyro control.', 'Shedding is cheaper than a bigger battery. Still open in firmware ([[B1 FND-004]]).'],
see=['BATFET', 'Load switch', 'Firmware must-dos for Board 1'], tags=['power', 'firmware'], aliases=['load-shed', 'low-battery shed'], boards=[B1])

C('Teensy VIN VUSB pad', F, r'''
On the Teensy 4.1, VIN and VUSB are joined by a small cuttable pad. Unless it is cut, whatever is on VIN is also on the USB 5 V line.''',
how=['USB 5 V enters at VUSB and flows to VIN through the pad.', 'If the board also drives VIN (Board 1 boost, carrier J3), the two 5 V sources are tied.', r'Current can flow back into the PC\'s USB port or between supplies.'],
why=['Board 1: do not plug the Teensy USB while 5V_SYS is on unless the pad is cut ([[B1 FND-030]]).', 'Carrier: USB bank and J3 never both at once unless cut ([[CV3 PWR-001]]); also why C1 2200 µF stays DNP.', 'Test day: no USB to either Teensy anyway ([[Pelican case integration]]).'],
sources=['PJRC Teensy 4.1 pinout cards'], see=['Teensy 4.1', 'Inrush current', 'Schottky OR diode'], tags=['power'], aliases=['VIN/VUSB pad', 'VUSB-VIN pad'], boards=[B1, CV])

C('Schottky OR diode', F, r'''
A Schottky diode in series with an alternative supply so that it can feed a rail without being back-fed (a "diode-OR").''',
how=['Current flows only from anode to cathode.', 'Schottky drop is about 0.3-0.4 V, lower than a silicon diode.', 'The higher of two sources wins.'],
why=['Carrier J3 5 V IN goes through D1 to the Teensy VIN so an external supply cannot back-drive J3.', 'It does not fix the VIN/VUSB tie by itself: USB can still feed VIN.', 'Its drop also heats; D1 is kept away from the thermocouple row.'],
see=['Teensy VIN VUSB pad', 'Schottky diode'], tags=['power'], aliases=['diode-OR', 'D1'], boards=[CV])

C('Hold-up capacitor', F, r'''
A large capacitor meant to keep a system alive briefly through a supply drop (e.g. while writing a file before shutdown).''',
how=[r'It stores $E = \\tfrac12 CV^2$.', 'When the input drops, the load drains it.', r'Runtime $t \\approx C\\,\\Delta V / I$.'],
why=['The main design wanted 2200 µF low-ESR to finish SD writes on power loss.', 'On the carrier it sits on the USB-tied VIN, so fitting it would hurt the laptop port.', 'So C1 is a footprint only (DNP) until the VIN pad is cut and J3 is the only supply.'],
math=r'$t = \frac{C\Delta V}{I} = \frac{2200\,\mu F\times 1\,V}{0.3\,A}\approx 7$ ms of hold-up for a 1 V droop at 0.3 A.',
see=['Inrush current', 'Bulk capacitance', 'CV3 DEC-08'], tags=['power'], aliases=['hold-up cap', '2200 uF'], boards=[CV])

C('Under-voltage lockout', F, r'''
A circuit that keeps a device off until its supply is above a threshold, and turns it off if the supply falls below.''',
how=['A comparator watches the supply (often through an external divider on a UVLO/EN pin).', 'Hysteresis prevents chatter.', 'LC1 eFuse: 360k/100k divider → about 5.5 V.'],
why=['A switch half-on at low voltage dissipates a lot.', 'Logic at low voltage can misbehave.', 'LC1 does not let the eFuse conduct below about 5.5 V; the pack protection cuts at 6.0 V.'],
math=r'$V_{UVLO} = V_{th}\left(1 + \frac{R_{top}}{R_{bot}}\right) = 1.2\times(1+3.6)\approx 5.5$ V (threshold class 1.2 V).',
see=['eFuse', 'Voltage divider'], tags=['power', 'protection'], aliases=['UVLO'], boards=[LC])

C('Thermal shutdown', F, r'''
A built-in temperature sensor that turns an IC off near its junction limit (TPS2663x: about 154 °C).''',
how=['A diode-based sensor on the die.', 'Above the trip, the output turns off.', 'Latch or retry per MODE.'],
why=['In a sustained short an eFuse in current limit heats fast.', 'Thermal shutdown is the backstop that ends the event.', 'LC1 latches off (MODE open), so a shorted loop stays off ([[LCP D23]]).'],
see=['eFuse', 'Junction temperature'], tags=['power', 'thermal'], aliases=['TSD'], boards=[LC])

C('Junction temperature', F, r'''
The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$.''',
how=['Heat flows from the die through the package to the board and air.', 'Each path has a thermal resistance θ (°C/W).', r'$T_J = T_A + P\,\theta_{JA}$.'],
why=['Reliability falls quickly with junction temperature.', 'JPL PD-ED-1226 says limit and analyse it.', 'Examples: TPS61088 about 1.2 W × 36.4 °C/W ≈ 45 °C rise; carrier LDO 12 °C; LC1 FET bound 80 °C.'],
math=r'$$T_J = T_A + P_D\,\theta_{JA}$$',
sources=['JPL PD-ED-1226 Thermal design practices'], see=['Thermal resistance', 'LDO', 'Derating'], tags=['thermal'], aliases=['Tj', 'junction temp'], boards=[B1, CV, LC])

C('Thermal resistance', F, r'''
How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better.''',
how=['Conduction through copper, vias and FR-4; convection to air.', 'Exposed pads with thermal vias cut θ a lot.', 'Datasheet θ_JA is measured on a standard JEDEC board, not yours.'],
why=['It turns watts into degrees.', 'It is why exposed pads get via arrays (TPS61088, TPS2557, TPS26636).', 'And why the LP2985 in SOT-23 (about 180-205 °C/W) is only fine at tiny loads.'],
math=r'$$\Delta T = P\,\theta$$',
sources=['JPL PD-ED-1226 Thermal design practices', 'TI SNOAA47 PCB thermal resistance in temperature sensing'], see=['Junction temperature', 'Thermal vias'], tags=['thermal'], aliases=['θJA', 'theta JA', 'RthetaJA'], boards=[B1, CV, LC])

C('Thermal vias', F, r'''
An array of plated holes under a part's exposed pad that conducts heat into inner and bottom copper.''',
how=['Each plated barrel is a small copper tube.', 'Many in parallel lower the thermal resistance to the planes.', 'They also give the exposed pad a low-inductance ground.'],
why=['Power ICs dump most of their heat through the exposed pad.', 'Without vias the pad heats the top copper only.', 'But a via with only one thermal spoke to the pour is "starved" — the KiCad 10 DRC caught 4 on U12/U13 ([[B1 FND-019]]).'],
see=['Thermal resistance', 'Thermal relief', 'Starved thermal relief'], tags=['thermal', 'layout'], aliases=['thermal via', 'via array'], boards=[B1, LC])

C('IR drop', F, r'''
Voltage lost along a conductor because of its resistance: $V = IR$, with $P = I^2R$ turned into heat.''',
how=[r'Copper trace resistance $R = \rho L/(w t)$, $\rho_{Cu} \approx 1.7\times10^{-8}\,\Omega\,m$.', '1 oz copper is 35 µm thick.', 'Long thin traces at amps lose volts and watts.'],
why=['Board 1 rev A ran 5V_SYS 107 mm at 0.25-0.5 mm: about 0.1 Ω per 100 mm → 0.5 V and 2.5 W at 5 A ([[B1 FND-002]]).', 'That drop would push Boards 2/3 below 4.5 V at peak.', 'Fix: pours and a 6 mm B.Cu band from the boost to the ports.'],
math=r'''$$R = \frac{\rho L}{w t} = \frac{1.7\times10^{-8}\times0.107}{0.5\times10^{-3}\times35\times10^{-6}} \approx 0.10\ \Omega$$ $$V = IR = 5\times0.1 = 0.5\ \text{V},\quad P = I^2R = 2.5\ \text{W}$$ See [[Trace resistance calculation]].''',
see=['Trace current capacity', 'Copper weight', 'Power pours'], tags=['power', 'layout'], aliases=['voltage drop', 'I2R loss'], boards=[B1])

C('Trace current capacity', F, r'''
How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts.''',
how=[r'IPC-2221: $I = k\,\Delta T^{0.44}A^{0.725}$ with $A$ in mil² and $k = 0.048$ (outer) or 0.024 (inner).', 'Heat generated $I^2R$ must flow out through the board.', 'Short traces with vias at each end run much cooler than the charts suggest.'],
why=['Board 1 audit: 0.5 mm 1 oz outer trace ≈ 1.5 A at 10 °C rise, far short of 5 A.', 'Inner layers cool worse, which is why In2 charger SW and 1 oz inner copper were weighed ([[B1 FND-018]]).', 'Carrier: 0.8 mm +5V trunk has about 10× margin at 0.3 A.'],
math=r'''$$I = 0.048\,\Delta T^{0.44}A^{0.725}$$ 0.5 mm × 35 µm = 19.7 mil × 1.38 mil = 27 mil²: $I = 0.048\times10^{0.44}\times27^{0.725}\approx 1.4$ A at 10 °C. See [[IPC-2221 trace width calculation]].''',
see=['IR drop', 'Copper weight', 'Power pours'], tags=['layout', 'power'], aliases=['IPC-2221', 'IPC-2152', 'trace ampacity'], boards=[B1, CV, LC])

C('Copper weight', F, r'''
PCB copper thickness given as ounces per square foot: 1 oz ≈ 35 µm, 0.5 oz ≈ 17.5 µm.''',
how=['Outer layers start thin and are plated up.', 'Inner layers are laminated foil, often 0.5 oz by default at JLC.', 'Resistance and current capacity scale with thickness.'],
why=['Board 1 charger SW runs on In2, so inner weight matters: 0.5 oz ≈ 3.5 mΩ, 30 mW at 3 A.', 'bro chose 1 oz inner at order (2026-11-08) ([[B1 UNK-011]]).', 'The GPS 50 Ω calculation also assumes the outer copper thickness.'],
see=['Trace current capacity', 'Stackup', 'JLC04161H-7628 stackup'], tags=['fab'], aliases=['1 oz copper', 'oz copper', 'inner copper'], boards=[B1])

C('Power pours', F, r'''
Wide copper areas (zones) used for power nets instead of traces, to carry amps with little drop and heat.''',
how=['A zone fills a region with copper connected to one net.', 'Width can be many mm, cutting R and inductance.', 'Via arrays connect pours between layers (SLVA773: about one via per amp).'],
why=['The autorouter widened power traces only to 0.5 mm.', 'REV-B replaced them with 4 pours including a 6 mm B.Cu band; 5V_SYS has 49 vias for 3.1 A.', 'Pours on the hot loops also keep them short and flat.'],
see=['IR drop', 'Copper pour', 'Vias per amp'], tags=['layout', 'power'], aliases=['power pour', 'pour band'], boards=[B1])

C('Vias per amp', F, r'''
A rule of thumb (TI SLVA773): use about one standard via per amp when a high current changes layers.''',
how=['A 0.3 mm plated via has a few mΩ and limited current capacity.', 'Several in parallel share current and lower inductance.', 'Board 1: 5V_SYS 49 vias at 3.1 A peak, VSYS 10.'],
why=['A single via at 5 A would heat and could fuse.', 'Via inductance adds to hot loops.', 'Cheap to add.'],
sources=['TI SLVA773 Five steps to a good boost layout'], see=['Via', 'Power pours'], tags=['layout', 'power'], aliases=['one via per amp'], boards=[B1])

C('Analog and digital supply split', F, r'''
Feeding sensitive analog parts from a filtered branch of a rail (Board 1 3V3_A via a ferrite) or from a separate low-noise regulator (carrier +5VA via LP2985), instead of the same copper as digital loads.''',
how=['A ferrite bead plus capacitors forms a low-pass filter for MHz noise.', 'A separate LDO gives an independent clean rail.', 'Ground stays one net; only the supply is split.'],
why=['Digital loads (MCU, SD card, radio) pull fast current spikes that ripple a shared rail.', 'Sensors and ADC references turn that ripple into measurement noise.', 'The main design keeps SD current spikes off the analog rail.'],
see=['Ferrite bead', 'LDO', 'Analog and digital zoning'], tags=['power', 'analog'], aliases=['3V3_A', '+5VA', 'analog rail'], boards=[B1, CV])
