---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Signals and isolation

[[00 Home]] · [[Glossary]]

> [!tip] Buses, links between boxes, grounding between systems, user interface.

25 notes.

| Note | What it is |
|---|---|
| [[CAN bus]] | **Controller Area Network**: a two-wire [[Differential signal\|differential]], multi-drop bus where every node can transmit, and collisions are resolved bit by bit without losing the wi |
| [[CAN bus termination]] | A 120 Ω resistor across CAN_H and CAN_L at **each of the two physical ends** of the bus, matching the twisted pair's [[Microstrip impedance\|characteristic impedance]] so edges are absor |
| [[CRC32]] | A 32-bit **cyclic redundancy check**: the remainder of dividing the message (as a polynomial over GF(2)) by a fixed generator polynomial. The receiver recompute |
| [[Chassis bond]] | A deliberate connection between a circuit's ground and the metal enclosure or frame (chassis). It sets where the enclosure's potential sits and gives fault and  |
| [[Chip select]] | The active-low line that tells one SPI device "you are being addressed". Every other device on the bus must ignore the clock and release MISO. |
| [[Common impedance coupling]] | Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance b |
| [[Common-mode voltage]] | The **average** voltage of a differential pair relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signa |
| [[Countdown dial]] | [[LC1]]'s 12-position selector that sets the firmware countdown: positions 1-6 are 10, 15, 20, 30, 45 and 60 s, read as an analog voltage from a resistor ladder; po |
| [[Ethernet]] | Wired 10/100 Mbit networking over twisted pairs, with a transformer ("magnetics") at each end of every link. |
| [[Floating input]] | A logic or ADC input that is connected to nothing (or to a high-impedance source that is off). Its voltage drifts with leakage and coupled noise, so it reads ga |
| [[GPS antenna feed]] | The RF trace from [[Board 1]]'s u.FL connector (J_GPS1) to the MAX-M10S GPS module's RF_IN pin, plus the antenna bias network (L3/R8/C14) that powers an active ante |
| [[Galvanic isolation]] | **Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a |
| [[Ground loop]] | A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). Th |
| [[I2C]] | A two-wire bus (SDA data, SCL clock), open-drain with pull-ups, where each device has a 7-bit address. |
| [[LC1 UDP link]] | The Ethernet/UDP protocol between the [[Static test measurement box\|static test box]] and the launch controller LC1 (draft v0.2, 2026-11-12). The box broadcasts thrust and pressure on **po |
| [[LoRa radio link]] | Board 1's telemetry radio: an [[RFM96W]] (Semtech SX1276 LoRa) breakout at 433 MHz on SPI1, sending to a ground station that bridges to the laptop on 127.0.0.1:9002 |
| [[Memory LCD]] | A Sharp memory-in-pixel LCD: each pixel holds its state in a tiny SRAM cell, so the display is reflective, needs no backlight and draws microwatts while static. |
| [[Optocoupler]] | An **optocoupler** (opto-isolator) is an LED and a phototransistor in one package, facing each other across a clear insulating gap. Current through the LED make |
| [[Pull-up resistor]] | A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low. |
| [[Quadrature encoder]] | A rotary knob with two switch outputs (A and B) 90° out of phase. The order in which they change tells the direction; the count of changes tells how far. |
| [[Reflection]] | When a fast edge on a transmission line meets a change of impedance, part of it bounces back. The size and sign are set by the reflection coefficient. |
| [[SPI]] | **Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one chip-select per device. The master clocks |
| [[SYNC link Board 1 to box]] | The one-wire time-alignment link from Board 1 ([[VTVL avionics system\|VTVL]] flight computer) to the static test box. At the ignition command Board 1 sends a ~10 ms high pulse; the  |
| [[Static IP addressing]] | Each device is given a fixed IP address by hand instead of asking a DHCP server. On the test stand there is no router, so a static scheme is the only one that a |
| [[Status lamps]] | LC1's twelve front-panel LEDs in one row, in panel order: POWER, CHG, ARMED, HOT, SAFE, CONT green, CONT red, READY, HOLD, COUNTDOWN, [[Key switch and ABORT\|ABORT]], FAULT. |
