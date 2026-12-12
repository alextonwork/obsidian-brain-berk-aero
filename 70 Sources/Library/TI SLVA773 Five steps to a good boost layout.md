---
aliases:
  - "B1 SRC-004"
  - "LC1 SRC-004"
  - "CV3 SRC-027"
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

# TI SLVA773 Five steps to a good boost layout

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-004`, [[LC1]] `SRC-004`, [[Carrier v3]] `SRC-027`

**Open the PDF:** [[Five Steps to a Good PCB Layout of a Boost Converter.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://www.ti.com/lit/an/slva773/slva773.pdf

## What it is
TI app note: (1) output cap tight at the switch and ground, (2) keep the switch node small, (3) input cap close, (4) feedback divider close to FB and away from SW, (5) ground and [[Via|vias]], about one via per amp.

## How we used it
Board 1 [[TPS61088]] boost re-layout (FND-001, FND-014); LC1 hot-cap [[Placement by noise and function|placement]] (DEC-021).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Step 1 output capacitor first
> [!quote] Page 2, Step 1. [[Five Steps to a Good PCB Layout of a Boost Converter.pdf#page=2|Open the PDF at page 2]]
>
>  1. Place and Route the Output Capacitor The output capacitor location is the most important for any boost converter, so it should be placed close to the IC. Route the capacitor to the IC with short and wide trace to minimize the parasitic inductance. The reason is that the current flowing through the output capacitors is pulse-type[1]. Considering the V = L × dI / dt, the parasitic inductance between the IC and the output capacitors would cause voltage spike and ringing at the SW pin. Too high voltage spike can damage the IC and the ringing causes EMI problems.

**How this ties to our boards:** In a boost the output cap carries the pulsed current, so its loop with the IC is the hot loop. Board 1 rev B moved the TPS61088 output caps to 1.8, 4.1 and 6.4 mm from the IC (FND-001). The "one via per amp" line is the source of the vias-per-amp rule.

**Used in:** [[Hot loop]], [[Boost converter]], [[Vias per amp]], [[Loop inductance]], [[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces]]

### Step 2 inductor and switch node
> [!quote] Page 2, Step 2. [[Five Steps to a Good PCB Layout of a Boost Converter.pdf#page=2|Open the PDF at page 2]]
>
>  2. Place and Route the Inductor and Snubber The second component to be placed is the inductor. To reduce the radiated EMI, the inductor should be placed close to the IC. The copper of the SW-node should be optimized to handle the large current with minimum area. The SW-node is the noisy source of the boost converter, so any trace of a sensitive node, such as FB, should be far away from the SW node. Figure 3 shows the placement and routing of the inductor in the two conditions.

**How this ties to our boards:** Keep the switch node small and keep FB far from it. On Board 1 the boost FB divider sits on the far side of the IC from SW (FND-014).

**Used in:** [[Switch node]], [[Feedback divider]], [[B1 FND-014 Boost FB divider 8 mm from FB pin (10.5 mm trace), 2.7 mm]]

### Step 5 signal ground to power ground at one point
> [!quote] Page 6, Step 5. [[Five Steps to a Good PCB Layout of a Boost Converter.pdf#page=6|Open the PDF at page 6]]
>
>  5. Connect the Signal Ground and Place Polygon Plane The ground-node of the analog small signal components and AGND pin of the IC form a SignalGround, which must be connected to the Power-Ground of the IC through a single point. The single point should be closed to the PGND pin. Make sure no large power current is flowing through the Signal-Ground. Otherwise, noise coupling into the control circuit could causes bad output voltage regulation, inaccurate current limit, or other abnormal behaviors. Figure 8 shows a good example of Signal-Ground and Power-Ground connection.

**How this ties to our boards:** Large switching current must not flow through the quiet ground of the feedback parts.

**Used in:** [[Boost converter]], [[Common impedance coupling]]
