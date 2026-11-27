---
aliases:
  - "SPI bus"
  - "SPI1"
  - "MISO"
  - "MOSI"
  - "SCK"
tags:
  - bus
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# SPI

> [!abstract] Definition
> **Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one [[Chip select|chip-select]] per device. The master clocks bits; the selected slave answers on MISO.

## On our boards

![[spi2_board1_pcb.png]]
**Board 1 PCB.** SPI0 SCK/MOSI from A1 (Teensy 4.1) to U2 (BMI088) and U3 (ADXL375); the radio uses SPI1.

![[spi2_board1_3d.png]]
**Board 1 3D.**

![[spi_mode0_byte.gif]]
**GIF.** Full duplex: one bit out on MOSI and one in on MISO per clock.

## How it works (3 layers of "how?")

- **How?** The master pulls one CS low to select a device.

  - **And how does that work?** It toggles SCK; both sides shift one bit per edge (mode 0/1/2/3 sets the clock polarity and phase).

    - **And how does that work?** Devices not selected must release MISO (tri-state), or they fight on the shared line.

## Why it matters (3 layers of "why?")

- **Why?** It is fast (MHz) and simple, ideal for ADCs ([[ADS1220]]), thermocouple chips ([[MAX31856]]), IMUs and the [[LoRa radio link|LoRa]] radio.

  - **But why?** Each device needs its own CS pin, which is why [[Static test measurement box|the box]] pin map has CS 2/3/4/5 for the four MAX31856 and 0/6 for the ADS1220s.

    - **But why?** A device that does not release MISO breaks the bus, which is why [[Board 1]] puts a 74LVC1G32 OR gate on the [[IMU|ADXL375]] SDI, as ADI recommends.

## How we used it
- Box: SPI bus 13/12/11 (SCK/MISO/MOSI) for four MAX31856 and two ADS1220.
- Board 1: sensors on SPI; [[RFM96W]] radio on SPI1 (`SPI1.setMISO(39)`); SPI runs 50-70 mm, fine at a few MHz.
- [[LC1]]: [[Memory LCD|Sharp memory LCD]] and [[LC1 UDP link|W5500]] on cabled SPI.

## How it fails if done wrong
CS miswire → device never answers; on the MAX31856 a CS fault read 0.00 °C with fault 0x00 (bench lesson).

## Sources
- [[TI ADS1220 datasheet]]
- [[Analog Devices MAX31856 datasheet]]
- [[PJRC Teensy 4.1 pinout cards]]

## Related
- [[I2C]]
- [[Chip select]]
- [[ADS1220]]
- [[MAX31856]]
