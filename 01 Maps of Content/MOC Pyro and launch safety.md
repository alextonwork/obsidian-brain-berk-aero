---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Pyro and launch safety

[[00 Home]] · [[Glossary]]

> [!tip] Igniters, pyro channels, the dead-bus [[LC1|launch controller]] and how it is proven safe.

30 notes.

| Note | What it is |
|---|---|
| [[All-fire and no-fire current]] | The two currents that bound an initiator: **all-fire** is the lowest current that fires 99.9 % (at a stated confidence) within a stated time; **no-fire** is the |
| [[Arming plug]] | A removable connector that physically completes the pyro energy path. Unplugged, the fire circuit has no energy no matter what the electronics do. |
| [[Charger interlock]] | On LC1 the ARM rail cannot exist while USB charging power (VBUS) is present: a 2N7002 pulls the [[TPS70933\|ARM LDO]]'s EN low when VBUS is detected (D48). |
| [[Continuity sense]] | LC1's measurement of the igniter loop resistance before firing, using a tiny current that cannot fire it. Source: ARM 3.3 V → R_S 1.0 kΩ → [[Schottky diode\|Schottky]] → FIRE+; ret |
| [[Cut set]] | A set of component faults that together are enough to cause the top event (here: unintended fire current). A **minimal** cut set has no smaller subset that also |
| [[Dead bus fire path]] | The LC1 [[LC paper design\|paper design]]'s thesis: **the fire path is a dead bus except inside one hardware-bounded window that only a continuous human press can open.** "Hardware  |
| [[Dead-man LAUNCH button]] | LAUNCH must be **held** through the hold, the countdown and the fire pulse; releasing it at any time stops the sequence in hardware. This replaced the baseline' |
| [[Dummy load]] | A power resistor (1 Ω here) wired in place of the igniter for testing, so the fire path can be exercised at full current with nothing energetic connected. |
| [[FMEA]] | **Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it. |
| [[Fire window one-shot]] | The analog timer that closes the fire window: when USED sets, it charges a capacitor C_W through R_W; a comparator drops NOT_EXPIRED when C_W passes half the AR |
| [[Flyback diode]] | A diode across an inductive load (or from a [[Switch node\|switch node]] back to the supply) that gives the inductor's current somewhere to go when the switch opens, clamping th |
| [[Formal model checking]] | Exhaustively exploring every reachable state of a model of a system to prove properties hold in all of them, instead of testing a few cases. The LC paper design |
| [[Hardware sequencer]] | The ARM-domain logic on the launch controller that decides, without firmware, when fire current may flow. Signals: PRESSED/RELEASED, COUNT_OK, USED, NOT_EXPIRED |
| [[Key switch and ABORT]] | The two mechanical controls in series with the fire current. The **key** (NO contact) must be in ARM; **ABORT** (a latching turn-to-release mushroom, ZB5AS844,  |
| [[Launch controller state machine]] | The LC firmware's transition table: POWER_UP, SAFE, ARMED (NOT READY), READY, HOLD, COUNTDOWN, FIRE, LOCKOUT, ABORTED, FAULT. One 1 ms super-loop, no RTOS; stat |
| [[Monte Carlo tolerance analysis]] | Estimating the spread of a circuit's output by simulating it thousands of times with each component value drawn randomly from its tolerance distribution. |
| [[Partial power-down Ioff]] | A logic family feature (LV-A, LVC) where an input or output that is unpowered presents high impedance instead of conducting through its ESD diodes. Lets one dom |
| [[Power-on reset]] | A circuit that holds logic in a known state for a moment after power comes up. LC1's POR_N is an RC (100 kΩ, 1 µF) from the ARM rail, holding USED cleared for t |
| [[Pulse power rating]] | How much power a resistor can take for a **short** pulse, given as a curve of power (or energy) against pulse width. For short pulses the element has no time to |
| [[Pyro channel]] | A switched circuit that delivers a controlled current pulse to an igniter. On [[Board 1]] each of two channels is: armed 13 V pyro rail (PYRO_ARMED_12V) → l |
| [[Pyro current limiting resistor]] | A series resistor in a pyro channel that sets the fire current and limits it if the igniter or wiring is shorted. On Board 1 it is **2× Bourns CRM2512-JW-4R7ELF |
| [[Range safety codes]] | Hobby and amateur rocketry safety rules that set the operating envelope: NAR Model and High Power safety codes, NFPA 1127, and (for reference) the US range safe |
| [[Ripple counter timer]] | A long, repeatable delay made from an RC oscillator and a binary counter: the counter divides the oscillator by $2^{n}$, so a fast, small-capacitor oscillator m |
| [[Separation of measurement and firing]] | The project-wide rule that the system that **measures** ([[Static test measurement box\|static test box]]) never fires anything, and the system that **fires** (Board 1, LC1) shares no conductor |
| [[Shorting plug]] | A plug that shorts the igniter leads together (and often to ground) while the vehicle is handled, so no induced current or static can develop a voltage across t |
| [[Static bleed]] | A high-value resistor (or path) that lets static charge on igniter leads drain away instead of building up a voltage across the initiator. |
| [[TVS diode]] | A **transient voltage suppressor**: a large-area avalanche diode that stays off below its standoff voltage and clamps fast above its breakdown, absorbing surges |
| [[Window comparator]] | A comparator whose output changes when an input crosses a reference. In LC1 one comparator turns the fire-window capacitor's voltage into the NOT_EXPIRED logic  |
| [[Window watchdog]] | A supervisor that expects a "kick" pulse inside a time **window**: too late *or too early* means the processor is not running correctly, and it asserts reset/fa |
| [[igniter]] | The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature  |
