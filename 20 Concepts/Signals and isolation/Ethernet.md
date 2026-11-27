---
aliases:
  - "Ethernet magnetics"
  - "RJ45"
  - "Cat6"
tags:
  - network
  - interface
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Ethernet

> [!abstract] Definition
> Wired 10/100 Mbit networking over twisted pairs, with a transformer ("magnetics") at each end of every link.

## On our boards

![[eth_lc1_pcb.png]]
**LC1 PCB.** J14 cables to a WIZ850io (W5500) module, which carries its own magnetics (DEC-006).

![[eth_lc1_sch.png]]
**LC1 schematic.**

![[ethernet_magnetics_link.gif]]
**GIF.** The pulse transformers pass the signal but block DC, so the two grounds stay separate.

## How it works (3 layers of "how?")

- **How?** Each pair carries a differential signal; the receiver looks only at the difference ([[Differential signal]]).

  - **And how does that work?** The magnetics couple the signal through a transformer, so the two ends' grounds are isolated (typically rated 1500 V) ([[Galvanic isolation]]).

    - **And how does that work?** The PHY in the [[Teensy 4.1]] (DP83825I with the PJRC kit) or the [[LC1 UDP link|W5500]] module handles encoding; firmware just sends UDP datagrams.

## Why it matters (3 layers of "why?")

- **Why?** It reaches 100 m, which puts the operator a safe distance from the motor.

  - **But why?** It is isolated by construction.

    - **But why?** It carries the full 1 kHz data stream with huge margin.

## How we used it
[[Static test measurement box|Static test box]] (P5, blocked on the kit order), [[LC1]] via WIZ850io on J14. Cat6 shielding not yet verified.

## How it fails if done wrong
Bad crimps or unshielded runs past the pyro leads cause dropped datagrams; the dgram_seq gap counter reveals them.

## Sources
- [[PJRC Teensy 4.1 pinout cards]]
- [[WIZnet WIZ850io docs]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Related
- [[LC1 UDP link]]
- [[Static IP addressing]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
