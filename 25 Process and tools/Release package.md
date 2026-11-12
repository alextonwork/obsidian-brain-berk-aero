---
aliases:
  - "release.py"
  - "kicad_release"
  - "UNAPPROVED package"
  - "release candidate"
tags:
  - process
  - fab
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Release package

> [!abstract] Definition
> The output of `tools/kicad_release/release.py`: [[Gerber files|Gerbers]], drill, [[BOM]], position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the release.

## How it works (3 layers of "how?")

- **How?** Runs the [[DRC|DRC/ERC]]/parity gate first; refuses to package on errors.

  - **And how does that work?** Refills [[Copper pour|zones]] in [[KiCad 7 versus KiCad 10|KiCad 10]] so the copper matches what bro would see.

    - **And how does that work?** Names the zip UNAPPROVED so it can never be mistaken for an approved release.

## Why it matters (3 layers of "why?")

- **Why?** The fab file must be exactly what passed the checks.

  - **But why?** A KiCad 7 export (container) would have different zone fills than KiCad 10 (bro's PC).

    - **But why?** [[Board 1]] order zip: `vtvl_board1_r35_kicad10_gerbers_UNAPPROVED.zip`, superseded by r36.

## Related
- [[Gerber files]]
- [[DRC]]
- [[Continuous integration]]
- [[Gate status]]
