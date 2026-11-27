---
aliases:
  - "via-to-pad"
tags:
  - fab
  - dfm
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Same-net via to pad spacing

> [!abstract] Definition
> A via very close to a pad of the **same** net. Electrically fine; for the fab it can leave no room for a solder-mask dam between them.

## On our boards

![[svpad2_board1_pcb.png]]
**Board 1 PCB.** Residual same-net via from CHG-006: GND at C28 pad 2. It and the other 6 residuals (e.g. CHG_SW at C2) are tented so solder cannot wick in.

![[svpad2_board1_3d.png]]
**Board 1 3D.**

![[samenet_via_pad_fnd020.gif]]
**GIF.** DRC allows a same-net via touching its pad; JLC DFM flags gaps under ~0.1 mm because solder can wick down the hole.

## How it works (3 layers of "how?")

- **How?** [[DRC]] ignores same-net [[Clearance|spacing]].

  - **And how does that work?** [[JLC DFM]] flags [[Via|vias]] 0.02-0.09 mm from [[Pad size|pads]].

    - **And how does that work?** Without a [[Solder mask dam|mask dam]], solder can flow from the pad into the via.

## Why it matters (3 layers of "why?")

- **Why?** It causes a fab query or a starved joint.

  - **But why?** CHG-006 moved 15 vias; 7 boxed-in ones stayed, all tented ([[B1 FND-020 JLC DFM report on r34 (bro upload 2026-11-08) 50|B1 FND-020]]).

    - **But why?** [[Continuous integration|jlc_precheck]] does not cover this case (handoff note).

## Related
- [[Solder mask dam]]
- [[JLC DFM]]
- [[Via in pad]]
