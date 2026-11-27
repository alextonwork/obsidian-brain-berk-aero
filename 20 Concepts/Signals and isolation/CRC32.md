---
aliases:
  - "CRC"
  - "cyclic redundancy check"
tags:
  - network
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# CRC32

> [!abstract] Definition
> A 32-bit **cyclic redundancy check**: the remainder of dividing the message (as a polynomial over GF(2)) by a fixed generator polynomial. The receiver recomputes it; any mismatch means the data changed in transit.

## On our boards

![[crc_lc1_pcb.png]]
**LC1 PCB.** J14: datagrams arrive through the W5500 module; firmware checks magic, version and CRC32.

![[crc_lc1_sch.png]]
**LC1 schematic.**

![[crc32_bitflip.gif]]
**GIF.** zlib CRC32 (poly 0xEDB88320) of a test datagram; one flipped bit changes the whole remainder.

## How it works (3 layers of "how?")

- **How?** Treat the bytes as a long binary polynomial $M(x)$.

  - **And how does that work?** Compute $R(x) = M(x)\,x^{32} \bmod G(x)$ with the IEEE 802.3 polynomial $G = \texttt{0x04C11DB7}$ (bit-reversed `0xEDB88320` in zlib's table form).

    - **And how does that work?** Append $R$. Any single burst error of 32 bits or less is always detected, and random corruption slips through with probability about $2^{-32}$.

## Why it matters (3 layers of "why?")

- **Why?** [[LC1 UDP link|UDP]]'s own 16-bit checksum is optional in IPv4 and weak; the spec adds its own check end to end.

  - **But why?** A wrong thrust number on the [[LC1|launch controller]] display is misleading at exactly the moment the operator is watching.

    - **But why?** Using the zlib/802.3 variant means the laptop can check it with Python's `zlib.crc32` in one line.

## The math
$$R(x) = \left(M(x)\cdot x^{32}\right) \bmod G(x),\quad G(x) = x^{32}+x^{26}+x^{23}+x^{22}+x^{16}+x^{12}+x^{11}+x^{10}+x^8+x^7+x^5+x^4+x^2+x+1$$
Undetected-error probability for random corruption $\approx 2^{-32} \approx 2.3\times10^{-10}$.

## How we used it
Every box datagram (port 9000) and every LC1 event (port 9001) ends in CRC32 over all preceding bytes.

## Sources
- [[LC1 UDP packet spec]]

## Related
- [[LC1 UDP link]]
