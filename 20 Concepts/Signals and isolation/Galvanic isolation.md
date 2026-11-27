---
aliases:
  - "isolation"
  - "isolated"
  - "isolation barrier"
tags:
  - grounding
  - isolation
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Galvanic isolation

> [!abstract] Definition
> **Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a magnetic field (transformer) or an electric field (capacitive isolator).

## On our boards

![[galv_carrier_pcb.png]]
**Carrier v3 PCB.** J19 brings SYNC_BOX and B1_GND (magenta) only to the LED side of U2 (PC817C).

![[galv_carrier_3d.png]]
**Carrier v3 3D.**

![[galvanic_isolation_offset.gif]]
**GIF.** With no conductor between the grounds, an offset makes no current; only light crosses.

## How it works (3 layers of "how?")

- **How?** An isolator has an input side and an output side with an insulating barrier between them, rated in volts it can withstand.

  - **And how does that work?** The signal is converted to something that crosses an insulator: photons in a [[Optocoupler]], flux in [[Ethernet|Ethernet magnetics]], or a modulated carrier across a capacitor.

    - **And how does that work?** Because no current can flow across the barrier, each side keeps its own ground, and ground currents on one side cannot reach the other ([[Ground loop]]).

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] and [[LC1]] move amps; [[Static test measurement box|the box]] measures microvolts. Isolation keeps those currents apart.

  - **But why?** It also limits damage: a fault on the pyro side can't put battery voltage onto the box's ADC.

    - **But why?** And it means the systems can't share a fault, which is a safety argument for keeping firing separate from measurement ([[Separation of measurement and firing]]).

## How we used it
- **[[SYNC link Board 1 to box|SYNC]] (Board 1 → box):** PC817 opto on the box's perfboard.
- **[[LC1 UDP link|UDP]] (LC1 ↔ box):** Ethernet's transformer magnetics in the WIZ850io and the [[Teensy 4.1]] Ethernet kit. *Not verified:* the PJRC magnetics' isolation rating.
- **Board 1 ↔ laptop:** radio only on test day.

## How it fails if done wrong
If any wire bypasses the barrier (a shared GND pin, a USB cable, a bonded case) the isolation is gone, silently. Check with a meter: no beep between the box GND and Board 1 GND (combined test list item 3).

## Sources
- [[NASA-HDBK-4001A Electrical grounding architecture]]
- [[Sharp PC817 datasheet]]
- [[Box and Board 1 integration review]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Related
- [[Optocoupler]]
- [[Ground loop]]
- [[LC1 UDP link]]
- [[SYNC link Board 1 to box]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
