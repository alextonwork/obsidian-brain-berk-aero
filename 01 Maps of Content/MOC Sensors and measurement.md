---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Sensors and measurement

[[00 Home]] · [[Glossary]]

> [!tip] Load cell, pressure, temperature, IMU, baro, mag and how they are read.

22 notes.

| Note | What it is |
|---|---|
| [[ADS1220]] | TI's 24-bit delta-sigma ADC with a PGA (gain 1-128), two [[Differential signal\|differential]] or four single-ended inputs, external reference inputs and [[SPI]]. The [[Static test measurement box\|static test box]] uses t |
| [[Anti-alias filter]] | A low-pass filter in front of an ADC that removes frequencies above half the sample rate, which would otherwise fold back as false low-frequency signals. |
| [[Barometer]] | [[Board 1]]'s Bosch BMP581 pressure sensor, used for altitude. Address 0x46 on [[I2C]]; SPI_CS tied to VDDIO; INT tied to GND so `int_en` must stay off. |
| [[Biot-Savart law]] | The law giving the magnetic field produced by a current-carrying conductor: each small piece of current $I\,d\vec l$ contributes $d\vec B = \frac{\mu_0}{4\pi}\f |
| [[Cold-junction compensation]] | Correcting a thermocouple reading for the temperature of the point where its wires join the copper circuit, which is measured separately. |
| [[Delta-sigma ADC]] | An ADC that samples very fast with a 1-bit (or few-bit) quantiser in a feedback loop and gets resolution by digital filtering and decimation. |
| [[Hard-iron calibration]] | Removing a constant magnetic offset (from magnets, steel or steady currents on the board) from a magnetometer by rotating it through all orientations and findin |
| [[IMU]] | An **inertial measurement unit**: accelerometers and gyroscopes in one package. Board 1 has a Bosch BMI088 (±24 g accel, ±2000 °/s gyro) plus an ADXL375 (±200 g |
| [[Instrumentation amplifier]] | A precision differential amplifier with very high input impedance and [[Common-mode voltage\|common-mode rejection]], whose gain is set by one resistor. [[LC1]] uses a TI INA333 at gain 100 |
| [[Load cell]] | A metal beam with four **strain gauges** bonded to it and wired as a Wheatstone bridge. Force bends the beam, the gauges stretch or compress, their resistan |
| [[MAX31856]] | Analog Devices thermocouple-to-digital converter with cold-junction compensation, fault detection and SPI. Four Adafruit-style breakouts are on [[Carrier v3\|the carrier]]. |
| [[MEMS package stress]] | Mechanical stress on a MEMS sensor package (from copper steps, solder, [[Via\|vias]] or traces under it, or [[Board flex\|board flex]]) that bends the tiny silicon structure and shifts  |
| [[Magnetometer]] | Board 1's MEMSIC MMC5983MA 3-axis magnetometer (±8 G = ±800 µT range), I2C address 0x30, axes rotated 90° on the board (handled in firmware). |
| [[Pressure transducer]] | A 5 V-powered sensor with a 0.5-4.5 V ratiometric output for 0-80 psi (per the parts sheet; exact model and range not verified). It measures chamber or feed pre |
| [[Programmable gain amplifier]] | An amplifier inside an ADC whose gain is set by a register (ADS1220: 1 to 128), used to stretch a small signal over the ADC's full range. |
| [[Ratiometric measurement]] | Measuring a sensor against the **same** voltage that powers it, so supply changes cancel out of the result. |
| [[Sensor self-heating]] | A temperature or pressure sensor reading high because nearby parts (or its own dissipation) warm it above the air it is meant to measure. |
| [[Strain gauge]] | A resistive foil sensor whose resistance changes in proportion to strain: $\Delta R / R = GF\,\varepsilon$. |
| [[Tare and calibration]] | **Tare** subtracts the zero-load reading; **calibration** finds the slope (counts per newton) from known weights. Together: $F = (\text{counts} - \text{tare})/k |
| [[Thermocouple]] | Two dissimilar metal wires joined at a hot junction. A temperature difference along the wires makes a small voltage (Seebeck effect, about 41 µV/°C for type K). |
| [[Voltage divider]] | Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$. |
| [[Wheatstone bridge]] | Four resistors in a diamond, excited across one diagonal and read across the other. When balanced the output is zero; any small change in one arm gives an outpu |
