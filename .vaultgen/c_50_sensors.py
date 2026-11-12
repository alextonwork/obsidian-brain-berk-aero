from core import C
F = '20 Concepts/Sensors and measurement'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('Load cell', F, r'''
A metal beam with four **strain gauges** bonded to it and wired as a [[Wheatstone bridge]]. Force bends the beam, the gauges stretch or compress, their resistance changes by a tiny fraction, and the bridge turns that into a millivolt-level differential voltage proportional to force.''',
how=[r'''A strain gauge is a zig-zag foil resistor. Stretching it makes the foil longer and thinner, raising resistance: $\Delta R/R = GF \cdot \varepsilon$, with gauge factor $GF \approx 2$.''',
     r'''Four gauges are placed so two see tension and two compression, and wired as a bridge. Excitation goes in on red/black; the output comes out on green/white as a difference of a few mV per volt of excitation.''',
     r'''The ADS1220 reads that difference with gain 128, using the same excitation as its reference ([[Ratiometric measurement]]), so the reading depends only on the bridge's resistance ratio, not on the supply voltage.'''],
why=[r'''Thrust is the primary measurement of the whole static test box.''',
     r'''The signal is tiny (tens of µV per kg) and sits on a 1.65 V common-mode, so every layout decision on the carrier protects it: short single-layer traces, solid ground underneath, analog zone away from the Teensy ([[Critical analog track]]).''',
     r'''The 5th wire is the cable **shield**, grounded at one end: mistaking it for a signal was one of the bench lessons.'''],
math=r'''Bridge output for strain $\varepsilon$ with four active arms: $V_{out} = V_{ex}\cdot GF\cdot\varepsilon$. Spec'd as sensitivity $S$ in mV/V at full scale $F_{FS}$:
$$V_{out} = S\,V_{ex}\,\frac{F}{F_{FS}}$$
Measured on the bench: about **20,800 counts/kg** at 3.3 V excitation, gain 128, ~1 % linear from 100 g to 2 kg. See [[Load cell counts per kg derivation]].''',
used=r'''- Carrier: J8 terminal, ADS1220 #1 AIN1/AIN2, traces 5-7 mm on F.Cu with no vias ([[CV3 DEC-05|DEC-05]]); v2 had about 100 mm on both layers ([[CV3 FND-01|FND-01]]).
- J4 selects 3V3 or +5VA as excitation and reference.
- Still to do: kettlebell test at 5/10/20 kg; linearity above 2 kg not verified.''',
fails=r'''- Long traces or traces over a split plane pick up noise and thermocouple EMFs.
- Taring before warm-up: zero drifts for 10-15 minutes as the gauges and electronics warm.
- Loose jumpers: contact resistance changes look like force.''',
alts=['Long shielded pair to the ADS1220'],
sources=['TI ADS1220 datasheet', 'Carrier KiCad handoff (kicad-carrier-handoff.md)', 'Static Test Box Main Design'],
see=['Wheatstone bridge', 'Ratiometric measurement', 'ADS1220', 'Programmable gain amplifier', 'Tare and calibration', 'Strain gauge'],
tags=['sensor', 'analog'], aliases=['load cells', 'thrust sensor', 'load-cell'], boards=[CV])

C('Strain gauge', F, r'''A resistive foil sensor whose resistance changes in proportion to strain: $\Delta R / R = GF\,\varepsilon$.''',
how=['Foil is etched in a long zig-zag so most of its length lies along the strain axis.', 'Stretching lengthens and narrows the conductor; resistance rises.', 'Because $\\Delta R/R$ is only about $10^{-3}$ at full load, it must be read in a bridge.'],
why=['It is the cheapest, most linear way to measure force.', 'Its tiny signal is why the load cell needs a 24-bit ADC.', 'It is also a temperature sensor by accident, which is why four matched gauges in a bridge cancel temperature drift.'],
math=r'''$$\frac{\Delta R}{R} = GF\cdot\varepsilon,\quad GF\approx 2$$ At $\varepsilon = 500\,\mu\varepsilon$: $\Delta R/R = 10^{-3}$, so a 350 Ω gauge changes by 0.35 Ω.''',
see=['Load cell', 'Wheatstone bridge'], tags=['sensor'], aliases=['strain gauges', 'gauge factor'], boards=[CV])

C('Wheatstone bridge', F, r'''Four resistors in a diamond, excited across one diagonal and read across the other. When balanced the output is zero; any small change in one arm gives an output proportional to the change.''',
how=['Two voltage dividers share the excitation.', 'The output is the difference between the two divider midpoints, so only the *imbalance* appears.', 'Both midpoints sit near $V_{ex}/2$, which is a large common-mode the ADC must reject ([[Common-mode voltage]]).'],
why=['Measuring a 0.1 % change directly would need impossible absolute accuracy; a bridge cancels the 99.9 %.', 'It also cancels effects common to all arms, like temperature.', 'Ratiometric reading then cancels the excitation voltage too.'],
math=r'''$$V_{out} = V_{ex}\left(\frac{R_3}{R_3+R_4} - \frac{R_2}{R_1+R_2}\right)\approx V_{ex}\,\frac{\Delta R}{R}\ \text{(full bridge)}$$
Load cell at 3.3 V: midpoints 1.65 V (THR-001 check: AIN1/AIN2 about 1.65 V at idle).''',
used='Load cell bridge on carrier J8; healthy idle readings AIN1/AIN2 ≈ 1.65 V.',
see=['Load cell', 'Ratiometric measurement', 'Common-mode voltage'],
tags=['analog', 'math'], aliases=['bridge', 'bridge circuit'], boards=[CV])

C('Ratiometric measurement', F, r'''Measuring a sensor against the **same** voltage that powers it, so supply changes cancel out of the result.''',
how=['The load cell is excited by AVDD_SEL, and the ADS1220 uses the same AVDD_SEL as its reference (REFP0), with REFN0 = GND.', 'The ADC result is $V_{in}/V_{ref}$; both scale with excitation, so the ratio does not.', 'The pressure path does the same thing in firmware: A1 reads the 5 V rail through a divider and the box divides A0 by it.'],
why=['A 1 % supply wobble would otherwise be a 1 % thrust error.', 'It removes the need for a precision reference for the bridge.', 'It is why the excitation and reference share a star point at J4.'],
math=r'''$$\text{code} = 2^{23}\cdot\frac{G\,V_{out}}{V_{ref}} = 2^{23}\cdot\frac{G\,S\,V_{ex}\,F/F_{FS}}{V_{ex}} = 2^{23} G S \frac{F}{F_{FS}}$$ $V_{ex}$ cancels.''',
used='Carrier THR-001 (REFP0 = excitation), PRS-001 (A1 rail check). Bench firmware registers `3E C4 40 00`: AIN1-AIN2, gain 128, 1000 SPS, external REFP0/REFN0.',
fails='Reference taken from a different rail than the excitation → supply noise appears 1:1 in the thrust reading.',
sources=['TI ADS1220 datasheet', 'Carrier KiCad handoff (kicad-carrier-handoff.md)'],
see=['Load cell', 'ADS1220', 'Pressure transducer'],
tags=['analog'], aliases=['ratiometric', 'ratio-metric'], boards=[CV])

C('Programmable gain amplifier', F, r'''An amplifier inside an ADC whose gain is set by a register (ADS1220: 1 to 128), used to stretch a small signal over the ADC's full range.''',
how=['A differential input stage amplifies $V_{AIN1}-V_{AIN2}$ by G.', 'At G = 128 a ±19.5 mV input fills the ±2.5 V (or ±3.3 V) range.', 'The PGA needs its inputs to stay inside a common-mode window set by the rails minus headroom (THR-001 checks 1.65 V ± 0.1 V).'],
why=['The load cell gives only millivolts.', 'Gain before the converter keeps quantisation noise small relative to the signal.', 'Exceeding the PGA common-mode range gives silently wrong readings, so the requirement includes a bench check.'],
math=r'''Full-scale input $= \pm V_{ref}/G$. At $V_{ref} = 3.3$ V, $G=128$: $\pm 25.8$ mV. LSB $= 2V_{ref}/(G\cdot 2^{24}) \approx 3.1$ nV.''',
see=['ADS1220', 'Load cell', 'Common-mode voltage'], tags=['analog'], aliases=['PGA', 'gain 128'], boards=[CV])

C('ADS1220', F, r'''TI's 24-bit delta-sigma ADC with a PGA (gain 1-128), two differential or four single-ended inputs, external reference inputs and SPI. The static test box uses two, on Olimex BB-ADS1220 breakout modules.''',
how=['A delta-sigma modulator oversamples at a high rate and a digital filter averages it into 20-2000 SPS of high-resolution data.', 'The PGA and external reference make it ratiometric for bridges.', 'DRDY goes low when a new sample is ready; firmware reads 24 bits over SPI.'],
why=['24 bits are needed to resolve grams on a load cell.', 'Delta-sigma rejects high-frequency noise in its filter.', 'Breakout modules are hand-solderable through-hole headers (bro assembles the board).'],
used=r'''- #1 (thrust): CS 0, DRDY 1 on the carrier pin map, placed beside J8, [[CV3 DEC-05|DEC-05]].
- #2 (future pressure): CS 6, DRDY 8, with 1k series + BAT54S clamp (PRS-002).
- Each module has one GND pin, which is one reason the carrier does not split AGND/DGND ([[CV3 DEC-03|DEC-03]]).''',
fails='Floating REFN or input pins read at a rail; wrong CS pin (pin 0 is CS, not GND).',
sources=['TI ADS1220 datasheet', 'Olimex BB-ADS1220 schematic'],
see=['Load cell', 'Programmable gain amplifier', 'Delta-sigma ADC', 'SPI', 'Ratiometric measurement'],
tags=['part', 'adc'], aliases=['BB-ADS1220', 'ADS1220 #1', 'ADS1220 #2', 'Olimex BB-ADS1220'], kind='part', boards=[CV])

C('Delta-sigma ADC', F, r'''An ADC that samples very fast with a 1-bit (or few-bit) quantiser in a feedback loop and gets resolution by digital filtering and decimation.''',
how=['The modulator integrates the error between input and its 1-bit output and feeds it back.', 'Quantisation noise is pushed to high frequency ("noise shaping").', 'A digital low-pass (sinc) filter removes that noise and decimates to the output rate.'],
why=['It reaches 24 bits cheaply.', 'Its filter has notches that can reject 50/60 Hz.', 'It is slow compared with SAR ADCs, so the box runs thrust at 1 kSPS, plenty for a motor burn.'],
see=['ADS1220', 'Anti-alias filter'], tags=['adc'], aliases=['delta-sigma', 'sigma-delta'], boards=[CV])

C('Anti-alias filter', F, r'''A low-pass filter in front of an ADC that removes frequencies above half the sample rate, which would otherwise fold back as false low-frequency signals.''',
how=['Sampling at $f_s$ cannot tell $f$ from $f_s - f$.', 'An RC before the pin attenuates those high frequencies.', 'It also gives the ADC sample capacitor a charge reservoir, which matters when the source is a high-impedance divider.'],
why=['Vibration and switching noise on the stand would alias into the thrust or pressure trace.', 'The 10 nF on A0/A1 provides both filtering and a reservoir.', 'The box averages ~100 samples per IDLE datagram for the same reason ([[LC1 UDP link]]).'],
math=r'''RC corner $f_c = 1/(2\pi R C)$. Pressure divider: Thevenin $R = 7.5\,\text{k}\parallel 15\,\text{k} = 5\,\text{k}\Omega$, $C = 10$ nF → $f_c \approx 3.2$ kHz. LC1 ADC taps: $1\,\text{k}\Omega$, 100 nF → $f_c \approx 1.6$ kHz.''',
used='Carrier C6/C7 10 nF at A0/A1; LC1 11 ADC taps each 1k + 100 nF ([[LC1 DEC-005|DEC-005]]).',
see=['Voltage divider', 'Delta-sigma ADC', 'Pressure transducer'], tags=['analog'], aliases=['ADC RC filter', 'aliasing', 'RC filter'], boards=[CV, LC])

C('Voltage divider', F, r'''Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$.''',
how=['Current through both resistors is the same.', 'Each resistor drops a share of the voltage in proportion to its value.', 'Its output impedance is $R_1 \\parallel R_2$, which the load (an ADC pin) must not disturb.'],
why=['It scales a voltage into an ADC\'s range: the 0.5-4.5 V pressure output into the Teensy\'s 3.3 V.', 'It sets thresholds: UVLO pins, feedback pins, the window comparator\'s ARM/2 reference.', 'It is also a sensor readout: NTC dividers, the countdown dial ladder.'],
math=r'''$$V_{out} = V_{in}\frac{R_2}{R_1+R_2},\qquad R_{th} = R_1 \parallel R_2$$
Carrier A0 (7.5k top, 15k bottom): $4.5 \times \frac{15}{22.5} = 3.0$ V, and the PRS-001/SYS-005 check "A0 ≤ 3.3 V at 5.5 V in" holds because the output is ratiometric: at a 5.5 V supply the transducer's maximum is $0.9\times5.5 = 4.95$ V, and $4.95\times\frac{15}{22.5} = 3.30$ V. (A fault that put the full 5.5 V on the signal wire would give 3.67 V.) A1 rail check (15k top, 7.5k bottom): $5.045\times\frac{7.5}{22.5} = 1.68$ V.
LC1 FIRE± sense: 100k/33k gives $\times 0.248$, so 8.4 V reads 2.08 V.''',
used='Carrier PRS-001 (A0 7.5k/15k, A1 15k/7.5k), Board 1 boost and buck feedback, LC1 eFuse UVLO 360k/100k (about 5.5 V), FIRE± sense 100k/33k, TS network 9.09k/174k, dial ladder.',
fails='Divider placed far from the ADC pin → the long high-impedance node picks up noise ([[CV3 DEC-07|DEC-07]]).',
see=['Feedback divider', 'Anti-alias filter', 'NTC divider calculation', 'Countdown dial', 'Window comparator'],
tags=['analog', 'math'], aliases=['divider', 'resistor divider', 'dividers', 'potential divider'], boards=[CV, B1, LC])

C('Pressure transducer', F, r'''A 5 V-powered sensor with a 0.5-4.5 V ratiometric output for 0-80 psi (per the parts sheet; exact model and range not verified). It measures chamber or feed pressure in the static test box.''',
how=['A piezoresistive bridge on a diaphragm feeds an internal amplifier.', 'Output is 10 % to 90 % of supply over the range, so it reads about 0.44-0.5 V at zero.', 'The box reads it through a 7.5k/15k divider on A0 and corrects for the 5 V supply via A1.'],
why=['Pressure confirms motor behaviour alongside thrust.', 'The 0.5 V offset lets the system tell "zero pressure" from "broken wire" (0 V).', 'Software zero removes the offset; a second calibration point against a gauge is still to do.'],
math=r'''$$P = \frac{V_{out}/V_{s} - 0.1}{0.8} P_{FS}$$ Bench: supply 5.045 V, zero 0.443 V (−1.2 psi offset), noise ±0.04 psi.''',
used='Prototype P4 working (A0/A1 = pins 14/15). Carrier J11/J12/J13 select supply and A0 vs ADS1220 #2 path.',
sources=['Walfront pressure transducer manual', 'Carrier KiCad handoff (kicad-carrier-handoff.md)'],
see=['Voltage divider', 'Ratiometric measurement', 'Anti-alias filter', 'Tare and calibration'],
tags=['sensor'], aliases=['pressure sensor', 'pressure'], boards=[CV])

C('Thermocouple', F, r'''Two dissimilar metal wires joined at a hot junction. A temperature difference along the wires makes a small voltage (Seebeck effect, about 41 µV/°C for type K).''',
how=['Each metal has a different Seebeck coefficient; the net EMF depends on the temperature difference between the hot junction and where the wires meet copper (the cold junction).', 'A converter (MAX31856) measures that µV voltage.', 'It adds the cold-junction temperature, measured by its own sensor, to get the hot-junction temperature ([[Cold-junction compensation]]).'],
why=['Motor case and exhaust temperatures exceed what any silicon sensor survives.', 'The signal is small, so the converter sits on its own breakout close to the terminal.', 'Polarity matters: reversed leads give a reading that *drops* when you pinch the junction (bench lesson).'],
math=r'''$$V_{TC} \approx S\,(T_{hot} - T_{cj}),\quad S_K \approx 41\,\mu\text{V}/^\circ\text{C}$$ $T_{hot} = T_{cj} + V_{TC}/S$ (the MAX31856 uses the NIST polynomial, not the linear form).''',
used='Four MAX31856 breakouts on the carrier bottom row (CS 2/3/4/5), kept away from U1, D1 and the Teensy so their cold junctions stay uniform ([[CV3 DEC-06|DEC-06]]). TC junction type still to confirm.',
sources=['Analog Devices MAX31856 datasheet', 'Adafruit MAX31856 guide', 'TI SNOA967A Temperature sensor PCB guidelines'],
see=['Cold-junction compensation', 'MAX31856'], tags=['sensor'], aliases=['thermocouples', 'TC', 'type K', 'Seebeck effect'], boards=[CV])

C('Cold-junction compensation', F, r'''Correcting a thermocouple reading for the temperature of the point where its wires join the copper circuit, which is measured separately.''',
how=['The TC voltage only tells the *difference* between hot and cold junction.', 'An on-chip sensor in the MAX31856 measures the cold-junction temperature.', 'The chip adds the two; any gradient between the terminal and the on-chip sensor is a direct error.'],
why=['A warm LDO or Teensy next to a breakout heats one side of its terminal: a few °C error that looks real.', 'That is why the TC row sits away from heat sources with symmetric thermal paths (TI SNOA967A).', 'And why the carrier treats "keep the cold junction uniform" as the board\'s only job for temperature.'],
used='Carrier [[CV3 DEC-06|DEC-06]], TMP-002.',
sources=['TI SNOA967A Temperature sensor PCB guidelines', 'TI SNOAA47 PCB thermal resistance in temperature sensing'],
see=['Thermocouple', 'MAX31856', 'Sensor self-heating'], tags=['sensor', 'thermal'], aliases=['cold junction', 'CJC'], boards=[CV])

C('MAX31856', F, r'''Analog Devices thermocouple-to-digital converter with cold-junction compensation, fault detection and SPI. Four Adafruit-style breakouts are on the carrier.''',
how=['19-bit ADC measures the TC voltage; an internal sensor measures cold junction.', 'Linearisation for the selected TC type gives °C directly.', 'A fault register flags open circuit, over/under-voltage and range errors.'],
why=['It does the hard parts (CJC, linearisation, faults) in one chip.', 'Its faults made debugging fast: 0x02 = loose VIN/GND; 0x41 with 1372 °C = open TC wire; 0.00 °C with 0x00 = CS miswire.', 'Breakouts on 9-pin headers keep the carrier hand-solderable.'],
used='Carrier J14-J17, bus 13/12/11, CS 2/3/4/5. Prototype P3 done. Datasheet not fetchable by Claude (analog.com blocked); bro to save it manually.',
sources=['Analog Devices MAX31856 datasheet', 'Adafruit MAX31856 guide'],
see=['Thermocouple', 'Cold-junction compensation', 'SPI', 'Chip select'],
tags=['part', 'sensor'], aliases=['MAX31856 breakout', 'MAX31856 breakouts'], kind='part', boards=[CV])

C('Tare and calibration', F, r'''**Tare** subtracts the zero-load reading; **calibration** finds the slope (counts per newton) from known weights. Together: $F = (\text{counts} - \text{tare})/k$.''',
how=['Warm up 10-15 min so offsets stop drifting.', 'Record the zero reading and store it as the tare offset.', 'Hang known masses (bench: 100 g to 2 kg; planned kettlebells 5/10/20 kg) and fit a line; the slope is $k$.'],
why=['Load cells have an arbitrary zero and a per-unit sensitivity.', 'Linearity must be checked across the range actually used, not just at small loads.', 'The UDP header carries tare and counts/N, so LC1 can display newtons, or counts if uncalibrated ($k=0$).'],
math=r'''Least squares slope over $n$ points: $k = \frac{\sum (m_i - \bar m)(c_i - \bar c)}{\sum (m_i-\bar m)^2}$. Bench: $k \approx 20\,800$ counts/kg $= 2\,121$ counts/N ($g = 9.807$).''',
used='P2 thrust: slope ≈ 20,800 counts/kg, ~1 % linear 100 g-2 kg; kettlebell sign-off pending. Pressure: software zero; second point vs gauge pending.',
see=['Load cell', 'Pressure transducer', 'Load cell counts per kg derivation', 'LC1 UDP link'],
tags=['calibration'], aliases=['tare', 'calibration', 'zeroing', 'software zero'], boards=[CV])

C('Instrumentation amplifier', F, r'''A precision differential amplifier with very high input impedance and common-mode rejection, whose gain is set by one resistor. LC1 uses a TI INA333 at gain 100 to read the igniter loop resistance.''',
how=['Two input buffers present high impedance to the source.', 'A difference stage subtracts them, rejecting common-mode ([[Common-mode voltage]]).', 'INA333 gain $G = 1 + 100\\,\\text{k}\\Omega/R_G$; $R_G = 1.01$ kΩ gives 100.'],
why=['Continuity test current is only about 1.6 mA, so a 1-2 Ω igniter drops only a few mV, riding on FIRE+.', 'Gain 100 brings that to hundreds of mV for the ADC.', '100 kΩ input resistors (D26) limit fault current into the amp and keep the sense from being a fire path.'],
math=r'''$$G = 1 + \frac{100\,\text{k}\Omega}{R_G} = 1 + \frac{100}{1.01} \approx 100$$
Loop current $I = V(FIRE^-)/R_R$, loop resistance $R = V_{diff}/I$ ([[Continuity sense]]). At 1.6 mA and 2 Ω: $V_{diff} = 3.2$ mV → 320 mV after gain.''',
used='LC1 continuity sense, paper design D26.',
sources=['TI INA333 datasheet', 'Berk launch controller paper design'],
see=['Continuity sense', 'Common-mode voltage'], tags=['analog'], aliases=['INA333', 'in-amp', 'instrumentation amp'], boards=[LC, LP])

C('MEMS package stress', F, r'''Mechanical stress on a MEMS sensor package (from copper steps, solder, vias or traces under it, or board flex) that bends the tiny silicon structure and shifts its offset.''',
how=['A MEMS accelerometer or pressure sensor measures µm-scale motion of a proof mass or membrane.', 'Uneven copper or solder under the package makes the package bend as the board warps with temperature.', 'That bending looks like acceleration or pressure: an offset that drifts with temperature.'],
why=['Bosch\'s handling and mounting instructions forbid copper, vias and mask openings under the package centre on the top layer.', 'Board 1 had a via at the BMI088 centre (FND-025) and a GND track/pour under the BMP581 (FND-026).', 'Fixing it costs nothing electrically: inner and bottom layers can still route.'],
used='Board 1 [[B1 DEC-007|DEC-007]]: rule areas keep_U2_BMI088 and keep_U4_BMP581 on F.Cu (r36).',
sources=['Bosch handling soldering and mounting instructions', 'Bosch BMI088 datasheet', 'Bosch BMP581 datasheet'],
see=['Keepout rule area', 'IMU', 'Barometer'], tags=['sensor', 'layout'], aliases=['package stress', 'MEMS stress'], boards=[B1])

C('IMU', F, r'''An **inertial measurement unit**: accelerometers and gyroscopes in one package. Board 1 has a Bosch BMI088 (±24 g accel, ±2000 °/s gyro) plus an ADXL375 (±200 g high-g accelerometer).''',
how=['MEMS proof masses deflect under acceleration; capacitive combs measure the deflection.', 'Gyros use a vibrating mass; rotation causes a Coriolis force that is measured.', 'Data comes out over SPI with interrupts for data-ready.'],
why=['Attitude control on a VTVL vehicle needs fast, low-noise rate and acceleration data.', 'The BMI088 was designed for drones, with vibration robustness.', 'The ADXL375 covers shock and landing loads beyond the BMI088 range.'],
used='U2 BMI088, U3 ADXL375 (74LVC1G32 OR gate on SDI). Middle of the board, away from switchers; package keepout per DEC-007.',
sources=['Bosch BMI088 datasheet'],
see=['MEMS package stress', 'SPI', 'Board 1'], tags=['sensor'], aliases=['BMI088', 'ADXL375', 'accelerometer', 'gyroscope'], kind='part', boards=[B1])

C('Barometer', F, r'''Board 1's Bosch BMP581 pressure sensor, used for altitude. Address 0x46 on I2C; SPI_CS tied to VDDIO; INT tied to GND so `int_en` must stay off.''',
how=['A MEMS membrane over a sealed cavity bends with air pressure; piezoresistors measure the bend.', 'Temperature is measured on-chip for compensation.', 'Altitude follows from the barometric formula.'],
why=['Altitude is a key VTVL state.', 'Its own temperature compensation fails if nearby parts heat it unevenly ([[Sensor self-heating]]).', 'So it sits 57 mm from the boost, 42 mm from the charger, 33 mm from the pyro resistors after rework.'],
math=r'''Near sea level $\Delta h \approx -\Delta P / (\rho g) \approx -8.3$ m/hPa. Barometric formula: $h = 44330\left(1 - (P/P_0)^{1/5.255}\right)$ m.''',
used='U4; pyro resistor moved from 7.0 mm to 32.7 mm away ([[B1 FND-005|FND-005]]); F.Cu keepout ([[B1 FND-026|FND-026]]).',
sources=['Bosch BMP581 datasheet'],
see=['MEMS package stress', 'Sensor self-heating', 'I2C'], tags=['sensor'], aliases=['BMP581', 'baro'], kind='part', boards=[B1])

C('Magnetometer', F, r'''Board 1's MEMSIC MMC5983MA 3-axis magnetometer (±8 G = ±800 µT range), I2C address 0x30, axes rotated 90° on the board (handled in firmware).''',
how=['Anisotropic magnetoresistive elements change resistance with field direction.', 'SET/RESET pulses flip the sensor\'s magnetisation to cancel offset.', 'Hard-iron (constant offset) and soft-iron (distortion) calibration is done with the board installed.'],
why=['Heading for the VTVL vehicle.', 'Any current on the board makes a field: the pyro pulse gives about 14.5 µT at U5 by Biot–Savart along the real copper path ([[Biot-Savart law]]).', 'Steady board currents leave a DC error that changes with load, recorded as a limitation (FND-027, DEC-008) rather than fixed.'],
math=r'''Straight-wire estimate $B = \mu_0 I/(2\pi r)$. At 3.78 A, 28.6 mm: $B = \frac{4\pi\times10^{-7}\times3.78}{2\pi\times0.0286} \approx 26\,\mu$T; the path-integrated value is 14.5 µT. Earth's field ≈ 50 µT.''',
used='U5, kept away from inductors and the pyro path. Buzzer BZ1 38 mm away; its static field is removed by hard-iron calibration.',
sources=['MEMSIC MMC5983MA datasheet'],
see=['Biot-Savart law', 'Hard-iron calibration', 'I2C'], tags=['sensor'], aliases=['MMC5983MA', 'mag', 'compass'], kind='part', boards=[B1])

C('Biot-Savart law', F, r'''The law giving the magnetic field produced by a current-carrying conductor: each small piece of current $I\,d\vec l$ contributes $d\vec B = \frac{\mu_0}{4\pi}\frac{I\,d\vec l\times\hat r}{r^2}$.''',
how=['Break the copper path into short segments.', 'Sum each segment\'s contribution at the sensor point (vector cross product).', 'For a long straight wire this integrates to $B = \\mu_0 I/(2\\pi r)$.'],
why=['It turns "keep current away from the mag" into a number: 14.5 µT at U5 during a fire.', 'It showed the old "100 µT" estimate was a crude straight-wire number for the old layout.', 'It proves the MMC5983MA will not saturate (±800 µT), so the glitch is temporary.'],
math=r'''$$\vec B(\vec r) = \frac{\mu_0}{4\pi}\int \frac{I\,d\vec l \times (\vec r - \vec r')}{|\vec r - \vec r'|^3},\qquad B_{wire} = \frac{\mu_0 I}{2\pi r}$$
Board 1 ch1 at 3.78 A: 14.5 µT at U5, 9.9 µT at U4, 5.6 µT at U2; ch2: 2.0 µT at U5. Return current modelled as a line in In1 (medium confidence).''',
used='Board 1 verification of FND-005/FND-027; bench check: fire into 1 Ω dummy and compare the mag glitch to ~15 µT.',
see=['Magnetometer', 'Pyro channel', 'Return current path'], tags=['math', 'emc'], aliases=['Biot–Savart', 'Biot Savart', 'magnetic field of a wire'], boards=[B1])

C('Hard-iron calibration', F, r'''Removing a constant magnetic offset (from magnets, steel or steady currents on the board) from a magnetometer by rotating it through all orientations and finding the centre of the measured sphere.''',
how=['Rotate the installed board through many orientations.', 'Readings trace a sphere (or ellipsoid, with soft-iron) offset from the origin.', 'Fit the sphere; subtract its centre.'],
why=['The buzzer magnet and steady 5 V currents add fixed offsets.', 'A field that *changes* with load (pyro, ports) is not fixed by hard-iron calibration, which is why FND-027 is a limitation.', 'So calibrate with the board installed and loads running.'],
see=['Magnetometer'], tags=['calibration'], aliases=['hard iron', 'soft-iron calibration'], boards=[B1])

C('Sensor self-heating', F, r'''A temperature or pressure sensor reading high because nearby parts (or its own dissipation) warm it above the air it is meant to measure.''',
how=['Heat flows from regulators, resistors and the MCU through copper and FR-4.', 'Copper planes spread heat well, so a sensor connected to a hot plane warms too.', 'TI SNOAA47 quantifies board thermal resistance; SNOA967A gives layout rules (distance, slots, symmetric paths).'],
why=['The BMP581 compensates for its own temperature, not for gradients.', 'Thermocouple cold junctions read wrong if one side is warmer.', 'The pyro limiter takes 34-38 W while firing: 7 mm from the baro was too close.'],
used='Board 1 baro distances after rework; carrier TC row on the bottom edge away from the LDO.',
sources=['TI SNOA967A Temperature sensor PCB guidelines', 'TI SNOAA47 PCB thermal resistance in temperature sensing', 'JPL PD-ED-1226 Thermal design practices'],
see=['Barometer', 'Cold-junction compensation', 'Thermal resistance'], tags=['thermal', 'sensor'], aliases=['self-heating', 'baro self-heating'], boards=[B1, CV])
