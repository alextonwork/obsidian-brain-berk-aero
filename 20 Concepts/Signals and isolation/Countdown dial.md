---
aliases:
  - "dial"
  - "countdown selector"
  - "DIAL_ADC"
tags:
  - interface
  - ui
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Countdown dial

> [!abstract] Definition
> [[LC1]]'s 12-position selector that sets the firmware countdown: positions 1-6 are 10, 15, 20, 30, 45 and 60 s, read as an analog voltage from a resistor ladder; positions 7-12 and an open wiper read INVALID and firmware refuses to arm.

## On our boards

![[dial_lc1_pcb.png]]
**LC1 PCB.** J12 brings the dial wiper and taps to DIAL_ADC.

![[dial_lc1_sch.png]]
**LC1 schematic.**

![[countdown_dial_ladder.gif]]
**GIF.** One ADC pin reads 12 positions; out-of-range voltages are refused, not guessed.

## How it works (3 layers of "how?")

- **How?** Seven 4.7 kΩ resistors in series form a ladder; the dial's wiper picks a tap, giving one of several distinct voltages on DIAL_ADC ([[Voltage divider]]).

  - **And how does that work?** Firmware maps each voltage band to a position; any voltage between bands, or the open-wiper reading, is INVALID.

    - **And how does that work?** The hardware floor is independent: COUNT_OK cannot rise before 8.3 s of continuous press no matter what the dial says ([[Fire window one-shot]], [[Hardware sequencer]]).

## Why it matters (3 layers of "why?")

- **Why?** bro picked "Countdown dial, 10 s minimum" on 2026-11-12.

  - **But why?** A ladder needs one ADC pin instead of four digital pins.

    - **But why?** Making every unused position INVALID means a broken wire can never be read as a short countdown.

## The math
Tap $k$ of an $n$-resistor ladder of equal $R$ across $V_{ref}$: $V_k = V_{ref}\,k/n$. With $n=7$: steps of $3.3/7 \approx 0.47$ V, easily separable by a 12-bit ADC (0.8 mV LSB).

## How we used it
LC1 J12, [[LC1 DEC-008 Countdown dial a 12-position selector on J12. Positions 1|DEC-008]]; R102-R108 4.7k.

## Related
- [[Voltage divider]]
- [[Hardware sequencer]]
- [[Launch controller state machine]]
- [[LC1]]
