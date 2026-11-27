---
aliases:
  - "FB divider"
  - "feedback resistors"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Feedback divider

> [!abstract] Definition
> Two resistors that scale a regulator's output down to its internal reference voltage; their ratio sets the output voltage.

## On our boards

![[fbdiv_board1_pcb.png]]
**Board 1 PCB.** BUCK_FB (green) divider R18/R19 at U11 (TLV62569).

![[fbdiv_board1_sch.png]]
**Board 1 schematic.** Divider sets 3.32 V; the boost uses R14/R15 (178k/56.2k) for 5.02 V.

![[fbdiv_board1_3d.png]]
**Board 1 3D.**

![[feedback_divider_buck.gif]]
**GIF.** $V_{out}=V_{ref}(1+R_{top}/R_{bot})$ with $V_{ref}=0.6$ V.

## How it works (3 layers of "how?")

- **How?** The regulator servos its FB pin to $V_{ref}$.

  - **And how does that work?** With $R_{top}$ from output to FB and $R_{bot}$ from FB to ground, $V_{out}=V_{ref}(1+R_{top}/R_{bot})$.

    - **And how does that work?** The FB node is high impedance, so it picks up noise if it is long or runs next to SW.

## Why it matters (3 layers of "why?")

- **Why?** It defines the rail.

  - **But why?** Its resistor tolerance sets the output tolerance.

    - **But why?** Its trace is sensitive, so SLVA773 step 4 says keep it short and away from SW ([[B1 FND-014 Boost FB divider 8 mm from FB pin (10.5 mm trace), 2.7 mm|B1 FND-014]]).

## The math
$$V_{out} = V_{ref}\left(1+\frac{R_{top}}{R_{bot}}\right)$$ [[TPS61088]] ($V_{ref}$ = 1.212 V class): $178\text{k}/56.2\text{k}$ → $1.212\times(1+3.167)\approx 5.05$ V; the README quotes 5.02 V with the datasheet reference.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 2 inductor and switch node]]

## Related
- [[Boost converter]]
- [[Switch node]]
- [[TI SLVA773 Five steps to a good boost layout]]
