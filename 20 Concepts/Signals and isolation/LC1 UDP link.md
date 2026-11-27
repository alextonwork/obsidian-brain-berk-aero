---
aliases:
  - "UDP link"
  - "UDP"
  - "UDP spec"
  - "port 9000"
  - "W5500"
  - "WIZ850io"
tags:
  - interface
  - network
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# LC1 UDP link

> [!abstract] Definition
> The [[Ethernet]]/UDP protocol between the [[Static test measurement box|static test box]] and the launch controller [[LC1]] (draft v0.2, 2026-11-12). The box broadcasts thrust and pressure on **port 9000**; LC1 sends **log-only** FIRE events to the box on **port 9001**. LC1 acts on nothing it receives.

## On our boards

![[udp2_lc1_pcb.png]]
**LC1 PCB.** Box data arrives on UDP 9000 via J14; LC1 sends log-only FIRE events on UDP 9001 (DEC-007).

![[udp2_lc1_sch.png]]
**LC1 schematic.**

![[lc1_udp_datagram_size.gif]]
**GIF.** Layout from protocol draft v0.2; LC1 shows NO DATA after 0.5 s of silence.

## How it works (3 layers of "how?")

- **How?** [[Static IP addressing|Static IPs]] on 192.168.50.0/24: laptop .1, box .2, LC1 .30 (WIZ850io W5500 module). No DHCP. Little-endian integers.

  - **And how does that work?** Box datagram = 28-byte header (magic `STB1`, version, mode, n_records, dgram_seq, tare, counts/N, counts/kPa, pressure zero) + N × 16-byte records (t_us, thrust counts, pressure counts, rec_seq, status) + CRC32. IDLE sends 10/s (each record the mean of ~100 samples); RECORDING sends 1 kHz samples in 50-sample datagrams (20/s, 832 B).

    - **And how does that work?** LC1 drops any datagram with a bad magic, version or [[CRC32]] and shows NO DATA after 0.5 s of silence. Its FIRE event (`LC1E`, FIRE_START/FIRE_END/ABORT, countdown, loop mΩ, CRC) is sent 3 times 20 ms apart, and the box logs it with its own t_us.

## Why it matters (3 layers of "why?")

- **Why?** bro wanted live thrust on the launch controller's knob display.

  - **But why?** But a network message must never be able to fire: so the protocol is one-way for anything that matters. The box never sends LC1 a command, and LC1 has no code path that fires from the network.

    - **But why?** Ethernet's magnetics give isolation for free, so the box and LC1 share no conductor ([[Galvanic isolation]]).

## The math
Datagram size in RECORDING: $28 + 50\times16 + 4 = 832$ B. Data rate $= 20 \times 832 \times 8 \approx 133$ kbit/s, about 0.13 % of 100 Mbit Ethernet.
Thrust in newtons $= (\text{counts} - \text{tare})/\text{counts\_per\_N}$.

## How we used it
- [[LC1 DEC-007 Ethernet link to the static test box LC1 is 192.168.50.30|DEC-007]] (link), [[LC1 DEC-006 Display (Adafruit 4694 Sharp 2.7 in) and Ethernet (WIZ850io|DEC-006]] (W5500 as a cabled module on J14), [[LC1 DEC-009 View knob a quadrature encoder with push on J11 (10k|DEC-009]] ([[Quadrature encoder|view knob]] pages thrust/pressure/loop/battery).
- Spec is DRAFT; neither side has firmware yet; needs [[Carrier v3|the carrier]] thread's check and bro's OK.

## How it fails if done wrong
- If LC1 could act on received packets, a spoofed or corrupted packet becomes a [[Dead bus fire path|fire path]].
- Without a sequence number, lost datagrams would be invisible; without CRC, corrupted numbers would display as real thrust.
- Decimating instead of averaging in IDLE would alias vibration into the live view.

## Sources
- [[LC1 UDP packet spec]]
- [[WIZnet WIZ850io docs]]
- [[PJRC Teensy 4.1 pinout cards]]

## Related
- [[CRC32]]
- [[Static IP addressing]]
- [[Galvanic isolation]]
- [[LC1]]
- [[Static test measurement box]]
