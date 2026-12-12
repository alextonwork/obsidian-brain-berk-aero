---
aliases:
  - "B1 SRC-010"
  - "LC1 SRC-010"
  - "CV3 SRC-014"
tags:
  - source
  - library
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# TI SNOA967A Temperature sensor PCB guidelines

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-010`, [[LC1]] `SRC-010`, [[Carrier v3]] `SRC-014`

**Open the PDF:** [[Temperature sensors_ PCB guidelines for surface mount devices (Rev. A).pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://www.ti.com/lit/an/snoa967a/snoa967a.pdf

## What it is
TI app note: place a temperature sensor away from heat sources, use copper deliberately as a thermal path, and decide what the sensor is supposed to measure.

## How we used it
BMP581 kept 33-57 mm from heat sources (B1 DOCS_REVIEW); MAX31856 cold-junction row kept away from the [[LDO]], diode and [[Teensy 4.1|Teensy]] (carrier DEC-06, LR-30, LR-31).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Ground planes carry heat to the sensor (2.1)
> [!quote] Page 11, 2.1. [[Temperature sensors_ PCB guidelines for surface mount devices (Rev. A).pdf#page=11|Open the PDF at page 11]]
>
>  2.1 Ground Plane Considerations Due to the higher thermal conductivity of copper, running solid ground planes between other ICs and the sensor will cause undesired heat transfer which should be avoided.

**How this ties to our boards:** Copper conducts heat about 1000 times better than [[FR-4]], so a plane shared with a hot IC warms the sensor. On the carrier, the thermocouple breakout row has no [[Power pours|power pour]] under it (LR-31).

**Used in:** [[Sensor self-heating]], [[Thermal resistance]], [[Cold-junction compensation]], [[CV3 LR-31 Copper planes conduct heat to the sensor; gaps or isolation]]

### Place the sensor away from heat sources (2.2)
> [!quote] Page 13, 2.2. [[Temperature sensors_ PCB guidelines for surface mount devices (Rev. A).pdf#page=13|Open the PDF at page 13]]
>
>  2.2 Partitioning the PCB The temperature sensor should be in an area of the PCB that is as far away from the main heat generating ICs, as shown in Figure 15. This can be achieved by placing the sensor in a corner of the PCB, away from other components. Doing so will minimize the effect that other components on the board have on the temperature reading.

**How this ties to our boards:** The MAX31856 cold-junction sensor reads its own die temperature, which must match the thermocouple terminals. So the LDO, diode and Teensy sit away from the TC row (carrier DEC-06, LR-30). Board 1 keeps the BMP581 33-57 mm from heat sources.

**Used in:** [[Cold-junction compensation]], [[MAX31856]], [[Barometer]], [[Sensor self-heating]], [[CV3 LR-30 Place the sensor away from the main heat-generating parts]]

### Isolation island cut-out (2.3)
> [!quote] Page 14, 2.3. [[Temperature sensors_ PCB guidelines for surface mount devices (Rev. A).pdf#page=14|Open the PDF at page 14]]
>
>  2.3 Isolation Island If feasible, a partial router trace around the temperature sensor creates an isolation island which greatly reduces heat transfer from the main heat source to the sensor. Heat transfer is reduced because the thermal conductivity of air compared is significantly lower than the thermal conductivity of FR4. An example of an isolation island is shown in Figure 16.

**How this ties to our boards:** A routed slot around a sensor blocks heat through the board. Not used on our boards (modules sit on headers, which already isolate them), noted as an option.

**Used in:** [[Sensor self-heating]]
