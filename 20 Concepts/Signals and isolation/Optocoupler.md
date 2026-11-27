---
aliases:
  - "opto"
  - "PC817"
  - "opto-isolator"
  - "CTR"
  - "current transfer ratio"
  - "PC817C"
tags:
  - isolation
  - component
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Optocoupler

> [!abstract] Definition
> An **optocoupler** (opto-isolator) is an LED and a phototransistor in one package, facing each other across a clear insulating gap. Current through the LED makes light, the light makes the transistor conduct. The figure of merit is the **current transfer ratio**, $CTR = I_C/I_F$.

## On our boards

![[opto_carrier_pcb.png]]
**Carrier v3 PCB.** U2 (PC817C): LED side from J19 (SYNC_BOX), transistor pulls SYNC_IN (green) low against R9 (10 kΩ).

![[opto_carrier_3d.png]]
**Carrier v3 3D.**

![[optocoupler_ctr_sync.gif]]
**GIF.** With ~6× more transistor current than needed, the output saturates cleanly even as CTR ages.

## How it works (3 layers of "how?")

- **How?** Drive the LED with a forward current $I_F$ through a series resistor; it drops about 1.2 V.

  - **And how does that work?** Photons hit the phototransistor's base region and generate base current, so the collector can sink $I_C = CTR \cdot I_F$.

    - **And how does that work?** On the output side the transistor pulls a [[Pull-up resistor|pull-up resistor]]'s node low. It switches cleanly only if $CTR \cdot I_F$ exceeds the current the pull-up supplies, so the design is a margin calculation on the *minimum* CTR.

## Why it matters (3 layers of "why?")

- **Why?** It is the simplest way to send one edge across an isolation barrier ([[Galvanic isolation]]).

  - **But why?** CTR varies widely between parts, falls with age and at low LED current, so you design on the minimum and buy a ranked part (PC817 rank B or C).

    - **But why?** The output inverts (LED on → output low), so firmware looks for a falling edge.

## The math
$$I_F = \frac{V_{drive} - V_F}{R_s},\qquad I_{C,min} = CTR_{min}\, I_F,\qquad I_{pullup} = \frac{V_{cc}}{R_{pu}}$$
SYNC link: $I_F = (3.3-1.2)/1\,\text{k}\Omega = 2.1$ mA. At $CTR_{min} = 50\%$: $I_C \ge 1.05$ mA, against $3.3/10\,\text{k} = 0.33$ mA, so about **3× margin**. With rank B (130 %): $2.7$ mA, about **8×**; rank C (200 %): about **13×**.

## How we used it
- Box side of [[SYNC link Board 1 to box]]: PC817 LED from J_BOX1 (via [[Board 1]]'s 1 kΩ), transistor pulling [[Teensy 4.1|Teensy]] pin 7 to GND against a 10 kΩ pull-up to 3V3.
- Ordered as PC817 **rank B or C** for the CTR margin.

## How it fails if done wrong
- LED on a shared bus clamps the bus at ~1.2 V: this is exactly the SYNC bus clamp Board 1 caught, which would have hidden the pulse from [[Board 2 perception board|Boards 2/3]] (integration review round 3).
- Low CTR part + low LED current → output never pulls fully low → missed or jittery edges.

## Sources
- [[Sharp PC817 datasheet]]
- [[Box and Board 1 integration review]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Figures
![[plot_opto_ctr.png]]

## Related
- [[Galvanic isolation]]
- [[SYNC link Board 1 to box]]
- [[Pull-up resistor]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
