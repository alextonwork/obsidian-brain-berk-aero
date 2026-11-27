---
aliases:
  - "CS"
  - "CS pin"
  - "chip-select"
tags:
  - bus
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Chip select

> [!abstract] Definition
> The active-low line that tells one [[SPI]] device "you are being addressed". Every other device on the bus must ignore the clock and release MISO.

## On our boards

![[cs_board1_pcb.png]]
**Board 1 PCB.** Separate CS lines (green/magenta) for U2 (BMI088) and U3 (ADXL375) on the shared SPI0.

![[cs_board1_sch.png]]
**Board 1 schematic.**

![[cs_board1_3d.png]]
**Board 1 3D.**

![[spi_chip_select_board1.gif]]
**GIF.** Clock runs to everyone; only the device whose CS is low listens and drives MISO.

## How it works (3 layers of "how?")

- **How?** Each device has its own CS GPIO.

  - **And how does that work?** Firmware drives it low for a transaction and high after.

    - **And how does that work?** A [[Pull-up resistor|pull-up]] keeps it deselected through reset.

## Why it matters (3 layers of "why?")

- **Why?** A wrong CS pin means the device never responds, or two devices answer at once.

  - **But why?** Bench lesson: [[Teensy 4.1|Teensy]] pin 0 is [[ADS1220]] CS, not GND.

    - **But why?** [[MAX31856]] CS miswire gives 0.00 °C with fault 0x00, which looks like a valid reading.

## How we used it
Box: TC CS 2/3/4/5, ADS1220 #1 CS 0, ADS1220 #2 CS 6. [[Board 1]]: [[Barometer|BMP581]] SPI_CS tied to VDDIO to force [[I2C]] mode.

## Related
- [[SPI]]
- [[MAX31856]]
- [[ADS1220]]
