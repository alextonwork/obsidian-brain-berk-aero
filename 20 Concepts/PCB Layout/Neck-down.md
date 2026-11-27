---
aliases:
  - "neck"
  - "necks"
  - "necking"
tags:
  - layout
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Neck-down

> [!abstract] Definition
> A short narrow section where a wide track must enter a small pad at fine pitch.

## On our boards

![[neck_board1_pcb.png]]
**Board 1 PCB.** PYRO_ARMED_12V (green) runs 1.0 mm, then necks down to 0.3 mm for the low-current branch to R34 (330 kΩ sense divider) and TP17.

![[neck_board1_3d.png]]
**Board 1 3D.**

![[neckdown_current_capacity.gif]]
**GIF.** $I=0.048\,\Delta T^{0.44}A^{0.725}$ (A in mil², 1 oz): the 0.3 mm neck only carries the µA sense current.

## How it works (3 layers of "how?")

- **How?** A 0.8 mm fire track cannot enter a 0.4 mm pad at 0.65 mm pitch.

  - **And how does that work?** So the last mm is pad-width.

    - **And how does that work?** [[LC1]] places pad-width stubs to a locked 0.6 mm bar, and the router only lands full width on the bar ([[LC1 DEC-015 Fine-pitch fire pins (U5 0.65 mm, Q1Q2 SON, Q4Q5 SOT-23)|LC1 DEC-015]]).

## Why it matters (3 layers of "why?")

- **Why?** The [[Autorouter blind spots|autorouter]] has no neck-down feature.

  - **But why?** A short neck adds little resistance and is heat-sunk at both ends.

    - **But why?** [[Board 1]] [[BQ25622]] BAT neck 0.2 × 1.3 mm at up to 5 A: about 3.5 mΩ, ~5 °C local rise ([[B1 FND-028 BQ25622 BAT pin leaves through a 0.2 mm x 1.3 mm neck that|B1 FND-028]]).

## The math
$R = \rho L/(wt) = 1.7\times10^{-8}\times1.3\,\text{mm}/(0.2\,\text{mm}\times35\,\mu m)\approx 3.2$ mΩ; at 5 A $P = 80$ mW.

## Related
- [[Track width]]
- [[Trace current capacity]]
