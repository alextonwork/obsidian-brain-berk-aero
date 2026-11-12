---
aliases:
  - "carrier v1"
  - "v1 carrier"
tags:
  - board
type: board
cssclasses:
  - bk-board
---

# Carrier v1

> [!abstract] What it is
> The first static-test-box carrier PCB (routed 2026-11-02 with [[Freerouting]], logo 2026-11-03). 2-layer, [[Teensy 4.1]] plus breakout modules in sockets. **Boards arrived 2026-11-10** and bro is assembling v1.

![[carrier_v1_placement_map.png]]
![[carrier_v1_silk_logo.png]]

## What it carries
Teensy 4.1 (2 × 24 sockets), [[ADS1220|Olimex BB-ADS1220]] (thrust), 4 × Adafruit [[MAX31856]], 7.5k/15k pressure dividers with 10 nF caps on A0/A1, screw terminals (5 mm pitch: [[Load cell|load cell]] 2+3 dovetailed, pressure, power), optional second ADS1220 socket, [[LP2985]] 5 V analog [[LDO]] footprint, AVDD select jumper, LEDs on pins 28-30.

## Bring-up so far (2026-11-10, minimal fit)
Teensy, ADS #1, 4 MAX, R1-R4, C6/C7, USB power, J4/J12/J13 bridged 1-2: ADS registers read back correctly at about 980 SPS, pressure and 5 V rail OK, T1 OK; T2-T4 show fault 0x02 until probes are fitted (expected: open thermocouple).

## Why v1 has no SYNC input
[[SYNC link Board 1 to box|SYNC]] was agreed after v1 was ordered. The fix for v1 is a bodge wire from J1 pad 9 (Teensy pin 7) to a small [[Optocoupler|opto]] perfboard ([[Box and Board 1 integration review|integration review]]). [[Carrier v2]] put it on the board.

## Related
- [[Static test measurement box]]
- [[Carrier v2]]
- [[Carrier v3]]
