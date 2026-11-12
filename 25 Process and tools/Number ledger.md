---
aliases:
  - "ledger"
  - "ledger.json"
  - "calc.py"
tags:
  - process
  - analysis
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC paper design]]"
---

# Number ledger

> [!abstract] Definition
> The [[LC paper design]]'s single source of numbers: `analysis/ledger.json`. Every printed number (value, unit, text, source type, equation) comes from it; a release gate fails if the PDF prints a number not in the ledger.

## How it works (3 layers of "how?")

- **How?** `calc.py` computes every derived quantity from `design.yaml` inputs, tagged datasheet / assumed / design / computed.

  - **And how does that work?** `verify_numbers.py` checks the PDF text against the ledger.

    - **And how does that work?** [[Monte Carlo tolerance analysis|Monte Carlo]] results (`mc_timers.py`) and model results feed in the same way.

## Why it matters (3 layers of "why?")

- **Why?** A hand-typed number in a document drifts from the analysis after the first change.

  - **But why?** Tagging each input as datasheet vs assumed makes the weak points visible ([[igniter|initiator]] ratings are all "assumed").

    - **But why?** This vault quotes ledger numbers directly (e.g. 2.18 A, 8.7 mA, 8.3 s).

## Sources
- [[Berk launch controller paper design]]

## Related
- [[Fire current worst case calculation]]
- [[Monte Carlo tolerance analysis]]
- [[Simulated design review]]
- [[LC paper design]]
