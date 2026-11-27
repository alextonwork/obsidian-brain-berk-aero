---
aliases:
  - "static IPs"
  - "static IP"
  - "192.168.50.x"
tags:
  - network
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Static IP addressing

> [!abstract] Definition
> Each device is given a fixed IP address by hand instead of asking a DHCP server. On the test stand there is no router, so a static scheme is the only one that always works.

## On our boards

![[sip_lc1_pcb.png]]
**LC1 PCB.** Its address is fixed in firmware (DEC-007).

![[sip_lc1_sch.png]]
**LC1 schematic.**

![[static_ip_subnet.gif]]
**GIF.** Every device has a hand-set address in one /24, so the link works with no infrastructure.

## How it works (3 layers of "how?")

- **How?** Pick a private subnet: 192.168.50.0/24 (netmask 255.255.255.0).

  - **And how does that work?** Assign laptop .1, box .2, [[LC1]] .30. [[Static test measurement box|The box]] broadcasts to .255 so any listener receives it.

    - **And how does that work?** With no gateway and no DHCP, a cable plugged in is a working link within a second.

## Why it matters (3 layers of "why?")

- **Why?** No WiFi is allowed in the box (bro's requirement), and the field has no network infrastructure.

  - **But why?** Fixed addresses make firmware and the laptop script trivial.

    - **But why?** Broadcast means LC1 and the laptop can both listen without the box knowing who is there.

## How we used it
Box ≤100 m [[Ethernet|Cat6]] to the laptop; LC1 on the same subnet ([[LC1 UDP link|UDP spec]] v0.2).

## Sources
- [[LC1 UDP packet spec]]
- [[Static Test Box Main Design]]

## Related
- [[LC1 UDP link]]
- [[Ethernet]]
