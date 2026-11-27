---
aliases:
  - "ADC RC filter"
  - "aliasing"
  - "RC filter"
tags:
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Anti-alias filter

> [!abstract] Definition
> A low-pass filter in front of an ADC that removes frequencies above half the sample rate, which would otherwise fold back as false low-frequency signals.

## On our boards

![[aa2_carrier_pcb.png]]
**Carrier v3 PCB.** C8 (10 nF C0G, DEC-13) filters the load-cell pair; C6 (10 nF, elsewhere) sits on the divided pressure input at the Teensy end (DEC-07).

![[aa2_carrier_3d.png]]
**Carrier v3 3D.**

![[anti_alias_rc_carrier.gif]]
**GIF.** $f_c=1/(2\pi RC)$; the ADS1220 digital filter does the rest of the anti-aliasing.

## How it works (3 layers of "how?")

- **How?** Sampling at $f_s$ cannot tell $f$ from $f_s - f$.

  - **And how does that work?** An RC before the pin attenuates those high frequencies.

    - **And how does that work?** It also gives the ADC sample capacitor a charge reservoir, which matters when the source is a high-impedance divider.

## Why it matters (3 layers of "why?")

- **Why?** Vibration and switching noise on the stand would alias into the thrust or pressure trace.

  - **But why?** The 10 nF on A0/A1 provides both filtering and a reservoir.

    - **But why?** [[Static test measurement box|The box]] averages ~100 samples per IDLE datagram for the same reason ([[LC1 UDP link]]).

## The math
RC corner $f_c = 1/(2\pi R C)$. Pressure divider: Thevenin $R = 7.5\,\text{k}\parallel 15\,\text{k} = 5\,\text{k}\Omega$, $C = 10$ nF → $f_c \approx 3.2$ kHz. [[LC1]] ADC taps: $1\,\text{k}\Omega$, 100 nF → $f_c \approx 1.6$ kHz.

## How we used it
Carrier C6/C7 10 nF at A0/A1; LC1 11 ADC taps each 1k + 100 nF ([[LC1 DEC-005 MCU fixed as STM32G071RBT6 (LQFP-64). 11 ADC taps, each|DEC-005]]).

## Related
- [[Voltage divider]]
- [[Delta-sigma ADC]]
- [[Pressure transducer]]
