---
aliases:
  - "buck"
  - "step-down converter"
  - "buck regulator"
tags:
  - power
  - converter
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Buck converter

> [!abstract] Definition
> A switching regulator that makes a **lower** output voltage: a high-side switch chops the input, and an LC filter averages the chopped waveform to $V_{out} = D\,V_{in}$.

## On our boards

![[buck_board1_pcb.png]]
**Board 1 PCB.** 5V_SYS → U11 (TLV62569) → L2 (2.2 µH) → 3V3_D (green).

![[buck_board1_sch.png]]
**Board 1 schematic.** U11 (TLV62569) with feedback R18/R19.

![[buck_board1_3d.png]]
**Board 1 3D.**

![[buck_inductor_current.gif]]
**GIF.** $D=V_{out}/V_{in}$; ripple $\Delta I=(V_{in}-V_{out})D/(fL)$.

## How it works (3 layers of "how?")

- **How?** The high-side switch connects the inductor to $V_{in}$; current ramps up into the load and output cap.

  - **And how does that work?** The switch opens and the [[MOSFET|low-side switch]] (or diode) carries the inductor current as it ramps down; the average inductor voltage over a cycle is zero, so $V_{out} = D\,V_{in}$.

    - **And how does that work?** Here the pulsed current is on the **input** side, so the input capacitor and its ground connection form the hot loop ([[Hot loop]]); the Bhargava paper shows that a flat, one-layer input loop over a plane radiates least.

## Why it matters (3 layers of "why?")

- **Why?** Sensors, GPS and radio need 3.3 V from a 3.3-4.35 V cell ([[Board 1]]) or from a 6-8.4 V pack ([[LC1]]).

  - **But why?** A buck wastes far less than an [[LDO]] at large drops: LC1's 8.4 V to 3.3 V in an LDO would waste over 60 % of the power.

    - **But why?** But a buck makes switching noise, so on Board 1 the analog sensors get a ferrite-filtered branch ([[Analog and digital supply split|3V3_A]]) instead of the raw output.

## The math
$$V_{out} = D\,V_{in},\qquad \Delta i_L = \frac{(V_{in}-V_{out})\,D}{L f}$$
TLV62569 feedback: $V_{out} = 0.6\,\text{V}\,(1 + R_{top}/R_{bot})$, giving 3.32 V on Board 1.

## How we used it
- **Board 1 U11 [[TLV62569]]**: 3V3_D for GPS, radio; ferrite to 3V3_A for sensors. Input cap C21 2.6-2.8 mm away on the same F.Cu ground; output caps C22/C23 pulled in during REV-B.
- **LC1 U3 [[TPS62177]]**: MAIN 3.3 V from the [[Li-ion 2S pack|2S pack]]; input cap at VIN/GND (DEC-013); output cap moved from 10.9 to 3.1 mm (DEC-021).

## How it fails if done wrong
Input cap far away → large hot loop → EMI and input spikes; [[Feedback divider|feedback divider]] near SW → noisy regulation.

## Alternatives we did not choose
- [[LDO for the 3.3 V rail]]

## Sources
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
- [[TI TPS62177 buck datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[Bhargava 2011 Buck converter EMI reduction by layout#Flat loop over a ground plane radiates least]]

## Related
- [[Boost converter]]
- [[LDO]]
- [[Ferrite bead]]
- [[Analog and digital supply split]]
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
