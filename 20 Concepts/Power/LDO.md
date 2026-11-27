---
aliases:
  - "linear regulator"
  - "low-dropout regulator"
  - "LDOs"
tags:
  - power
  - regulator
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
  - "[[Board 1]]"
---

# LDO

> [!abstract] Definition
> A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low dropout" means it keeps regulating with only a small difference between input and output.

## On our boards

![[ldo_carrier_pcb.png]]
**Carrier v3 PCB.** U1 (LP2985-5.0) for a quiet +5VA rail (magenta).

![[ldo_carrier_3d.png]]
**Carrier v3 3D.**

![[ldo_lc1_pcb.png]]
**LC1 PCB.** U4 (TPS70933) makes the 3.3 V ARM rail (green), enabled by ARM_EN.

![[ldo_lc1_sch.png]]
**LC1 schematic.**

![[ldo_power_lp2985.gif]]
**GIF.** An LDO burns $(V_{in}-V_{out})I$ as heat; quiet output, poor efficiency at large drop.

## How it works (3 layers of "how?")

- **How?** An error amplifier compares a divided-down output against an internal reference.

  - **And how does that work?** It drives the pass transistor's gate (or base) so the transistor's resistance makes exactly $V_{in} - V_{out}$ across it.

    - **And how does that work?** The loop needs an output capacitor of the right value and ESR to stay stable; that requirement is in the datasheet and is the cause of [[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985|CV3 FND-12]].

## Why it matters (3 layers of "why?")

- **Why?** An LDO makes no switching noise, so it is the cleanest supply for an analog reference or [[Load cell|load-cell]] excitation.

  - **But why?** That cleanliness costs efficiency: power lost is $(V_{in}-V_{out})I$, so it only suits small currents.

    - **But why?** On [[Carrier v3|the carrier]] the load is about 17 mA, so 8.4 V → 5 V wastes only 58 mW, a 12 °C rise: perfectly fine.

## The math
$$P_D = (V_{in}-V_{out})\,I_{out},\qquad T_J = T_A + P_D\,\theta_{JA}$$
Carrier U1: $P_D = (8.4-5.0)\times 17\,\text{mA} = 58\ \text{mW}$; $\Delta T = 58\,\text{mW}\times 205.4\,^\circ\text{C/W} \approx 12\,^\circ\text{C}$. See [[LDO dissipation calculation]].

## How we used it
- **Carrier U1 [[LP2985]]-5.0**: [[Analog and digital supply split|+5VA]] analog rail from the 2S VBAT for 5 V load-cell excitation. C5 raised to 4.7 µF so it is stable for both die versions ([[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985|CV3 FND-12]]).
- **[[LC1]] U4 [[TPS70933]]**: the ARM rail, fed from [[Key switch and ABORT|VINT]] after the key and ABORT, enabled only when no USB VBUS is present ([[Charger interlock]]).
- **[[Board 1]]**: the [[RFM96W]] breakout's own LDO runs in dropout from 3V3_D ([[Dropout voltage]]).

## How it fails if done wrong
Too little effective output capacitance → oscillation; too much drop × current → overheating; input below $V_{out}+V_{drop}$ → output sags (dropout).

## Alternatives we did not choose
- [[ADP7118 low-noise LDO]]

## Sources
- [[TI LP2985 datasheet]]
- [[TI TPS709 LDO datasheet]]
- [[JPL PD-ED-1226 Thermal design practices]]

## Related
- [[Dropout voltage]]
- [[MLCC DC bias derating]]
- [[Buck converter]]
- [[Junction temperature]]
