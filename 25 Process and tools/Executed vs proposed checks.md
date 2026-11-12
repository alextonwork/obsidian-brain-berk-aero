---
aliases:
  - "executed check"
  - "proposed check"
tags:
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Executed vs proposed checks

> [!abstract] Definition
> A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `evidence/`.

## How it works (3 layers of "how?")

- **How?** Verification matrix rows start PROPOSED.

  - **And how does that work?** Running the check writes a report (drc_v3.rpt, ci_runs.md) and moves the row to executed, still not "approved".

    - **And how does that work?** Bench results from bro are recorded with who ran them and when.

## Why it matters (3 layers of "why?")

- **Why?** Avoids the most common evidence failure: a plan read as a result.

  - **But why?** Lets a reviewer see exactly what is known.

    - **But why?** The CLAUDE.md rules require it.

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[GSFC-STD-7000B GEVS#Tailoring the verification plan]]

## Related
- [[PCB evidence workflow]]
- [[Continuous integration]]
- [[GSFC-STD-7000B GEVS]]
