---
aliases:
  - "MMC5983MA"
  - "mag"
  - "compass"
tags:
  - sensor
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
---

# Magnetometer

> [!abstract] Definition
> [[Board 1]]'s MEMSIC MMC5983MA 3-axis magnetometer (±8 G = ±800 µT range), [[I2C]] address 0x30, axes rotated 90° on the board (handled in firmware).

## On our boards

![[mag_board1_pcb.png]]
**Board 1 PCB.** U5 (MMC5983MA) with its MAG_CAP set/reset capacitor (green), kept away from pyro current (FND-005).

![[mag_board1_sch.png]]
**Board 1 schematic.**

![[mag_board1_3d.png]]
**Board 1 3D.**

![[magnetometer_heading.gif]]
**GIF.** Heading comes from the field direction in the board frame (after hard/soft-iron calibration).

## How it works (3 layers of "how?")

- **How?** Anisotropic magnetoresistive elements change resistance with field direction.

  - **And how does that work?** SET/RESET pulses flip the sensor's magnetisation to cancel offset.

    - **And how does that work?** Hard-iron (constant offset) and soft-iron (distortion) calibration is done with the board installed.

## Why it matters (3 layers of "why?")

- **Why?** Heading for the [[VTVL avionics system|VTVL]] vehicle.

  - **But why?** Any current on the board makes a field: the pyro pulse gives about 14.5 µT at U5 by Biot–Savart along the real copper path ([[Biot-Savart law]]).

    - **But why?** Steady board currents leave a DC error that changes with load, recorded as a limitation (FND-027, DEC-008) rather than fixed.

## The math
Straight-wire estimate $B = \mu_0 I/(2\pi r)$. At 3.78 A, 28.6 mm: $B = \frac{4\pi\times10^{-7}\times3.78}{2\pi\times0.0286} \approx 26\,\mu$T; the path-integrated value is 14.5 µT. Earth's field ≈ 50 µT.

## How we used it
U5, kept away from inductors and the pyro path. Buzzer BZ1 38 mm away; its static field is removed by [[Hard-iron calibration|hard-iron calibration]].

## Sources
- [[MEMSIC MMC5983MA datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#DC ground currents upset magnetometers]]

## Figures
![[plot_biot_savart.png]]

## Related
- [[Biot-Savart law]]
- [[Hard-iron calibration]]
- [[I2C]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
