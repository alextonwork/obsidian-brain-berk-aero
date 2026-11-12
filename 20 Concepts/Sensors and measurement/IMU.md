---
aliases:
  - "BMI088"
  - "ADXL375"
  - "accelerometer"
  - "gyroscope"
tags:
  - sensor
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
---

# IMU

> [!abstract] Definition
> An **inertial measurement unit**: accelerometers and gyroscopes in one package. [[Board 1]] has a Bosch BMI088 (±24 g accel, ±2000 °/s gyro) plus an ADXL375 (±200 g high-g accelerometer).

## How it works (3 layers of "how?")

- **How?** MEMS proof masses deflect under acceleration; capacitive combs measure the deflection.

  - **And how does that work?** Gyros use a vibrating mass; rotation causes a Coriolis force that is measured.

    - **And how does that work?** Data comes out over [[SPI]] with interrupts for data-ready.

## Why it matters (3 layers of "why?")

- **Why?** Attitude control on a [[VTVL avionics system|VTVL]] vehicle needs fast, low-noise rate and acceleration data.

  - **But why?** The BMI088 was designed for drones, with vibration robustness.

    - **But why?** The ADXL375 covers shock and landing loads beyond the BMI088 range.

## How we used it
U2 BMI088, U3 ADXL375 (74LVC1G32 OR gate on SDI). Middle of the board, away from switchers; package [[Keepout rule area|keepout]] per DEC-007.

## Sources
- [[Bosch BMI088 datasheet]]

## Related
- [[MEMS package stress]]
- [[SPI]]
- [[Board 1]]
