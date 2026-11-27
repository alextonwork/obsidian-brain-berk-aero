---
aliases:
  - "2S pack"
  - "2S Li-ion"
  - "2S1P"
tags:
  - power
  - battery
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[Carrier v3]]"
---

# Li-ion 2S pack

> [!abstract] Definition
> Two lithium-ion cells in series (2S), 6.0-8.4 V, nominal 7.2-7.4 V. [[LC1]] uses a 2S1P 18650 pack (assumed 2.9 Ah minimum).

## On our boards

![[pack2s_lc1_pcb.png]]
**LC1 PCB.** J1 (XT30) brings in the 2S pack: BAT_P (green) through F1 (8 A fuse), BATN (magenta) to the protection FETs.

![[pack2s_lc1_sch.png]]
**LC1 schematic.** Pack input.

![[li_ion_2s_pack_lc1.gif]]
**GIF.** 2S: 8.4 V full, 7.2 V nominal, 6.0 V cutoff (3.0 V/cell); 2.9 Ah minimum capacity.

## How it works (3 layers of "how?")

- **How?** Series doubles voltage, same capacity.

  - **And how does that work?** Each cell must be protected and balanced, hence the [[S-8252]].

    - **And how does that work?** Charged from 5 V USB by a [[BQ25886|boost charger]] (BQ25886).

## Why it matters (3 layers of "why?")

- **Why?** 2S gives enough voltage that the worst cold, low-battery fire current still exceeds the 2 A [[All-fire and no-fire current|all-fire]] budget ([[LCP D24 2S, not 3S|LCP D24]]).

  - **But why?** 3S would double [[eFuse]] dissipation in limit and need a buck-boost charger.

    - **But why?** [[Carrier v3|The carrier]]\'s optional VBAT is also 2S (8.4 V max) feeding the [[LP2985]].

## Related
- [[Battery protection IC]]
- [[BQ25886]]
- [[3S pack for the launch controller]]
