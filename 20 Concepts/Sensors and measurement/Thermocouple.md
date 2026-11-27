---
aliases:
  - "thermocouples"
  - "TC"
  - "type K"
  - "Seebeck effect"
tags:
  - sensor
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Thermocouple

> [!abstract] Definition
> Two dissimilar metal wires joined at a hot junction. A temperature difference along the wires makes a small voltage (Seebeck effect, about 41 µV/°C for type K).

## On our boards

![[tc_carrier_pcb.png]]
**Carrier v3 PCB.** TC1 header J14; the probe wires land on the breakout, not on the carrier.

![[tc_carrier_3d.png]]
**Carrier v3 3D.**

![[thermocouple_type_k.gif]]
**GIF.** About 41 µV/°C: the two metals make the voltage, set by the temperature difference along the wire.

## How it works (3 layers of "how?")

- **How?** Each metal has a different Seebeck coefficient; the net EMF depends on the temperature difference between the hot junction and where the wires meet copper (the cold junction).

  - **And how does that work?** A converter ([[MAX31856]]) measures that µV voltage.

    - **And how does that work?** It adds the cold-junction temperature, measured by its own sensor, to get the hot-junction temperature ([[Cold-junction compensation]]).

## Why it matters (3 layers of "why?")

- **Why?** Motor case and exhaust temperatures exceed what any silicon sensor survives.

  - **But why?** The signal is small, so the converter sits on its own breakout close to the terminal.

    - **But why?** Polarity matters: reversed leads give a reading that *drops* when you pinch the junction (bench lesson).

## The math
$$V_{TC} \approx S\,(T_{hot} - T_{cj}),\quad S_K \approx 41\,\mu\text{V}/^\circ\text{C}$$ $T_{hot} = T_{cj} + V_{TC}/S$ (the MAX31856 uses the NIST polynomial, not the linear form).

## How we used it
Four MAX31856 breakouts on [[Carrier v3|the carrier]] bottom row (CS 2/3/4/5), kept away from U1, D1 and the [[Teensy 4.1|Teensy]] so their cold junctions stay uniform ([[CV3 DEC-06 Thermocouple measurand is the hot junction. The carrier's|DEC-06]]). TC junction type still to confirm.

## Sources
- [[Analog Devices MAX31856 datasheet]]
- [[Adafruit MAX31856 guide]]
- [[TI SNOA967A Temperature sensor PCB guidelines]]

## Related
- [[Cold-junction compensation]]
- [[MAX31856]]
