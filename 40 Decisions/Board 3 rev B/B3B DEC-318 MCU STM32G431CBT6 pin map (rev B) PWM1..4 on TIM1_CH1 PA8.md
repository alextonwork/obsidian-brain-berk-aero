---
aliases:
  - "B3B DEC-318"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-318 MCU STM32G431CBT6 pin map (rev B) PWM1..4 on TIM1_CH1 PA8

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-318` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | MCU [[STM32G431\|STM32G431CBT6]] pin map (rev B): PWM1..4 on TIM1_CH1 PA8, TIM2_CH1 PA0, TIM3_CH1 PB4, TIM4_CH1 PB6 (one timer per servo, 50–333 Hz); ISERVO_ADC PA1 (ADC1_IN2), VSA_ADC PB12 (ADC1_IN11), VSB_ADC PB11 (ADC12_IN14), VBAT_ADC PB15 (ADC2_IN15). Unchanged from rev A: [[SPI\|SPI1]] + 4 CS, FDCAN1 PA11/PA12, [[SYNC link Board 1 to box\|SYNC]] PB14, MOTOR_EN readback PB7, DRV_EN_MCU, FAULT_DRV, LED, SWD + USART2, 8 MHz HSE. Pins freed by the steppers are left unconnected |
| Why | Same timers as rev A's STEP pins, so the timer setup carries over. ADC pins chosen from the symbol's alternate-function list |
| Sources | [[B3B SRC-302 KiCad 7 symbol MCU_ST_STM32G4STM32G431CBTx with pin\|SRC-302]] (pin alternate functions); [[B3B SRC-304 TJA1051 high-speed CAN transceiver; KiCad symbol\|SRC-304]] |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
