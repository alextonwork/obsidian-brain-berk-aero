---
aliases:
  - "cut sets"
  - "minimal cut set"
  - "first-order cut set"
  - "single-point failure"
tags:
  - analysis
  - safety
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
  - "[[LC1]]"
---

# Cut set

> [!abstract] Definition
> A set of component faults that together are enough to cause the top event (here: unintended fire current). A **minimal** cut set has no smaller subset that also works; its size is its **order**.

## On our boards

![[cutset_lc1_pcb.png]]
**LC1 PCB.** Two separate AND-gate packages, U9 and U10 (SN74LV21A), so one package fault cannot enable both switches.

![[cutset_lc1_sch.png]]
**LC1 schematic.**

![[cut_sets_lc1_model.gif]]
**GIF.** From analysis/model/results.json: no single fault causes a launch; 8 pairs and 10 triples can.

## How it works (3 layers of "how?")

- **How?** List every fault mode.

  - **And how does that work?** For each combination, ask: does the top event become reachable?

    - **And how does that work?** Keep the minimal ones; order 1 means a single-point failure.

## Why it matters (3 layers of "why?")

- **Why?** "No first-order cut set" is the formal way of saying "no single failure can fire".

  - **But why?** LC paper results: order 1: none. Order 2: 8, of which 4 are hardware-only ([[Hardware sequencer|HS_EN]] stuck-1 or HS short, combined with LS_GATE stuck-1 or LS short), and 4 need an adversarial MCU plus one hardware fault ([[Key switch and ABORT|ABORT]] welded, COUNT_OK stuck-1, key welded, or fast oscillator). Order 3: 10.

    - **But why?** Every second-order set still needs the operator to have the key in ARM and [[Dead-man LAUNCH button|LAUNCH]] pressed, so a human action is part of each.

## The math
For independent faults with probabilities $p_i$, a cut set's probability is $\prod p_i$; the top event is approximately $\sum_{\text{cut sets}}\prod p_i$. Moving from order 1 to order 2 multiplies by another small $p$.

## How we used it
[[LC paper design]] formal analysis.

## Related
- [[Formal model checking]]
- [[FMEA]]
- [[Dead bus fire path]]
