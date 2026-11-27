---
aliases:
  - "RFM96W"
  - "LoRa"
  - "radio"
  - "433 MHz"
tags:
  - rf
  - interface
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# LoRa radio link

> [!abstract] Definition
> [[Board 1]]'s telemetry radio: an [[RFM96W]] (Semtech SX1276 LoRa) breakout at 433 MHz on [[SPI|SPI1]], sending to a ground station that bridges to the laptop on 127.0.0.1:9002.

## On our boards

![[lora_board1_pcb.png]]
**Board 1 PCB.** J_RADIO1 (RFM96W breakout) on SPI1: RADIO_SCK and RADIO_NSS highlighted.

![[lora_board1_sch.png]]
**Board 1 schematic.**

![[lora_board1_3d.png]]
**Board 1 3D.**

![[lora_time_on_air.gif]]
**GIF.** LoRa trades data rate for sensitivity: each SF step roughly doubles the time on air.

## How it works (3 layers of "how?")

- **How?** LoRa spreads each symbol over a chirp, trading data rate for sensitivity, so it works at low power over long range.

  - **And how does that work?** The module talks SPI; firmware sets frequency, spreading factor and power.

    - **And how does that work?** Its antenna goes outside the [[Pelican case integration|Pelican case]] on an RP-SMA bulkhead.

## Why it matters (3 layers of "why?")

- **Why?** Board 1 must talk to the laptop without a cable on test day (radio only, to keep grounds isolated).

  - **But why?** 433 MHz near an unshielded [[ADS1220]] can rectify into a µV offset: test by logging zero load while the radio transmits continuously.

    - **But why?** Licensed ham operation (boss licensed) allows +20 dBm, but callsign must be sent ≤10 min (FCC Part 97; not independently verified). Run +10 dBm on test day unless range needs more.

## How we used it
RFM96W VIN fed from 3V3_D, so its on-board regulator runs in [[Dropout voltage|dropout]]: check 3.2-3.3 V at the module before first transmit. Rows 25.4 mm apart (fixed from 26.67 mm).

## How it fails if done wrong
RF rectification into the [[Load cell|load cell]]; brown-out at TX bursts on a weak rail.

## Sources
- [[Box and Board 1 integration review]]
- [[VTVL Avionics architecture and interface spec]]

## Related
- [[Board 1]]
- [[Galvanic isolation]]
- [[Pelican case integration]]
