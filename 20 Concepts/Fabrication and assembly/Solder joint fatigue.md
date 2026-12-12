---
aliases:
  - "joint fatigue"
  - "Coffin-Manson"
tags:
  - reliability
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Solder joint fatigue

> [!abstract] Definition
> Cracking of solder joints from repeated strain: thermal cycling (different expansion of part and board) or vibration ([[Board flex|board flex]]).

## On our boards

![[fatigue_board1_pcb.png]]
**Board 1 PCB.** R_PYRO3/R_PYRO4 (2512 resistors, 6.3 mm long) have the largest expansion mismatch and the shortest thermal-cycle life on the board.

![[fatigue_board1_3d.png]]
**Board 1 3D.**

![[solder_joint_fatigue_cycles.gif]]
**GIF.** $N_f \propto \Delta T^{-2}$: longer parts and bigger swings crack joints sooner.

## How it works (3 layers of "how?")

- **How?** Each cycle plastically deforms the solder a little.

  - **And how does that work?** Damage accumulates (Coffin-Manson for thermal, Basquin/Miner for vibration).

    - **And how does that work?** A crack grows until the joint opens, often intermittently first.

## Why it matters (3 layers of "why?")

- **Why?** It is the dominant hardware wear-out mechanism in the SpaceCube life-cycle analysis.

  - **But why?** Heavy parts near the board centre see the most flex.

    - **But why?** It is why heavy parts are staked and boards get four [[Mounting holes|mounting holes]] with standoffs.

## The math
Coffin-Manson: $N_f = C\,(\Delta\varepsilon_p)^{-n}$, $n \approx 2$. Miner's rule: failure when $\sum n_i/N_i = 1$.

## Sources
- [[NASA SpaceCube life cycle analysis (physics of failure)]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-61C High reliability assembly#Parts over 5 g must be supported]]

![[NASA SpaceCube life cycle analysis (physics of failure)#Conclusion]]

## Related
- [[Staking]]
- [[Mounting holes]]
- [[MLCC cracking]]
- [[ECSS-Q-ST-70-61C High reliability assembly]]
- [[NASA SpaceCube life cycle analysis (physics of failure)]]
