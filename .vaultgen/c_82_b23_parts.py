"""Part notes for Board 2 (perception) and Board 3 (gimbal), cleared for fabrication 2026-11-12."""
from c_80_parts import P
B2, B3 = 'Board 2 perception board', 'Board 3 gimbal board'

P('STM32G431', 'ST Cortex-M4F microcontroller at 170 MHz with FDCAN, fast timers, ADCs. Both boards use the STM32G431CBT6 (LQFP-48), the same die as the WeAct G431 bench boards.',
  '- Board 2: supervisor next to the Pi. Reads the TF-Luna on USART2, CAN-FD to Board 1 on FDCAN1 (PA11/PA12), SYNC on PA8, drives FAULT_N and the Pi power switch.\n'
  '- Board 3: motor controller. STEP1..4 on TIM1-TIM4 CH1, DIR and DIAG per motor, SPI1 to four encoders, USART3 to the TMC2300 UART bus, VMOT sense on the ADC.',
  'Same chip family as the bench boards, so firmware carries over; it has FDCAN and enough independent timers for four step outputs.',
  '- **PB8 is BOOT0**: CAN must not use PB8/PB9 like the bench boards, or the transceiver RXD idling high boots the ROM loader ([[B2 DEC-205|B2 DEC-205]], [[B3 DEC-302|B3 DEC-302]]).\n'
  '- FDCAN needs the 8 MHz HSE crystal, not the internal RC ([[B2 DEC-206|B2 DEC-206]]).\n- Pin tables still to be cross-checked by hand against DS12589 ([[B3 FND-303|B3 FND-303]]).',
  [B2, B3], [], ['CAN bus', 'SPI', 'Chip select'], ['STM32G431CBT6', 'G431'])

P('Raspberry Pi Zero 2 W', 'Raspberry Pi single-board computer, quad Cortex-A53, Wi-Fi, CSI camera port. The WH version has the 2x20 header pre-soldered.',
  '- Board 2 **J3**: the WH sits face-down on a 2x20 8.5 mm socket with M2.5 standoffs. Runs the OV5647 camera (CSI) and the AMG8833 (I2C1). Fed from 5V_PI through the TPS22918.',
  'Small, cheap, runs Linux camera stacks; the supervisor STM32 covers the things it is bad at (fast boot, CAN, hard real time).',
  '- Never plug the Pi\'s own USB power while it sits on Board 2 (UNK-203).\n- About 0.11 V drop at full load to pin 2 (FND-205); check Pi temperature face-down at full load (FND-211).\n- When the Pi is off, set the STM32 lines to it as inputs so they do not back-feed it.',
  [B2], [], ['TPS22918', 'STM32G431'], ['Pi Zero 2 W', 'Pi Zero 2 WH', 'Raspberry Pi'],
  numbers='Budget 1.2 A for the Pi with camera (UNK-201, to be measured on the bench).')

P('TPS22918', 'TI 5.5 V, 2 A load switch with adjustable rise time (CT) and quick output discharge (QOD).',
  '- Board 2 **U2**: switches 5 V to the Pi. ON pulled up 100k (Pi on by default), STM32 PA4 pulls it low to power-cycle the Pi. CT 2.2 nF gives about 1.2 ms rise; QOD to VOUT through 100 Ohm ([[B2 DEC-203|DEC-203]], [[B2 DEC-217|DEC-217]]).',
  'Lets the supervisor really drop the Pi rail, with soft start to limit inrush into the Pi\'s capacitors. Chosen over the TPS22917 on stock (DEC-214).',
  '- The switch plus TVS D1 are the only protection against back-powering through the Pi\'s GPIO 5 V pins.',
  [B2], [], ['Load switch', 'Soft start', 'Inrush current'], ['U2 Board 2'])

P('AMG8833', 'Panasonic Grid-EYE 8x8 thermal array sensor, I2C. Used as the Adafruit 3538 breakout.',
  '- Board 2 **J4** (Qwiic/STEMMA QT 4p): powered from the Pi\'s 3V3 on the Pi\'s I2C1 (GPIO2/3) ([[B2 DEC-204|DEC-204]]).',
  'A ready breakout on a standard cable: no thermal-sensor layout on Board 2 at all.',
  '- Buy the Qwiic/STEMMA QT 4p cable with it.', [B2], [], ['I2C'], ['Grid-EYE', 'Adafruit 3538'])

P('OV5647', '5 MP camera module for the Raspberry Pi CSI port.',
  '- Board 2: the FFC goes straight to the Pi\'s CSI port; nothing on the PCB.',
  'Standard Pi camera, cheap, supported by the Pi camera stack.',
  '- The Pi Zero needs the **22-pin** Zero FFC, not the standard 15-pin cable.', [B2], [], ['Raspberry Pi Zero 2 W'], ['Pi camera'])

P('TF-Luna', 'Benewake single-point ToF lidar, 0.2-8 m, UART or I2C.',
  '- Board 2 **J5** (JST-GH 6p): STM32 USART2 through 100 Ohm series, CFG pin left open for UART mode, 5 V through ferrite FB2 + 10 uF ([[B2 DEC-216|DEC-216]]).',
  'Gives height above ground for landing; the STM32 reads it directly so it works even while the Pi boots.',
  '- The JST-GH cable must be same-direction (UNK-207).', [B2], [], ['Ferrite bead', 'STM32G431'], ['TF Luna', 'lidar'])

P('TMC2300', 'ADI Trinamic low-voltage 2-phase stepper driver, 2-11 V, up to 1.2 A RMS, StealthChop, UART configuration, STEP/DIR.',
  '- Board 3: four drivers, one per motor, UART addresses 0-3 on one shared PDN_UART line, VIO 3.3 V, 1.5 Ohm sense resistors, enable from the MOTOR_EN AND gate ([[B3 DEC-310|DEC-310]], [[B3 DEC-303|DEC-303]]).',
  'Runs small steppers straight from 5 V, quiet, and fully configurable over one UART wire.',
  '- Each driver needs 10 uF + 100 nF on VS at the pin and 100 nF on 1V8OUT straight to the die pad ([[B3 DEC-305|DEC-305]], [[B3 DEC-313|DEC-313]]).\n- Firmware current cap about 110 mA, zero standstill current, no simultaneous start ([[B3 FND-301|FND-301]]).',
  [B3], [], ['Decoupling capacitor', 'GW12T-10BY stepper'], ['TMC2300-LA'])

P('GW12T-10BY stepper', 'Small 5 V geared stepper motor with a self-locking worm gear, 39 Ohm coils, about 128 mA.',
  '- Board 3: four of them move the vanes, on PicoBlade 4p connectors J4-J7 (1 B2, 2 B1, 3 A1, 4 A2) ([[B3 DEC-311|DEC-311]]).',
  'The worm gear holds the vane when the driver is off, so a disabled driver is a safe state.',
  '- Meter a lead before use: about 39 Ohm across pins 1-2 and 3-4, open between pairs (UNK-302).\n- If it skips steps at 5 V, fit the 8 V boost (remove R1 first).',
  [B3], [], ['TMC2300'], ['GW12T-10BY', 'stepper motor'])

P('AS5048A', 'ams 14-bit absolute magnetic rotary encoder, SPI.',
  '- Board 3: four remote encoder boards on 305 mm JST-GH 6p leads, 3.3 V mode, own AP2112K-3.3 supply, per-port chip select, ESD and series resistors ([[B3 DEC-306|DEC-306]]).',
  'Absolute angle on power-up, so the gimbal knows the vane position without homing.',
  '- The breakout must run in 3.3 V mode (VDD3V tied to VDD5V) with 10 uF + 100 nF on the encoder board (UNK-301).',
  [B3], [], ['SPI', 'Chip select'], ['AS5048', 'magnetic encoder'])

P('74LVC1G08', 'Single 2-input AND gate, 1.65-5.5 V, Ioff (partial power-down) inputs.',
  '- Board 3: MOTOR_EN from Board 1 AND the MCU\'s DRV_EN, both with 100k pull-downs; the output enables all four TMC2300s and the MOTORS LED ([[B3 DEC-303|DEC-303]]).',
  'One gate gives Board 1 a hardware veto, and Ioff means MOTOR_EN driven while Board 3 is unpowered cannot back-power it.',
  '- Both inputs default low, so motors are off unless both sides agree.', [B3], [], ['Partial power-down Ioff', 'Pull-up resistor'], [])

P('TPD4E05U06', 'TI 4-channel low-capacitance ESD protection array.',
  '- Board 3: ESD on the encoder SPI lines that leave the board on long leads.',
  'Long encoder leads are where static gets in.',
  '- Only at Arrow with 3k MOQ; alternate Tech Public TPD4E05U06DQAR (LCSC C2827646), same pinout. Bro picks one at order time ([[B3 FND-307|FND-307]]).',
  [B3], [], ['TVS diode', 'AS5048A'], [])

P('MT3608', 'Small 2 A-switch boost converter, up to 24 V out.',
  '- Board 3 **U1**, not fitted: optional 8 V motor supply (R6/R7 124k/10k) if the steppers skip steps at 5 V ([[B3 DEC-304|DEC-304]]).',
  'Cheap, tiny, enough for four small steppers.',
  '- Never fit R1 and R2 together: it ties the 8 V boost output to the 5 V input.\n- FND-305 must be closed before the boost is ever fitted.',
  [B3], ['TI SLVA773 Five steps to a good boost layout'], ['Boost converter'], [])
