---
aliases:
  - "pyro channels"
  - "pyro"
  - "pyro FET"
  - "pyro FETs"
  - "PYRO_ARMED_12V"
  - "pyro block"
tags:
  - pyro
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Pyro channel

> [!abstract] Definition
> A switched circuit that delivers a controlled current pulse to an [[igniter]]. On [[Board 1]] each of two channels is: armed 13 V pyro rail (PYRO_ARMED_12V) → limiter resistor → e-match → [[MOSFET|low-side MOSFET]] (AO3400A) → ground, with a [[Flyback diode|flyback Schottky]] and a supply [[TVS diode|TVS]].

## On our boards

![[pchan_board1_pcb.png]]
**Board 1 PCB.** PYRO1_LO (green) and PYRO1_FETMID (magenta): both Q11 and Q12 (AO3400A) must be on to fire.

![[pchan_board1_sch.png]]
**Board 1 schematic.** e-match → Q_ARM → Q_FIRE → GND.

![[pchan_board1_3d.png]]
**Board 1 3D.**

![[pyro_channel_board1.gif]]
**GIF.** $I=12.6/(2.35+1.0)\approx3.8$ A with a 1.0 Ω e-match; two series FETs need two separate commands.

## How it works (3 layers of "how?")

- **How?** Arming: the XT30 arm plug connects the pyro pack to the pyro rail; without it there is no energy on the channel at all ([[Arming plug]]).

  - **And how does that work?** Firing: the [[Teensy 4.1|Teensy]] drives the AO3400A gate (Rds(on) 48 mΩ max at 2.5 V gate). Current is set by $I = V/(R_{lim} + R_{match} + R_{wiring})$, about 3.8 A with the 2.35 Ω limiter.

    - **And how does that work?** When the match burns open, lead inductance kicks the drain; the [[Schottky diode|Schottky]] (D3/D4, anode at PYRO_x_LO, cathode at the rail) catches it, because the AO3400A has no avalanche rating. Firmware limits fire time to 50 ms.

## Why it matters (3 layers of "why?")

- **Why?** A [[VTVL avionics system|VTVL]] vehicle needs pyro for recovery or staging, commanded by the flight computer.

  - **But why?** The limiter caps current so a shorted match can't pull the pack's full short-circuit current ([[Pyro current limiting resistor]]).

    - **But why?** The audit found the limiters 7 mm from the baro and 10.6 mm from the mag (FND-005), no real limiter part (FND-006) and thin low-side copper with no Schottkys (FND-009); all fixed in rev B. Pyro/recovery is still a hazardous function whose failure behaviour needs an independent review (FND-016).

## The math
$$I = \frac{V_{pyro}}{R_{lim} + R_{match} + R_{w}} \approx \frac{13}{2.35 + 1.0} \approx 3.8\ \text{A},\qquad P_{lim} = I^2 R_{lim} \approx 34\ \text{W},\qquad E = P\,t = 34 \times 0.05 = 1.7\ \text{J}$$

## How we used it
Board 1 pyro block x 35-68, y 70-97; return through In1 under the block only, ≥28 mm from [[IMU]]/baro/mag. XT30 [[Pad size|pads]] for 16 AWG. [[NPTH and PTH|NPTH]] wire-relief holes (FND-024).

## How it fails if done wrong
- Limiter too small for the pulse → it fuses open, or worse, fails short.
- No flyback path → drain overvoltage on a FET with no avalanche rating.
- Pyro return through the sensor area → mag/baro glitches, ground bounce.

## Alternatives we did not choose
- [[Relay and MCU launch controller]]

## Sources
- [[Bourns CRM2512 datasheet]]
- [[AOS AO3400A datasheet]]
- [[NASA LaRC pyro firing circuit design]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Pyrotechnic subsystem interfaces (5.2.6)]]

## Figures
![[board1_pyro_before.png]]
![[board1_pyro_after.png]]

## Related
- [[Pyro current limiting resistor]]
- [[Flyback diode]]
- [[TVS diode]]
- [[Arming plug]]
- [[Dummy load]]
- [[Biot-Savart law]]
- [[MOSFET]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
