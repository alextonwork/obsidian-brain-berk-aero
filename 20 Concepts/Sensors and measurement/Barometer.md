---
aliases:
  - "BMP581"
  - "baro"
tags:
  - sensor
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
---

# Barometer

> [!abstract] Definition
> [[Board 1]]'s Bosch BMP581 [[Pressure transducer|pressure sensor]], used for altitude. Address 0x46 on [[I2C]]; SPI_CS tied to VDDIO; INT tied to GND so `int_en` must stay off.

## On our boards

![[baro_board1_pcb.png]]
**Board 1 PCB.** U4 (BMP581) on I2C (green/magenta), with an F.Cu keepout under it (FND-026).

![[baro_board1_sch.png]]
**Board 1 schematic.**

![[baro_board1_3d.png]]
**Board 1 3D.**

![[barometer_altitude_bmp581.gif]]
**GIF.** $h=44330\,(1-(p/p_0)^{1/5.255})$ m.

## How it works (3 layers of "how?")

- **How?** A MEMS membrane over a sealed cavity bends with air pressure; piezoresistors measure the bend.

  - **And how does that work?** Temperature is measured on-chip for [[Compensation network|compensation]].

    - **And how does that work?** Altitude follows from the barometric formula.

## Why it matters (3 layers of "why?")

- **Why?** Altitude is a key [[VTVL avionics system|VTVL]] state.

  - **But why?** Its own temperature compensation fails if nearby parts heat it unevenly ([[Sensor self-heating]]).

    - **But why?** So it sits 57 mm from the boost, 42 mm from the charger, 33 mm from the pyro resistors after rework.

## The math
Near sea level $\Delta h \approx -\Delta P / (\rho g) \approx -8.3$ m/hPa. Barometric formula: $h = 44330\left(1 - (P/P_0)^{1/5.255}\right)$ m.

## How we used it
U4; pyro resistor moved from 7.0 mm to 32.7 mm away ([[B1 FND-005 Pyro limiter 7 mm from baro, 10.6 mm from mag|FND-005]]); F.Cu [[Keepout rule area|keepout]] ([[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the|FND-026]]).

## Sources
- [[Bosch BMP581 datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SNOA967A Temperature sensor PCB guidelines#Place the sensor away from heat sources (2.2)]]

## Related
- [[MEMS package stress]]
- [[Sensor self-heating]]
- [[I2C]]
- [[TI SNOA967A Temperature sensor PCB guidelines]]
