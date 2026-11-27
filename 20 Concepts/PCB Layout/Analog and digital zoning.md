---
aliases:
  - "zoning"
  - "analog/digital zoning"
tags:
  - layout
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Analog and digital zoning

> [!abstract] Definition
> Separating analog and digital circuits by **[[Placement by noise and function|placement]]** on the board (different regions) while keeping one shared, unsplit ground.

![[carrier_v3_routing_plot.png]]

## On our boards

![[zoning_board1_pcb.png]]
**Board 1 PCB.** Sensors U5 (MMC5983MA) and U4 (BMP581) sit away from the Teensy A1; 3V3_A (magenta) and 3V3_D (green) are separate pours.

![[zoning_board1_3d.png]]
**Board 1 3D.** Sensor zone in the render.

![[zoning_carrier_pcb.png]]
**Carrier v3 PCB.** ADC sockets J6/J7 sit with the +5VA analog net, away from the Teensy sockets J1/J2.

![[zoning_carrier_3d.png]]
**Carrier v3 3D.**

![[zoning_noise_vs_distance.gif]]
**GIF.** Separating by placement: noise coupled into the analog block falls with distance from the digital block.

## How it works (3 layers of "how?")

- **How?** Put analog parts and their connectors in one [[Copper pour|zone]], digital in another.

  - **And how does that work?** Route digital signals only in the digital zone, so their return currents stay there.

    - **And how does that work?** The shared plane joins the zones but the currents do not mix because each return stays under its own trace.

## Why it matters (3 layers of "why?")

- **Why?** ECSS 70-12C 13.14 asks for separate analog and digital zones.

  - **But why?** SCAA082A says do not split the plane to do it.

    - **But why?** On [[Carrier v3|the carrier]] the [[ADS1220]] modules have one GND pin each, so a split ground would force digital [[Return current path|return current]] across the gap ([[Split AGND and DGND planes]]).

## How we used it
Carrier v3: [[Teensy 4.1|Teensy]] and digital left (x 50-118), analog right (x 120-200), [[Thermocouple|thermocouples]] bottom row ([[CV3 DEC-03 One GND net, not split. Analog and digital are separated by|CV3 DEC-03]]). [[Board 1]]: noisy converters bottom, sensors in the middle.

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[TI SCAA082A High speed layout guidelines]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Zone management (13.12.2a)]]

![[ECSS-Q-ST-70-12C Design rules for PCBs#Mixed analog and digital boards (13.14)]]

## Related
- [[Solid ground plane]]
- [[Placement by noise and function]]
- [[CV3 LR-22 Separate analog and digital zones; digital signals should]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
