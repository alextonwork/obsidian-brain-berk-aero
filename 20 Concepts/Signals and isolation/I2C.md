---
aliases:
  - "I²C"
  - "SDA"
  - "SCL"
  - "I2C bus"
tags:
  - bus
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# I2C

> [!abstract] Definition
> A two-wire bus (SDA data, SCL clock), open-drain with [[Pull-up resistor|pull-ups]], where each device has a 7-bit address.

## On our boards

![[i2c2_board1_pcb.png]]
**Board 1 PCB.** R25/R26 (2.2 kΩ) pull up I2C_SDA/SCL near A1 (Teensy 4.1); the bus runs to U4 (BMP581), U5 (MMC5983MA) and U8 (BQ25622).

![[i2c2_board1_sch.png]]
**Board 1 schematic.**

![[i2c2_board1_3d.png]]
**Board 1 3D.**

![[i2c_pullup_rise_time.gif]]
**GIF.** Open-drain lines rise only through the pull-up: smaller R = faster edge, more sink current.

## How it works (3 layers of "how?")

- **How?** Lines are pulled high by resistors; any device can pull low.

  - **And how does that work?** The master sends a start, the address and read/write, and each byte is acknowledged.

    - **And how does that work?** Speed is limited by the pull-ups charging the bus capacitance (100/400 kHz typical).

## Why it matters (3 layers of "why?")

- **Why?** It needs only two pins for many slow devices: charger, baro, magnetometer.

  - **But why?** Addresses must be unique: [[BQ25622]] 0x6B, [[Barometer|BMP581]] 0x46, [[Magnetometer|MMC5983MA]] 0x30.

    - **But why?** It is slow and capacitive, so it tolerates the autorouted sensor-area traces on [[Board 1]].

## How we used it
- Board 1: BQ25622 (set VREG 4.35 V at every boot), BMP581 (SPI_CS tied high for I2C), MMC5983MA. I2C runs under U8, checked it doesn't cross the SW [[Copper pour|pour]].

## How it fails if done wrong
Missing pull-ups → bus never goes high. Running SDA/SCL across a [[Switch node|switch node]] couples edges into the data.

## Sources
- [[TI BQ25622 datasheet]]
- [[Bosch BMP581 datasheet]]
- [[MEMSIC MMC5983MA datasheet]]

## Related
- [[SPI]]
- [[Pull-up resistor]]
- [[BQ25622]]
