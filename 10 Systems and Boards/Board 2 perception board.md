---
aliases:
  - "Board 2"
  - "Boards 2/3"
  - "Boards 2 and 3"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 2 perception board

> [!info] Context node (not designed yet)
> Raspberry Pi Zero 2 W plus an STM32G431 supervisor. TF-Luna lidar on the [[STM32G071RB|STM32]] UART; AMG8833 thermal camera and OV5647 camera on the Pi. Powered from [[Board 1]] port J_PWR1 (estimated 0.82 A typical, 1.58 A peak).

Why it matters to Board 1: its estimated peak current set the port [[Current limiting|current limit]] R21 = 53.6k ([[B1 DEC-003 Port current limits R21 = 53.6k (1.80-2.28 A) and R23 =|DEC-003]]) and is still an unknown ([[B1 UNK-002 Board 23 real 5 V current|UNK-002]]). It must terminate the [[CAN bus]] with 120 Ω because Board 1 sits mid-bus, and its [[SYNC link Board 1 to box|SYNC]] input must be high-Z with no [[Pull-up resistor|pull-down]] stronger than 10k.

## Related
- [[VTVL avionics system]]
- [[CAN bus termination]]
