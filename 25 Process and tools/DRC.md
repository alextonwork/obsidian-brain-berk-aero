---
aliases:
  - "ERC"
  - "design rule check"
  - "DRC/ERC"
  - "parity"
  - "kicad-cli"
tags:
  - process
  - drc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# DRC

> [!abstract] Definition
> **Design rule check**: [[KiCad 7 versus KiCad 10|KiCad]] compares the board against its rules (clearance, [[Track width|track width]], [[Annular ring|annular ring]], [[Courtyard|courtyards]], unconnected items, [[Copper pour|zone]] fills, [[Thermal relief|thermal relief]] spokes) and reports violations. **ERC** (electrical rules check) does the same for the schematic; **parity** checks schematic and board agree.

## How it works (3 layers of "how?")

- **How?** Rules come from board setup, [[Netclass|netclasses]] and a custom `.kicad_dru` file ([[Custom design rules]]).

  - **And how does that work?** Run in the GUI (Inspect > Design Rules Checker) or headless with `kicad-cli pcb drc`.

    - **And how does that work?** CI runs DRC + ERC + parity on every push in KiCad 10.0.8 ([[Continuous integration]]).

## Why it matters (3 layers of "why?")

- **Why?** It catches geometry errors that the fab would reject or that would short.

  - **But why?** Different KiCad versions find different things: KiCad 10 found 5 errors KiCad 7 missed ([[B1 FND-019 KiCad 10 DRC (bro, 2026-11-08) found 5 errors KiCad 7|FND-019]]).

    - **But why?** But passing DRC only means the rules you wrote are met ([[DRC passes is not the same as good]]).

## How we used it
[[Board 1]] r35/r36: 0 errors, 0 unconnected, parity 0. [[Carrier v3]]: 0 errors, 18 explained warnings. [[LC1]]: in CI.

## Related
- [[Custom design rules]]
- [[KiCad 7 versus KiCad 10]]
- [[DRC passes is not the same as good]]
- [[Continuous integration]]
- [[Release package]]
