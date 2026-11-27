---
aliases:
  - "boost"
  - "boost regulator"
  - "step-up converter"
tags:
  - power
  - converter
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Boost converter

> [!abstract] Definition
> A switching regulator that makes an output voltage **higher** than its input by storing energy in an inductor while a [[MOSFET|low-side switch]] is on, then releasing it into the output (through a diode or a synchronous switch) when the switch turns off.

## On our boards

![[boost_board1_pcb.png]]
**Board 1 PCB.** VSYS → L_BOOST1 (1 µH) → U9 (TPS61088) → 5V_SYS (magenta); BOOST_SW in green.

![[boost_board1_sch.png]]
**Board 1 schematic.** U9 (TPS61088) with R12 (270k, 600 kHz) and R11 (56.2k, 8.2 A ILIM).

![[boost_board1_3d.png]]
**Board 1 3D.**

![[boost_inductor_current.gif]]
**GIF.** $D=1-V_{in}/V_{out}$; the inductor ramps up while the switch is on, then dumps into the output.

## How it works (3 layers of "how?")

- **How?** The low-side switch closes: the input voltage sits across the inductor, so its current ramps up ($di/dt = V_{in}/L$) and energy $\tfrac12 L i^2$ builds in the magnetic field.

  - **And how does that work?** The switch opens: the inductor resists any change in current, so its voltage flips and adds to $V_{in}$, pushing current through the high-side switch into the output capacitor. In steady state the volt-seconds across the inductor balance over one cycle, which fixes the ratio $V_{out}/V_{in} = 1/(1-D)$.

    - **And how does that work?** A controller (here the TPS61088's peak-current-mode loop) adjusts the duty cycle $D$ every cycle to hold the feedback pin at its reference; the compensation network sets how fast it reacts without oscillating ([[Compensation network]]).

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] runs from one [[LiHV cell]] (3.3 to 4.35 V) but the [[Teensy 4.1|Teensy]], [[Board 2 perception board|Boards 2/3]] and the [[CAN bus]] need 5 V, so the voltage must go *up*.

  - **But why?** A [[LDO|linear regulator]] cannot raise voltage at all, and charge pumps cannot deliver 3 A, so an inductor-based boost is the only practical choice.

    - **But why?** Because the input current is pulsed and large (about 6.7 A peak at 3.3 V in, 3.1 A out), the layout of its loops decides whether it works, heats up or radiates ([[Hot loop]]).

## The math
Ideal conversion ratio and input current:
$$\frac{V_{out}}{V_{in}} = \frac{1}{1-D},\qquad I_{in} = \frac{V_{out} I_{out}}{\eta V_{in}}$$
Worked example (Board 1, worst case $V_{in}=3.3$ V, $V_{out}=5.0$ V, $I_{out}=3.1$ A, $\eta \approx 0.9$):
$$D = 1-\frac{3.3}{5.0} = 0.34,\qquad I_{in} = \frac{5.0 \times 3.1}{0.9 \times 3.3} \approx 5.2\ \text{A}$$
Inductor ripple (1 µH, 600 kHz): $\Delta i = \frac{V_{in} D}{L f} = \frac{3.3 \times 0.34}{1\,\mu\text{H}\times 600\,\text{kHz}} \approx 1.9$ A, so the peak is $5.2 + 1.9/2 \approx 6.2$ A (the audit used 6.7 A with a margin). See [[Boost converter current calculation]].

## How we used it
- **Board 1 U9 TPS61088**: 5.0 V / 3.1 A from VSYS, [[Forced PWM mode|forced PWM]] (MODE = GND), 600 kHz, R_ILIM 56.2k, 1 µH [[XAL4020-102]], three 22 µF 16 V output caps. See [[TPS61088]].
- The first layout failed the datasheet's layout rules ([[B1 FND-001 Boost output caps about 9 mm from VOUT; power traces|B1 FND-001]]); the rework put the output caps 1.8/4.1/6.4 mm from VOUT on one copper bar.
![[board1_power_before.png]]
![[board1_power_after.png]]

## How it fails if done wrong
- Output caps far from the pins → the switched current loop is large → ringing on SW, radiated noise, and voltage spikes that can exceed the IC's ratings.
- Thin traces → $I^2R$ heating and voltage drop ([[IR drop]]).
- Inductor saturates → inductance collapses, current spikes to the [[Current limiting|current limit]] ([[Inductor saturation]]).
- Too little output capacitance after DC bias → more ripple and a less stable loop ([[MLCC DC bias derating]]).

## Alternatives we did not choose
- [[Linear regulator for 5 V from 1S]]
- [[2S battery for Board 1]]

## Sources
- [[TI TPS61088 datasheet]]
- [[TI SLVA773 Five steps to a good boost layout]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SLVA773 Five steps to a good boost layout#Step 1 output capacitor first]]

![[TI SLVA773 Five steps to a good boost layout#Step 5 signal ground to power ground at one point]]

## Figures
![[anim_boost_inductor.gif]]
![[plot_boost_current.png]]

## Related
- [[Hot loop]]
- [[Switch node]]
- [[Inductor saturation]]
- [[Forced PWM mode]]
- [[Buck converter]]
- [[Power path charger]]
- [[TI SLVA773 Five steps to a good boost layout]]
