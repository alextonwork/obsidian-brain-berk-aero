---
aliases:
  - "IPC-2221"
  - "IPC-2152"
  - "trace ampacity"
tags:
  - layout
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Trace current capacity

> [!abstract] Definition
> How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts.

## On our boards

![[tcap_lc1_pcb.png]]
**LC1 PCB.** FUSED (green) and BAT_P (magenta) carry the fire current; trace_check rates them for 5.15 A, 1.8 s.

![[tcap_lc1_sch.png]]
**LC1 schematic.**

![[trace_current_lc1_fire.gif]]
**GIF.** For a steady 10 °C rise 0.8 mm carries ~2 A; the fire pulse is short (1.8 s), which is why trace_check also does a pulse/fusing estimate.

## How it works (3 layers of "how?")

- **How?** IPC-2221: $I = k\,\Delta T^{0.44}A^{0.725}$ with $A$ in mil² and $k = 0.048$ (outer) or 0.024 (inner).

  - **And how does that work?** Heat generated $I^2R$ must flow out through the board.

    - **And how does that work?** Short traces with [[Via|vias]] at each end run much cooler than the charts suggest.

## Why it matters (3 layers of "why?")

- **Why?** [[Board 1]] audit: 0.5 mm 1 oz outer trace ≈ 1.5 A at 10 °C rise, far short of 5 A.

  - **But why?** Inner layers cool worse, which is why In2 charger SW and 1 oz [[Copper weight|inner copper]] were weighed ([[B1 FND-018 Charger SW current now crosses In2 about 6 mm at 1.7-2.1 mm|B1 FND-018]]).

    - **But why?** Carrier: 0.8 mm +5V trunk has about 10× margin at 0.3 A.

## The math
$$I = 0.048\,\Delta T^{0.44}A^{0.725}$$ 0.5 mm × 35 µm = 19.7 mil × 1.38 mil = 27 mil²: $I = 0.048\times10^{0.44}\times27^{0.725}\approx 1.4$ A at 10 °C. See [[IPC-2221 trace width calculation]].

## Related
- [[IR drop]]
- [[Copper weight]]
- [[Power pours]]
