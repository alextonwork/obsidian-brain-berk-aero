---
aliases:
  - "order list"
  - "parts list"
tags:
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Parts order

> [!abstract] Definition
> The non-PCB purchase list for integrating and building: [[Optocoupler|opto]] parts, connectors, caps, SD cards, [[Pyro current limiting resistor|pyro limiter]] resistors. Prepared around $128 (2026-11-10 review), waiting on bro.

## On our boards

![[parts_carrier_pcb.png]]
**Carrier v3 PCB.** J1/J2 (24-pin sockets) and U2 (PC817C opto) are parts ordered separately from the bare PCB.

![[parts_carrier_3d.png]]
**Carrier v3 3D.**

![[parts_order_carrier_v3_lines.gif]]
**GIF.** First lines of the real carrier v3 parts-to-order list.

## How it works (3 layers of "how?")

- **How?** Collected from each thread's "to order" lists.

  - **And how does that work?** Each part is checked for stock and price before stating it (bro's standing preference).

    - **And how does that work?** Stock that cannot be read (Digi-Key JavaScript pages) is marked unverified.

## Why it matters (3 layers of "why?")

- **Why?** Integration needs 2× PC817C, 1× SM02B-GHS-TB, 1× 10 nF disc cap, maybe a 3rd SD card.

  - **But why?** [[Board 1]] needs CRM2512-JW-4R7ELF stock confirmed.

    - **But why?** Claude never orders: spending is bro's call.

## Related
- [[BOM]]
- [[Optocoupler]]
- [[Pyro current limiting resistor]]
