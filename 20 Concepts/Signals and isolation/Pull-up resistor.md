---
aliases:
  - "pull-up"
  - "pull-down"
  - "pull-downs"
  - "pull-ups"
  - "pull down"
  - "pull up"
tags:
  - signals
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Pull-up resistor

> [!abstract] Definition
> A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low.

## On our boards

![[pullup_carrier_pcb.png]]
**Carrier v3 PCB.** R9 (10 kΩ) sets SYNC_IN high until the opto pulls it low.

![[pullup_carrier_3d.png]]
**Carrier v3 3D.**

![[pullup_rise_compare.gif]]
**GIF.** $\tau=RC$: the pull-up value is a trade between edge speed and current. Board 1 I2C uses 2.2k (R25/R26).

## How it works (3 layers of "how?")

- **How?** An open-drain or open-collector output can only pull low; the pull-up provides the high.

  - **And how does that work?** The resistor value trades speed (the line's capacitance charges through it, $\tau = RC$) against current wasted when the line is low ($V/R$).

    - **And how does that work?** On a safety line, a pull-down guarantees the *off* state when the driver is unpowered or in reset.

## Why it matters (3 layers of "why?")

- **Why?** Floating CMOS inputs read random values, and a floating gate can half-turn-on a [[MOSFET]].

  - **But why?** That is why every ARM-domain gate and enable on the [[LC1|launch controller]] has a 100 kΩ pull-down: an unpowered domain must hold both fire switches off.

    - **But why?** And why [[Board 1]]'s [[SYNC link Board 1 to box|SYNC_MCU]] has a 100 kΩ pull-down: it must stay low through boot and reset so [[Static test measurement box|the box]] logs no false sync.

## How we used it
- Box: 10 kΩ to 3V3 on the [[Optocoupler|opto]] output (pin 7).
- Board 1: 100 kΩ pull-down on SYNC_MCU; [[Board 2 perception board|Boards 2/3]] must not load SYNC with less than 10 kΩ.
- LC1: 100 kΩ pull-downs on every ARM gate; 10k pull-ups on the view-knob encoder; [[Window watchdog|TPS3430]] WDO open-drain with a pull-up to MAIN.

## How it fails if done wrong
A [[Floating input|floating input]] on the [[Dead bus fire path|fire path]] is the classic unintended-fire mechanism: a nearby edge capacitively couples onto the gate ([[Capacitive coupling]]).

## Related
- [[Optocoupler]]
- [[Hardware sequencer]]
- [[Floating input]]
