---
aliases:
  - "model checking"
  - "formal model"
  - "formal verification"
  - "fsm.py"
tags:
  - analysis
  - safety
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Formal model checking

> [!abstract] Definition
> Exhaustively exploring every reachable state of a model of a system to prove properties hold in all of them, instead of testing a few cases. The [[LC paper design]]'s `analysis/model/fsm.py` is an explicit-state model of the [[Hardware sequencer|hardware sequencer]], [[Dead bus fire path|fire path]] and firmware [[Launch controller state machine|FSM]], with an optional **adversarial MCU** that may output anything.

## On our boards

![[formal_lc1_pcb.png]]
**LC1 PCB.** The gates the model checks: HS_EN needs USED, NOT_EXPIRED, COUNT_OK and WDOG_OK (property P1).

![[formal_lc1_sch.png]]
**LC1 schematic.**

![[formal_model_states_lc1.gif]]
**GIF.** Exhaustive search over hardware + firmware states (analysis/model/fsm.py, results.json): property checks are proofs over the model, not over the real board.

## How it works (3 layers of "how?")

- **How?** Time is discrete (0.2 s ticks). Each tick: firmware sees inputs and last tick's hardware readbacks, writes FIRE_REQ/FIRE_CMD/kick; hardware settles; the unintended-launch predicate U is evaluated.

  - **And how does that work?** A breadth-first search visits every state: 43 152 states and 4.7 million transitions with correct firmware (21.5 s), 1 781 states with an adversarial MCU. Properties P1-P11 are checked in each.

    - **And how does that work?** Then faults are injected (27 kinds: each signal stuck at 0/1, HS/LS short, fast oscillator, window stuck, welded contacts, adversarial firmware) in every combination up to order 3 to find [[Cut set]]s.

## Why it matters (3 layers of "why?")

- **Why?** A safety argument written in prose can miss an interleaving; a search cannot (within its model's assumptions, which are listed in the model).

  - **But why?** It found a real design gap: a key contact welding after boot was a first-order cut set, fixed by reading the NC contact too (D36).

    - **But why?** It turns "no single fault can fire" into a checked claim: first-order cut sets = 0 (CONFIRMED).

## The math
Unintended launch predicate: $U \equiv I_{fire}\neq 0 \wedge \neg(\text{press}\ge T_{count,min} \wedge KEY_{ARM} \wedge \neg ABORT)$. Verified: $\square\,\neg U$ with no faults (correct and adversarial firmware).

## How we used it
LC paper design; results.json (runtime 168 s).

## Sources
- [[Berk launch controller paper design]]

## Related
- [[Cut set]]
- [[Hardware sequencer]]
- [[Launch controller state machine]]
- [[FMEA]]
- [[Monte Carlo tolerance analysis]]
