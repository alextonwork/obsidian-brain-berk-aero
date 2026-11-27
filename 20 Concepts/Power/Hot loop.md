---
aliases:
  - "hot loops"
  - "high di/dt loop"
  - "hot-loop"
tags:
  - power
  - layout
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Hot loop

> [!abstract] Definition
> The current loop in a switching converter where current changes abruptly every cycle (high di/dt). Its area sets how much the converter radiates and how big its voltage spikes are.

![[board1_power_audit.png]]

## On our boards

![[hotloop_board1_pcb.png]]
**Board 1 PCB.** The REV-B boost hot loop: U9 (TPS61088) SW/VOUT/PGND with C17 (22 µF) 1.8 mm away (FND-001).

![[hotloop_board1_sch.png]]
**Board 1 schematic.**

![[hotloop_board1_3d.png]]
**Board 1 3D.**

![[hot_loop_boost.gif]]
**GIF.** In a boost the output-cap loop carries the chopped current, so it must be the smallest loop.

## How it works (3 layers of "how?")

- **How?** In a boost, the switched current flows switch → output capacitor → ground → back to the switch; in a buck, input cap → high-side switch → [[MOSFET|low-side switch]] → ground → input cap.

  - **And how does that work?** A loop of area $A$ carrying a current that changes fast acts as a small loop antenna and has inductance $L \approx \mu_0 \ell$ per unit path length.

    - **And how does that work?** That inductance makes a voltage spike $V = L\,di/dt$ at every switching edge, and the loop field couples into nearby traces.

## Why it matters (3 layers of "why?")

- **Why?** A 10 nH loop with 6 A switched in 10 ns makes $V = 10\,\text{nH}\times 6\,\text{A}/10\,\text{ns} = 6$ V of spike.

  - **But why?** Spikes eat the IC\'s voltage margin and [[Annular ring|ring]] at high frequency; the field couples into the [[IMU]] and radio.

    - **But why?** So datasheets put the critical capacitor *right* at the pins and keep the loop on one layer over a plane ([[TI SLVA773 Five steps to a good boost layout|SLVA773 step 1]], [[PMID capacitor loop]]).

## The math
Spike from [[Loop inductance|loop inductance]]: $$V_{spike} = L_{loop}\frac{di}{dt}$$ Loop inductance scales with length and the separation from its return; a loop over a solid plane is roughly halved compared with one that changes layers.

## How we used it
- [[Board 1]] boost: output caps moved from 8.8-9.7 mm to 1.8/4.1/6.4 mm ([[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces|B1 FND-001]]).
- Board 1 charger: PMID cap loop now 0 layer changes (was 2) ([[B1 CHG-004 Charger PMID loop|B1 CHG-004]]).
- [[LC1]]: hot caps placed first and aimed at their pins ([[LC1 DEC-021 Placement the bulk caps on U2 SYS, PMID, VBUS and REGN, U3|LC1 DEC-021]]).

## How it fails if done wrong
Long loop → ringing, EMI, over-voltage spikes on the switch, unstable regulation.

## Sources
- [[TI SLVA773 Five steps to a good boost layout]]
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
- [[TI BQ25622 datasheet]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 1 output capacitor first]]

![[Bhargava 2011 Buck converter EMI reduction by layout#Flat loop over a ground plane radiates least]]

## Related
- [[Switch node]]
- [[Boost converter]]
- [[Buck converter]]
- [[Decoupling capacitor]]
- [[Loop inductance]]
- [[TI SLVA773 Five steps to a good boost layout]]
- [[Bhargava 2011 Buck converter EMI reduction by layout]]
