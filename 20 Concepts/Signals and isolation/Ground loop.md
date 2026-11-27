---
aliases:
  - "ground loops"
  - "ground tie"
tags:
  - grounding
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Ground loop

> [!abstract] Definition
> A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). The loop has area and resistance, so any current or changing magnetic field through it makes a voltage *between the two grounds*, which then appears in series with the signal.

## On our boards

![[gloop_carrier_pcb.png]]
**Carrier v3 PCB.** Bonding the shield at one point (J20) avoids a second ground path through the load-cell cable.

![[gloop_carrier_3d.png]]
**Carrier v3 3D.**

![[ground_loop_emf.gif]]
**GIF.** Faraday: a loop of area A in a changing field sees $V=A\,dB/dt$; break the loop or shrink it.

## How it works (3 layers of "how?")

- **How?** Two boards each have a ground. Connect a sensor wire and its ground between them, and also connect both to a laptop by USB: now there are two ground paths in parallel, a closed loop.

  - **And how does that work?** Current that belongs to one board (a pyro pulse, a [[Boost converter|boost converter]]'s ripple) splits between the paths in inverse proportion to their impedance, so some of it flows through the *signal* ground wire.

    - **And how does that work?** That current times the wire's resistance and inductance is a voltage, $V = I R + L\,di/dt$, added directly to the measured signal. For a [[Load cell|load cell]] with about 2 mV/V full scale, a few mV of ground shift is a large error.

## Why it matters (3 layers of "why?")

- **Why?** The [[Static test measurement box|static test box]] measures microvolt-level bridge signals while [[Board 1]] dumps about 4 A through its [[Pyro channel|pyro channels]] and [[LC1]] dumps up to 4.8 A into an [[igniter]].

  - **But why?** If the grounds were joined, even 10 mΩ of shared wire at 4 A is 40 mV, thousands of times the load cell's resolution, so the thrust trace would show a spike exactly at ignition, the moment you care about.

    - **But why?** So the systems are joined only through [[Galvanic isolation]]: an [[Optocoupler]] for SYNC and [[Ethernet|Ethernet magnetics]] for UDP. On test day the box talks to the laptop only over Ethernet and Board 1 only over radio, because two USB cables to one laptop would tie the grounds again.

## The math
Error voltage from a shared ground path of resistance $R_g$ and inductance $L_g$:
$$V_{err} = I_{share} R_g + L_g \frac{dI_{share}}{dt}$$
Example: 4 A pyro pulse, 10 mΩ shared wire: $V_{err} = 4 \times 0.010 = 40$ mV. The load cell signal at 1 kg is roughly $20\,800$ counts; the [[ADS1220]] at [[Programmable gain amplifier|gain 128]] has an LSB near $2 \times 2.5/128/2^{24} \approx 2.3$ nV, so 40 mV is millions of LSB.

## How we used it
- **Box ↔ Board 1:** no shared conductor. SYNC crosses through a PC817 on the box side ([[SYNC link Board 1 to box]]).
- **Box ↔ LC1:** only Ethernet, isolated by the RJ45 magnetics ([[LC1 UDP link]], [[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The|DEC-014]]).
- **Test-day rule:** box ↔ laptop by Ethernet only; Board 1 ↔ laptop by radio only.
- Cable shields are grounded at one end only (the box end), so the shield is not a loop.

## How it fails if done wrong
- A shared ground wire between pyro and analog systems → spikes, offsets and possibly resets at ignition.
- Two USB cables into one laptop → hidden ground tie through the laptop, defeating the isolation.
- Shield grounded at both ends over a long run → shield current, hum.

## Alternatives we did not choose
- [[Split AGND and DGND planes]]

## Sources
- [[NASA-HDBK-4001A Electrical grounding architecture]]
- [[Box and Board 1 integration review]]
- [[LC1 UDP packet spec]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#DC ground currents upset magnetometers]]

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Related
- [[Galvanic isolation]]
- [[Common impedance coupling]]
- [[Chassis bond]]
- [[Separation of measurement and firing]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
