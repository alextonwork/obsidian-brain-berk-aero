---
aliases:
  - "TF Luna"
  - "lidar"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 2 perception board]]"
---

# TF-Luna

> [!info] Part
> Benewake single-point ToF lidar, 0.2-8 m, UART or [[I2C]].

## What it does on our boards
- [[Board 2 perception board|Board 2]] **J5** (JST-GH 6p): [[STM32G071RB|STM32]] USART2 through 100 Ohm series, CFG pin left open for UART mode, 5 V through ferrite FB2 + 10 uF ([[B2 DEC-216 TF-Luna on USART2 (PA2PA3) via 100 Ohm series, CFG pin 5|DEC-216]]).

## Why this part
Gives height above ground for landing; the STM32 reads it directly so it works even while the Pi boots.

## What to watch
- The JST-GH cable must be same-direction (UNK-207).

## Related
- [[Ferrite bead]]
- [[STM32G431]]
