---
aliases:
  - "Board 3"
tags:
  - system
  - board
type: board
cssclasses:
  - bk-board
---

# Board 3 gimbal board

> [!info] Context node (not designed yet)
> STM32G431 driving 4 TMC2300 stepper drivers (STEP/DIR, UART config) for 4 GW12T-10BY steppers at 5 V, with 4 remote AS5048A encoders. Powered from [[Board 1]] port J_PWR2 (estimated 0.59 A typical, 1.19 A peak). Only Board 3's port carries MOTOR_EN.

Its estimate set R23 = 68.1k on Board 1 (1.39–1.82 A limit).

## Related
- [[VTVL avionics system]]
- [[Load switch]]
