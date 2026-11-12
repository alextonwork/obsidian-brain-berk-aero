---
aliases:
  - "simulated reviewer"
  - "reviewer rounds"
  - "design review"
tags:
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
---

# Simulated design review

> [!abstract] Definition
> The [[LC paper design]]'s review rounds 1-3 by a **simulated** reviewer (not feedback from Berk Aerospace Systems), plus verifier reports on parts, sources, circuit, numbers, derivations, [[Formal model checking|formal model]] and integrity. It produced decisions D35-D72.

## How it works (3 layers of "how?")

- **How?** A reviewer persona reads the PDF and files numbered blockers (B1, B2...).

  - **And how does that work?** Each blocker is answered by a decision row citing it (e.g. D56 "Reviewer round 2 B1").

    - **And how does that work?** The next round checks the fixes.

## Why it matters (3 layers of "why?")

- **Why?** A second, adversarial reading finds what the author does not (e.g. D64 counter start state, D65 [[Status lamps|HOT lamp]] logic).

  - **But why?** Labelling it "simulated" keeps it honest: it is not an external approval.

    - **But why?** The decision trail shows why each odd-looking detail exists.

## Sources
- [[Berk launch controller paper design]]

## Related
- [[LC paper design]]
- [[Number ledger]]
- [[Formal model checking]]
