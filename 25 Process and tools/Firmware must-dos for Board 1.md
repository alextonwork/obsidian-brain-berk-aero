---
aliases:
  - "firmware must-dos"
  - "firmware requirements"
tags:
  - firmware
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Firmware must-dos for Board 1

> [!abstract] Definition
> Hardware decisions on [[Board 1]] that only work if firmware does its part.

## How it works (3 layers of "how?")

- **How?** 1. **[[SYNC link Board 1 to box|SYNC]] low first**: in `startup_early_hook()`, `pinMode(3, OUTPUT); digitalWrite(3, LOW);` before anything else. 2. **SYNC pulse** ~10 ms high at the ignition command. 3. **[[BQ25622]] VREG = 4.35 V** over [[I2C]] (0x6B) at every boot.

  - **And how does that work?** 4. **Pyro fire time** hard maximum 50 ms per channel. 5. **Shed [[Board 2 perception board|Board 2]]/3 loads** when the cell drops below 3.5 V (keeps battery current under the 6 A [[BATFET]] limit). 6. **[[Barometer|BMP581]]** leave `int_en` off (INT tied to GND), address 0x46.

    - **And how does that work?** 7. **[[Magnetometer]]** axes rotated 90°; calibrate installed with loads running; expect a glitch during fires. 8. **Radio** `SPI1.setMISO(39)`; +10 dBm on test day; callsign ≤ 10 min if running as ham.

## Why it matters (3 layers of "why?")

- **Why?** Each item closes a hazard or a design assumption that hardware alone cannot.

  - **But why?** Forgetting VREG under-charges the [[LiHV cell|LiHV]] (safe, but capacity lost); forgetting [[Load shedding|load shedding]] can trip the BATFET mid-flight.

    - **But why?** They are the interface contract between the board and the [[VTVL avionics system|VTVL]] firmware thread.

## Related
- [[SYNC link Board 1 to box]]
- [[BQ25622]]
- [[Load shedding]]
- [[Pyro channel]]
- [[Barometer]]
- [[Magnetometer]]
- [[LoRa radio link]]
