---
aliases:
  - "TVS"
  - "SMBJ10CA"
  - "transient suppressor"
tags:
  - protection
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# TVS diode

> [!abstract] Definition
> A **transient voltage suppressor**: a large-area avalanche diode that stays off below its standoff voltage and clamps fast above its breakdown, absorbing surges.

## On our boards

![[tvs_lc1_pcb.png]]
**LC1 PCB.** D3 (SMBJ10CA) across PAD_P/PAD_N at J7: lead surges and ESD get clamped before reaching the FETs.

![[tvs_lc1_sch.png]]
**LC1 schematic.**

![[tvs_board1_pcb.png]]
**Board 1 PCB.** D1 (SMAJ14A) on PYRO_BATT_RAW_12V.

![[tvs_board1_3d.png]]
**Board 1 3D.**

![[tvs_iv_smbj10ca.gif]]
**GIF.** Leakage only below standoff; above breakdown current rises steeply and the voltage is held near the clamp.

## How it works (3 layers of "how?")

- **How?** Below standoff it leaks only µA.

  - **And how does that work?** Above breakdown it conducts hard, holding the line near its clamp voltage.

    - **And how does that work?** Bidirectional (CA) parts clamp either polarity.

## Why it matters (3 layers of "why?")

- **Why?** Pack hot-plugging, lead inductance and ESD can spike a rail beyond IC ratings.

  - **But why?** [[LC1]] SMBJ10CA: standoff 10 V above the 8.4 V pack (19 % margin), clamp 17 V below the [[eFuse]]'s 28 V abs max.

    - **But why?** [[Board 1]] D1 protects the 13 V pyro rail.

## The math
Standoff margin $= (10 - 8.4)/8.4 = 19\%$. Clamp margin to eFuse abs max: $28/17 = 1.6\times$.

## How we used it
LC1 D3 SMBJ10CA; Board 1 D1 on the pyro rail.

## Related
- [[Flyback diode]]
- [[eFuse]]
