---
aliases:
  - "CI"
  - "GitHub Actions"
  - "kicad-check.yml"
  - "jlc_precheck"
tags:
  - process
  - tooling
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Continuous integration

> [!abstract] Definition
> GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official [[KiCad 7 versus KiCad 10|KiCad 10.0.8]] Docker image (same version as bro's PC), **[[Library source check|source_check]]**, **tools/kicad_release** ([[DRC]] + ERC + parity gate and an UNAPPROVED review package) and **tools/jlc_precheck** (report only).

## How it works (3 layers of "how?")

- **How?** Push → runner pulls `kicad/kicad:10.0.8-full` → runs the three tools.

  - **And how does that work?** Results appear in the Actions log and summary; [[Gerber files|Gerbers]] are an artifact.

    - **And how does that work?** Claude reads the run after each push and records it in `evidence/05_verification/` (e.g. ci_runs.md) as an [[Executed vs proposed checks|executed check]].

## Why it matters (3 layers of "why?")

- **Why?** bro no longer needs to open KiCad just to run DRC.

  - **But why?** The same check runs every time, so nothing slips between revisions.

    - **But why?** Whether CI replaces bro's own GUI run at a gate is bro's call.

## How we used it
First [[Board 1]] run on r35: DRC 0, unconnected 0, parity 0, ERC 0, matching bro's PC.

## Related
- [[DRC]]
- [[Release package]]
- [[Library source check]]
- [[JLC capabilities]]
- [[JLC DFM]]
