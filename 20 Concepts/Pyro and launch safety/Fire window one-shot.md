---
aliases:
  - "fire window"
  - "window one-shot"
  - "C_W"
  - "T_win"
tags:
  - safety
  - timing
  - math
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Fire window one-shot

> [!abstract] Definition
> The analog timer that closes the fire window: when USED sets, it charges a capacitor C_W through R_W; a comparator drops [[Hardware sequencer|NOT_EXPIRED]] when C_W passes half the ARM rail. The window can open only once per ARM power cycle.

## On our boards

![[window_lc1_pcb.png]]
**LC1 PCB.** CW copper (green) kept short beside U8 (TLV7031), ~13-17 mm after DEC-028, to limit leakage.

![[window_lc1_sch.png]]
**LC1 schematic.** RC one-shot: window 1.49 s nominal, 1.37-1.73 s worst case (DEC-018).

![[fire_window_rc_lc1.gif]]
**GIF.** $t=RC\ln2$; leakage on CW would lengthen the window, the unsafe direction (DEC-028).

## How it works (3 layers of "how?")

- **How?** USED going high drives R_W into C_W; $V_C = V_{ARM}(1-e^{-t/RC})$.

  - **And how does that work?** A comparator ([[Window comparator|TLV3201]] in the paper, TLV7031 on [[LC1]]) compares $V_C$ with $V_{ref} = V_{ARM}/2$; NOT_EXPIRED is high while $V_C < V_{ref}$.

    - **And how does that work?** It crosses at $t = RC\ln 2$. When ARM falls a diode (BAS116 on LC1, 5 nA leakage) dumps C_W into the rail so the next ARM cycle starts from zero.

## Why it matters (3 layers of "why?")

- **Why?** It bounds how long fire current can flow even if firmware never ends the pulse: firmware fires for 1.0 s; the window lasts 1.2-1.8 s (paper) and closes well before the 2.0 s POWER_UP re-check (D35).

  - **But why?** Using a ratio ($V_{ARM}/2$) of the same rail that charges the cap makes the time independent of the rail voltage.

    - **But why?** LC1 changed the 1 µF ±20 % film cap (out of stock) to 220 nF [[C0G dielectric|C0G]] 5 % with R_W 9.76 MΩ; the 4.5× higher resistance makes leakage matter, hence the 5 nA diode and pA-bias comparator ([[LC1 DEC-018 Fire window RC C28 1 uF film replaced by 220 nF C0G 5 %|DEC-018]]).

## The math
$$V_C(t) = V_{ARM}\left(1-e^{-t/R_W C_W}\right),\qquad V_C = \tfrac12 V_{ARM} \Rightarrow t_{win} = R_W C_W \ln 2$$
Paper: $2.15\,\text{M}\Omega \times 1\,\mu\text{F} \times 0.693 = 1.49$ s. LC1: $9.76\,\text{M}\Omega\times 220\,\text{nF}\times0.693 = 1.49$ s; worst case 1.37-1.73 s with 1 % divider, 5 mV offset and 15 nA leakage. See [[Fire window calculation]].

## How we used it
[[LC paper design]] D4/D30/D35; LC1 C28/R59/D10/U8.

## Sources
- [[TI TLV3201 datasheet]]
- [[TI TLV7031 datasheet]]
- [[KEMET C0G MLCC catalog]]
- [[Diodes BAS116 datasheet]]

## Figures
![[plot_fire_window_rc.png]]
![[anim_sequencer.gif]]

## Related
- [[Hardware sequencer]]
- [[Window comparator]]
- [[Fire window calculation]]
- [[C0G dielectric]]
- [[Monte Carlo tolerance analysis]]
