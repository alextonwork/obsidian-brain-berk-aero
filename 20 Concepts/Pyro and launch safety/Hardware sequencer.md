---
aliases:
  - "sequencer"
  - "HS_EN"
  - "LS_GATE"
  - "COUNT_OK"
  - "USED flip-flop"
  - "USED"
  - "NOT_EXPIRED"
tags:
  - safety
  - logic
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
---

# Hardware sequencer

> [!abstract] Definition
> The ARM-domain logic on the [[LC1|launch controller]] that decides, without firmware, when fire current may flow. Signals: PRESSED/RELEASED, COUNT_OK, USED, NOT_EXPIRED, [[Power-on reset|POR_N]], [[Window watchdog|WDOG_OK]], combined in two separate SN74LV21A 4-input AND packages into HS_EN and LS_GATE.

## On our boards

![[hwseq_lc1_pcb.png]]
**LC1 PCB.** The ARM-domain sequencer cluster: U6, U7, U8, U9.

![[hwseq_lc1_sch.png]]
**LC1 schematic.** "BLOCK: sequencer".

![[hardware_sequencer_lc1.gif]]
**GIF.** Logic without software decides when the high side may close: only after ~10.4 s of continuous press, once, for ~1.5 s.

## How it works (3 layers of "how?")

- **How?** **COUNT_OK** (CD74HC4060): an RC oscillator and 14-stage counter held in reset by RELEASED. After 8192 cycles of continuous press (nominal 10.4 s, 8.3-12.5 s) Q14 rises and a diode from Q14 to the oscillator node stops the count, latching COUNT_OK until release ([[Ripple counter timer]]).

  - **And how does that work?** **USED** (74LVC1G74 D flip-flop): D = COUNT_OK, CLK = FIRE_REQ rising edge, CLR = POR_N. It sets once per ARM power cycle. **NOT_EXPIRED** (comparator on an RC): high until about 1.5 s after USED sets, then low until ARM power cycles ([[Fire window one-shot]]).

    - **And how does that work?** **HS_EN** = USED ∧ NOT_EXPIRED ∧ COUNT_OK ∧ WDOG_OK drives the [[eFuse]]; **LS_GATE** = COUNT_OK ∧ FIRE_CMD ∧ WDOG_OK ∧ PRESSED drives the low-side FET. They are in separate packages (D45) so one package fault cannot set both.

## Why it matters (3 layers of "why?")

- **Why?** It bounds *when* (not before 8.3 s of press), *how long* (at most 1.8 s) and *how often* (once per ARM cycle) fire current can flow, independent of firmware.

  - **But why?** FIRE_REQ and FIRE_CMD are different MCU pins: a stuck FIRE_REQ makes no edge, a stuck FIRE_CMD alone leaves the high side off.

    - **But why?** Every gate has a 100 kΩ [[Pull-up resistor|pull-down]] and the MCU-to-ARM inputs are Ioff-tolerant LV-A/LVC parts through 1 kΩ, so an unpowered ARM domain holds both switches off ([[Partial power-down Ioff]]).

## The math
$$HS\_EN = USED \wedge NOT\_EXPIRED \wedge COUNT\_OK \wedge WDOG\_OK$$
$$LS\_GATE = COUNT\_OK \wedge FIRE\_CMD \wedge WDOG\_OK \wedge PRESSED$$
$$I_{fire} \ne 0 \Rightarrow HS\_EN \wedge LS\_GATE \wedge KEY_{ARM} \wedge \neg ABORT$$

## How we used it
[[LC paper design]]; LC1 U9/U10 SN74LV21A, CD74HC4060, 74LVC1G74, [[Window comparator|TLV7031]] (was TLV3201, [[LC1 DEC-017 U8 TLV3201AIDBVR replaced by TLV7031DBVR (SOT-23-5, same|DEC-017]]), TPS3430. Firmware cross-checks every signal and FAULTs on disagreement.

## Sources
- [[TI SN74LV21A datasheet]]
- [[TI SN74LVC1G74 datasheet]]
- [[TI TPS3430 window watchdog datasheet]]
- [[Berk launch controller paper design]]

## Figures
![[anim_sequencer.gif]]
![[lcp_fig_sequencer.svg]]

## Related
- [[Dead bus fire path]]
- [[Fire window one-shot]]
- [[Ripple counter timer]]
- [[Window watchdog]]
- [[Power-on reset]]
- [[Cut set]]
- [[Formal model checking]]
