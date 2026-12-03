---
aliases:
  - "latent defect"
  - "latent damage"
  - "walking wounded"
tags:
  - concept
  - qa
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Latent failure

> [!abstract] Definition
> Damage that does not stop a part working at first, but makes it fail later under heat, vibration, voltage or time. A flex-cracked MLCC that passes test and shorts weeks later is the classic case.

## On our boards

![[mlcc_crack_lc1_pcb.png]]
**LC1 PCB.** C28 (220 nF C0G capacitor, 1210), the most flex-sensitive chip on LC1: a crack there could pass test and fail later.

![[latent_failure_timeline.gif]]
**GIF.** Damage → passes test → grows with every thermal and vibration cycle → fails in the field.

## How it works (3 layers of "how?")

- **How?** The damage event (a bend, a hot iron, a drop) leaves a crack or weak joint.

  - **And how does that work?** The part still measures fine, so it passes inspection and functional test.

    - **And how does that work?** Thermal cycling, vibration, moisture and voltage slowly grow the defect until it fails.

## Why it matters (3 layers of "why?")

- **Why?** It is the worst kind of defect: it escapes testing and shows up in the field, often at the worst moment.

  - **But why?** Screens (thermal cycling, vibration, burn-in) can shake some out before flight, but not all.

    - **But why?** So the real fix is prevention: rules for handling, placement and part choice ([[Avionics MLCC crack mitigation]]).

## Related
- [[MLCC cracking]]
- [[Flex crack]]
- [[MLCC cracking risk phases]]
- [[FMEA]]
- [[Avionics MLCC crack mitigation]]
