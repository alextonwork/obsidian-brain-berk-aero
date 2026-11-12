---
aliases:
  - "Pi Zero 2 W"
  - "Pi Zero 2 WH"
  - "Raspberry Pi"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 2 perception board]]"
---

# Raspberry Pi Zero 2 W

> [!info] Part
> Raspberry Pi single-board computer, quad Cortex-A53, Wi-Fi, CSI camera port. The WH version has the 2x20 header pre-soldered.

## What it does on our boards
- [[Board 2 perception board|Board 2]] **J3**: the WH sits face-down on a 2x20 8.5 mm socket with M2.5 standoffs. Runs the [[OV5647]] camera (CSI) and the [[AMG8833]] (I2C1). Fed from 5V_PI through the [[TPS22918]].

## Why this part
Small, cheap, runs Linux camera stacks; the supervisor [[STM32G071RB|STM32]] covers the things it is bad at (fast boot, CAN, hard real time).

## Key numbers
Budget 1.2 A for the Pi with camera (UNK-201, to be measured on the bench).

## What to watch
- Never plug the Pi's own USB power while it sits on Board 2 (UNK-203).
- About 0.11 V drop at full load to pin 2 (FND-205); check Pi temperature face-down at full load (FND-211).
- When the Pi is off, set the STM32 lines to it as inputs so they do not back-feed it.

## Related
- [[TPS22918]]
- [[STM32G431]]
