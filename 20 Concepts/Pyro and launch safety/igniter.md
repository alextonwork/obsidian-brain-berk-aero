---
aliases:
  - "igniters"
  - "initiator"
  - "e-match"
  - "e-matches"
  - "ematch"
tags:
  - pyro
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# igniter

> [!abstract] Definition
> The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature and it flashes, lighting the motor. Its two key ratings are the **[[All-fire and no-fire current|all-fire current]]** (always fires) and the **no-fire current** (never fires, however long applied).

## On our boards

![[ign_board1_pcb.png]]
**Board 1 PCB.** The two e-match terminals J_PYRO1/J_PYRO2 (1.0 Ω assumed in the schematic value).

![[ign_board1_sch.png]]
**Board 1 schematic.**

![[ign_board1_3d.png]]
**Board 1 3D.**

![[igniter_energy_time.gif]]
**GIF.** $E=I^2Rt$: at 3.8 A the assumed 15 mJ arrives in ~1 ms; below no-fire, heat leaks away faster than it builds.

## How it works (3 layers of "how?")

- **How?** Current through the bridgewire's resistance (about 0.65-2.0 Ω assumed for [[LC1]]) dissipates $I^2R$ as heat.

  - **And how does that work?** Below the no-fire current (0.10 A assumed) the wire reaches a steady temperature below ignition: heat in equals heat lost. Above the all-fire current (2.0 A assumed) it heats past ignition in milliseconds.

    - **And how does that work?** It needs an energy of about 15 mJ (assumed) delivered faster than it can leak away, so a 4.3 A current into the lowest loop ignites in about 1.3 ms.

## Why it matters (3 layers of "why?")

- **Why?** Every pyro design number hangs off these two ratings: fire current must be safely above all-fire, and every test or fault current safely below no-fire (and below the maker's maximum test current, 10 mA for the strictest maker).

  - **But why?** They vary between makers and are often not published, so LC1 marks them "assumed" in the ledger and lists them as things to confirm for the actual initiator (MJG Firewire ratings are a reference).

    - **But why?** Margins are computed against them in [[Fire current worst case calculation]] (2.18 A worst case, 9 % over all-fire) and [[Continuity sense]] (8.7 mA worst fault, 87 % of the strict 10 mA test limit).

## The math
Ignition time with constant current: $t_{ign} \approx \frac{E_{ign}}{I^2 R}$. LC1: $\frac{15\,\text{mJ}}{4.26^2 \times 0.65} \approx 1.3$ ms.
Margins: fire current $\ge I_{allfire}$, test and fault currents $\le I_{nofire}$ and $\le I_{test,max}$.

## How we used it
- **LC1:** all-fire 2.0 A, no-fire 0.10 A, strictest max test 10 mA, 6 m of leads each way. Igniter pair twisted, own gland ([[LC1 DEC-014 LC1 shares no conductor with Board 1 or the box. The|DEC-014]]).
- **[[Board 1]]:** [[Pyro channel|pyro channels]] drive e-matches at about 3.8 A; firmware max 50 ms. Until an independent review of pyro failure behaviour, tests use 1 Ω [[Dummy load|dummy loads]] only.

## How it fails if done wrong
Too little current → no ignition (dud). Too much test current or a fault current above no-fire → unintended ignition. Lead resistance in cold weather eats the margin.

## Sources
- [[MJG Firewire initiator ratings]]
- [[NASA LaRC pyro firing circuit design]]
- [[NFPA 1127 Code for High Power Rocketry]]

## Related
- [[All-fire and no-fire current]]
- [[Pyro channel]]
- [[Continuity sense]]
- [[Fire current worst case calculation]]
- [[Dummy load]]
