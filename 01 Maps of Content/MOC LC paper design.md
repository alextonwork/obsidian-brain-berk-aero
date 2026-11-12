---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
boards:
  - "[[LC paper design]]"
---

# MOC LC paper design

> [!tip] Everything that applies to [[LC paper design]]: concepts, parts, calculations and alternatives. Its records are listed in the record MOCs and on the board note itself.

| Note | What it is |
|---|---|
| [[1 uF film timing capacitor]] | The paper design's fire-window capacitor: 1 µF film, ±20 %, with R_W 2.15 MΩ. |
| [[15 A eFuse that never limits]] | Use an eFuse whose [[Current limiting\|current limit]] (about 15 A) sits far above any fire current, so it acts only as a switch and a short-circuit cut-off. |
| [[3S pack for the launch controller]] | Use a three-cell (11.1 V nominal, 12.6 V full) Li-ion pack instead of 2S. |
| [[All-fire and no-fire current]] | The two currents that bound an initiator: **all-fire** is the lowest current that fires 99.9 % (at a stated confidence) within a stated time; **no-fire** is the |
| [[BQ25886]] | TI standalone 2-cell boost charger from 5 V USB, no [[I2C]], TS/NTC input, STAT output. |
| [[Battery sag]] | The drop in battery terminal voltage under load because of the cell's internal resistance: $V = V_{oc} - I R_{int}$, worse when cold. |
| [[Charger interlock]] | On [[LC1]] the ARM rail cannot exist while USB charging power (VBUS) is present: a 2N7002 pulls the ARM LDO's EN low when VBUS is detected (D48). |
| [[Continuity fault current calculation]] | The current that flows through the igniter during a continuity test, and in the worst single fault, compared with no-fire and the strictest maker's test limit. |
| [[Continuity sense]] | LC1's measurement of the igniter loop resistance before firing, using a tiny current that cannot fire it. Source: ARM 3.3 V → R_S 1.0 kΩ → [[Schottky diode\|Schottky]] → FIRE+; ret |
| [[Cut set]] | A set of component faults that together are enough to cause the top event (here: unintended fire current). A **minimal** cut set has no smaller subset that also |
| [[Dead bus fire path]] | The LC1 paper design's thesis: **the fire path is a dead bus except inside one hardware-bounded window that only a continuous human press can open.** "Hardware  |
| [[Dead-man LAUNCH button]] | LAUNCH must be **held** through the hold, the countdown and the fire pulse; releasing it at any time stops the sequence in hardware. This replaced the baseline' |
| [[Energy budget]] | How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing. |
| [[FMEA]] | **Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it. |
| [[Fire current worst case calculation]] | The lowest fire current the launch controller can deliver while still allowed to fire: cold battery, at the abort threshold, highest loop that still reads PRESE |
| [[Fire window calculation]] | How long the hardware fire window stays open after USED sets, including tolerances and leakage. |
| [[Fire window one-shot]] | The analog timer that closes the fire window: when USED sets, it charges a capacitor C_W through R_W; a comparator drops NOT_EXPIRED when C_W passes half the AR |
| [[Formal model checking]] | Exhaustively exploring every reachable state of a model of a system to prove properties hold in all of them, instead of testing a few cases. The LC paper design |
| [[Fuse]] | A deliberately weak conductor that melts open above its rated current for long enough. LC1 F1 is an 8 A Littelfuse NANO2 451/453 in the fire supply. |
| [[Hardware sequencer]] | The ARM-domain logic on the launch controller that decides, without firmware, when fire current may flow. Signals: PRESSED/RELEASED, COUNT_OK, USED, NOT_EXPIRED |
| [[Instrumentation amplifier]] | A precision [[Differential signal\|differential]] amplifier with very high input impedance and [[Common-mode voltage\|common-mode rejection]], whose gain is set by one resistor. LC1 uses a TI INA333 at gain 100 |
| [[Key switch and ABORT]] | The two mechanical controls in series with the fire current. The **key** (NO contact) must be in ARM; **ABORT** (a latching turn-to-release mushroom, ZB5AS844,  |
| [[Launch controller state machine]] | The LC firmware's transition table: POWER_UP, SAFE, ARMED (NOT READY), READY, HOLD, COUNTDOWN, FIRE, LOCKOUT, ABORTED, FAULT. One 1 ms super-loop, no RTOS; stat |
| [[Monte Carlo tolerance analysis]] | Estimating the spread of a circuit's output by simulating it thousands of times with each component value drawn randomly from its tolerance distribution. |
| [[Number ledger]] | The LC paper design's single source of numbers: `analysis/ledger.json`. Every printed number (value, unit, text, source type, equation) comes from it; a release |
| [[Partial power-down Ioff]] | A logic family feature (LV-A, LVC) where an input or output that is unpowered presents high impedance instead of conducting through its ESD diodes. Lets one dom |
| [[Power-on reset]] | A circuit that holds logic in a known state for a moment after power comes up. LC1's POR_N is an RC (100 kΩ, 1 µF) from the ARM rail, holding USED cleared for t |
| [[Range safety codes]] | Hobby and amateur rocketry safety rules that set the operating envelope: NAR Model and High Power safety codes, NFPA 1127, and (for reference) the US range safe |
| [[Relay and MCU launch controller]] | The common hobby design: a microcontroller runs the countdown and closes a relay (or one [[MOSFET]]) that connects the battery to the igniter. |
| [[Ripple counter timer]] | A long, repeatable delay made from an RC oscillator and a binary counter: the counter divides the oscillator by $2^{n}$, so a fast, small-capacitor oscillator m |
| [[Simulated design review]] | The LC paper design's review rounds 1-3 by a **simulated** reviewer (not feedback from Berk Aerospace Systems), plus verifier reports on parts, sources, circuit |
| [[Status lamps]] | LC1's twelve front-panel LEDs in one row, in panel order: POWER, CHG, ARMED, HOT, SAFE, CONT green, CONT red, READY, HOLD, COUNTDOWN, ABORT, FAULT. |
| [[TPS259470L eFuse]] | The paper design's original [[TPS26636\|high-side eFuse]] (TI TPS25947 family, R_ILM 698 Ω, about 4.8 A). |
| [[TPS62177]] | TI 28 V, 0.5 A [[Buck converter\|step-down converter]] with DCS-control and sleep mode, fixed 3.3 V version. |
| [[TPS70933]] | TI 150 mA, 30 V input, ultra-low-Iq [[LDO]], 3.3 V, with enable. |
| [[Window comparator]] | A comparator whose output changes when an input crosses a reference. In LC1 one comparator turns the fire-window capacitor's voltage into the NOT_EXPIRED logic  |
| [[Window watchdog]] | A supervisor that expects a "kick" pulse inside a time **window**: too late *or too early* means the processor is not running correctly, and it asserts reset/fa |
| [[eFuse]] | An "electronic fuse": an integrated high-side MOSFET with a precise, fast **active current limit**, [[Under-voltage lockout\|under-voltage lockout]], enable/shutdown pin and thermal shutd |
| [[eFuse limit dissipation calculation]] | How much power the high-side eFuse burns while it is current-limiting into a low-resistance loop or a short, and whether it survives. |
| [[igniter]] | The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature  |
