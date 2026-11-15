---
aliases:
  - "B3 DEC-302"
tags:
  - decision
  - b3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 gimbal board]]"
---

# B3 DEC-302 MCU STM32G431CBT6 (LQFP-48, same die as the WeAct G431

**Board:** [[Board 3 gimbal board]]  
**Record:** `DEC-302` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | MCU [[STM32G431\|STM32G431CBT6]] (LQFP-48, same die as the WeAct G431 bench boards). Pin map: STEP1..4 on TIM1/TIM2/TIM3/TIM4 CH1 (PA8, PA0, PB4, PB6) so each motor gets its own step timer; DIR on PB13, PB15, PB9, PA15; DIAG1..4 on PA1, PA9, PA10, PB5 (EXTI 1, 9, 10, 5); [[SPI\|SPI1]] PA5/PA6/PA7 with CS on PA4, PB0, PB1, PB2; USART3 PB10/PB11 to the [[TMC2300]] single-wire bus; USART2 PA2/PA3 on the SWD header; FDCAN1 on PA11/PA12; [[SYNC link Board 1 to box\|SYNC]] on PB14 (TIM15_CH1 capture); MOTOR_EN readback PB7 (EXTI 7); VMOT sense PB12 (ADC1_IN11); 8 MHz HSE crystal on PF0/PF1 |
| Why | FDCAN must not use PB8: PB8 is BOOT0, and the transceiver RXD idles high, which would boot the ROM loader. The bench boards used PB8/PB9 for CAN, so firmware changes only the pin mux. PB3 (SWO) and PB4 (NJTRST) come out of reset in debug mode, so neither drives the driver enable. CAN needs a crystal clock |
| Sources | [[B3 SRC-302 KiCad 7 symbol MCU_ST_STM32G4STM32G431CBTx with pin\|SRC-302]] (pin alternate functions); [[B3 SRC-304 TJA1051 high-speed CAN transceiver; KiCad symbol\|SRC-304]]; [[B3 SRC-001 VTVL Avionics Architecture & Interface Spec\|SRC-001]] |
| Status | ACCEPTED 2026-11-12 (review thread under bro's delegation) |
