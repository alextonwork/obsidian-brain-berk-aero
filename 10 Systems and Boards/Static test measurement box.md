---
aliases:
  - "static test box"
  - "test box"
  - "the box"
tags:
  - system
type: system
cssclasses:
  - bk-system
---

# Static test measurement box

> [!abstract] What it is
> A Pelican-case data logger that measures a rocket motor on a static test stand: **thrust** ([[Load cell|load cell]]), **chamber pressure** (transducer), **temperatures** (4 [[Thermocouple|thermocouples]]). It logs to SD at 1 kHz and mirrors live data to a laptop over [[Ethernet]]. It never fires anything.

```mermaid
flowchart LR
  LC[Load cell QLMH-P 100 kg] --> ADC1[ADS1220 #1 24-bit]
  PT[Pressure transducer 0.5-4.5 V] --> DIV[7.5k/15k divider] --> A0[Teensy A0]
  PT -.future.-> ADC2[ADS1220 #2]
  TC[4x Type K thermocouples] --> MAX[4x MAX31856]
  ADC1 -->|SPI1| T[Teensy 4.1]
  ADC2 -->|SPI1| T
  MAX -->|SPI0| T
  A0 --> T
  T --> SD[microSD log 1 kHz]
  T -->|Ethernet UDP 9000| LAP[Laptop 192.168.50.1]
  B1[Board 1 SYNC] -->|PC817 opto| T
  T -->|UDP broadcast| LC1[LC1 launch controller]
```

## The boards that make it
- [[Carrier v1]]: first PCB, received 2026-11-10, being assembled.
- [[Carrier v2]]: added the [[SYNC link Board 1 to box|SYNC]] [[Optocoupler|opto]] input. Not ordered.
- [[Carrier v3]]: analog re-layout. Not ordered, waiting on bro's gates.

## Why it is built this way
- **Why a box at all?** A motor test only happens once per motor, so the data must be captured reliably: the SD card is the primary record and the Ethernet stream is a convenience.
  - **Why SD first?** Ethernet can drop packets; a local file at 1 kHz cannot be "lost in transit". P1 proved it: 1,797,685 rows in 30 min, 0 missing.
    - **Why does that matter?** Thrust curves need every sample for total impulse $I = \int F\,dt$; a gap biases the integral.
- **Why never fire from the box?** Keeping measurement and ignition in separate boxes means a measurement bug can never cause an ignition. See [[Separation of measurement and firing]].

## Prototype stages
P1 SD logging (done) → P2 thrust (working, kettlebell sign-off pending) → P3 temperatures (done) → P4 pressure (working) → P5 Ethernet (kit not ordered) → P6 in the case → P7 outdoor dry run. See [[Static test box prototype stages]].

## Key numbers
- Load cell slope about 20,800 counts/kg at 3.3 V excitation (see [[Load cell counts per kg derivation]]).
- [[Pressure transducer]] reads about 0.44 V at 0 psi (zeroed in software).
- [[Static IP addressing|Static IPs]]: box 192.168.50.2, laptop .1, [[LC1]] .30.

## Related
- [[Carrier v1]]
- [[Carrier v2]]
- [[Carrier v3]]
- [[Teensy 4.1]]
- [[Pelican case integration]]
- [[LC1 UDP link]]
