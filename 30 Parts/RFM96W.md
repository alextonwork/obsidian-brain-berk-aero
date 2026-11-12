---
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 1]]"
---

# RFM96W

> [!info] Part
> HopeRF 433 MHz LoRa transceiver module (Semtech SX1276), on an Adafruit-style breakout.

## What it does on our boards
- [[Board 1]] telemetry radio on [[SPI|SPI1]] ([[LoRa radio link]]).

## Why this part
Long range at low power; fits ham-band operation.

## What to watch
- Row [[Clearance|spacing]] 25.4 mm (fixed from 26.67 mm).
- VIN from 3V3_D, so its regulator is in [[Dropout voltage|dropout]].
- Antenna outside the case; check [[Static test measurement box|the box]] zero does not move while it transmits.

## Related
- [[LoRa radio link]]
- [[SPI]]
