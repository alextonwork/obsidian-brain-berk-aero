---
aliases:
  - "package stress"
  - "MEMS stress"
tags:
  - sensor
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# MEMS package stress

> [!abstract] Definition
> Mechanical stress on a MEMS sensor package (from copper steps, solder, [[Via|vias]] or traces under it, or [[Board flex|board flex]]) that bends the tiny silicon structure and shifts its offset.

## On our boards

![[mems_board1_pcb.png]]
**Board 1 PCB.** U2 (BMI088): SCK/MISO vias now sit at the east body edge, outside the keepout (FND-025 residual).

![[mems_board1_sch.png]]
**Board 1 schematic.**

![[mems_board1_3d.png]]
**Board 1 3D.**

![[mems_stress_fnd025.gif]]
**GIF.** Copper and vias under an LGA MEMS part stress the die and shift its offset; the datasheet marks the area as a wiring no-go.

## How it works (3 layers of "how?")

- **How?** A MEMS [[IMU|accelerometer]] or [[Pressure transducer|pressure sensor]] measures µm-scale motion of a proof mass or membrane.

  - **And how does that work?** Uneven copper or solder under the package makes the package bend as the board warps with temperature.

    - **And how does that work?** That bending looks like acceleration or pressure: an offset that drifts with temperature.

## Why it matters (3 layers of "why?")

- **Why?** Bosch's handling and mounting instructions forbid copper, vias and [[Solder mask|mask]] openings under the package centre on the top layer.

  - **But why?** [[Board 1]] had a via at the BMI088 centre (FND-025) and a GND track/pour under the [[Barometer|BMP581]] (FND-026).

    - **But why?** Fixing it costs nothing electrically: inner and bottom layers can still route.

## How we used it
Board 1 [[B1 DEC-007 No copper, vias or mask on F.Cu under the BMI088 and BMP581|DEC-007]]: rule areas keep_U2_BMI088 and keep_U4_BMP581 on F.Cu (r36).

## Sources
- [[Bosch handling soldering and mounting instructions]]
- [[Bosch BMI088 datasheet]]
- [[Bosch BMP581 datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#No tracks under components on outer layers (req 1200394)]]

## Related
- [[Keepout rule area]]
- [[IMU]]
- [[Barometer]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
