---
aliases:
  - "Teensy"
  - "Teensy 4.1 MCU"
  - "Teensys"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# Teensy 4.1

> [!info] Part
> PJRC microcontroller board: NXP i.MX RT1062 Cortex-M7 at 600 MHz, 3.3 V I/O (not 5 V tolerant), microSD, [[Ethernet]] PHY [[Pad size|pads]] (with kit), USB.

## What it does on our boards
- **[[Static test measurement box|Static test box]] / carrier**: the logger. Socketed on [[Carrier v3|the carrier]] (J1). Pins: [[Load cell|load cell]] 0/1/9/26/27, TC CS 2/3/4/5, [[SPI]] 13/12/11, pressure A0/A1 (14/15), SYNC_IN pin 7.
- **[[Board 1]]**: flight computer MCU; [[SYNC link Board 1 to box|SYNC_MCU]] on pin 3; [[RFM96W]] on SPI1 (`SPI1.setMISO(39)`).

## Why this part
Fast, cheap, Arduino-compatible, with SD and Ethernet on one board, which matches the box's logging + live [[LC1 UDP link|UDP]] requirement.

## What to watch
- Inputs are 3.3 V only: every analog input is divided below 3.3 V (SYS-005).
- VIN = VUSB unless the pad is cut ([[Teensy VIN VUSB pad]]).
- Friction sockets walk out under vibration ([[B1 FND-015 Teensy and radio in friction sockets will walk out under|FND-015]]).
- Two Teensys on one laptop by USB tie grounds ([[Ground loop]]).

## Sources
- [[PJRC Teensy 4.1 pinout cards]]

## Related
- [[Teensy VIN VUSB pad]]
- [[SPI]]
- [[SYNC link Board 1 to box]]
- [[Ethernet]]
- [[Static test box prototype stages]]
