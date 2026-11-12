from core import C
F = '20 Concepts/Pyro and launch safety'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('igniter', F, r'''
The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature and it flashes, lighting the motor. Its two key ratings are the **all-fire current** (always fires) and the **no-fire current** (never fires, however long applied).''',
how=[r'''Current through the bridgewire's resistance (about 0.65-2.0 Ω assumed for LC1) dissipates $I^2R$ as heat.''',
     r'''Below the no-fire current (0.10 A assumed) the wire reaches a steady temperature below ignition: heat in equals heat lost. Above the all-fire current (2.0 A assumed) it heats past ignition in milliseconds.''',
     r'''It needs an energy of about 15 mJ (assumed) delivered faster than it can leak away, so a 4.3 A current into the lowest loop ignites in about 1.3 ms.'''],
why=[r'''Every pyro design number hangs off these two ratings: fire current must be safely above all-fire, and every test or fault current safely below no-fire (and below the maker's maximum test current, 10 mA for the strictest maker).''',
     r'''They vary between makers and are often not published, so LC1 marks them "assumed" in the ledger and lists them as things to confirm for the actual initiator (MJG Firewire ratings are a reference).''',
     r'''Margins are computed against them in [[Fire current worst case calculation]] (2.18 A worst case, 9 % over all-fire) and [[Continuity sense]] (8.7 mA worst fault, 87 % of the strict 10 mA test limit).'''],
math=r'''Ignition time with constant current: $t_{ign} \approx \frac{E_{ign}}{I^2 R}$. LC1: $\frac{15\,\text{mJ}}{4.26^2 \times 0.65} \approx 1.3$ ms.
Margins: fire current $\ge I_{allfire}$, test and fault currents $\le I_{nofire}$ and $\le I_{test,max}$.''',
used=r'''- **LC1:** all-fire 2.0 A, no-fire 0.10 A, strictest max test 10 mA, 6 m of leads each way. Igniter pair twisted, own gland ([[LC1 DEC-014|DEC-014]]).
- **Board 1:** pyro channels drive e-matches at about 3.8 A; firmware max 50 ms. Until an independent review of pyro failure behaviour, tests use 1 Ω dummy loads only.''',
fails='Too little current → no ignition (dud). Too much test current or a fault current above no-fire → unintended ignition. Lead resistance in cold weather eats the margin.',
sources=['MJG Firewire initiator ratings', 'NASA LaRC pyro firing circuit design', 'NFPA 1127 Code for High Power Rocketry'],
see=['All-fire and no-fire current', 'Pyro channel', 'Continuity sense', 'Fire current worst case calculation', 'Dummy load'],
tags=['pyro', 'safety'], aliases=['igniters', 'initiator', 'e-match', 'e-matches', 'ematch'], boards=[B1, LC, LP])

C('All-fire and no-fire current', F, r'''The two currents that bound an initiator: **all-fire** is the lowest current that fires 99.9 % (at a stated confidence) within a stated time; **no-fire** is the highest current it can carry indefinitely without firing.''',
how=['Makers test lots of initiators at stepped currents (Bruceton or similar up-down tests).', 'Statistics give the 0.1 % and 99.9 % points.', 'The designer then keeps fire current above all-fire with margin, and every other current below no-fire with margin.'],
why=['They turn "does it fire?" into a margin you can calculate.', 'They decide the continuity test current and the sense resistor size.', 'They are why LC1 raised R_S/R_R from 680 Ω to 1.0 kΩ: the worst single-fault current fell from about 12 mA to 8.7 mA, under the strictest 10 mA test limit (D15).'],
math=r'''$$\frac{I_{fire,worst}}{I_{allfire}} = \frac{2.18}{2.0} = 1.09\ (9\%),\qquad \frac{I_{test,max}}{I_{nofire}} = \frac{1.60\,\text{mA}}{100\,\text{mA}} = 1.6\%$$''',
see=['igniter', 'Continuity sense', 'Fire current worst case calculation'], tags=['pyro', 'safety', 'math'], aliases=['all-fire', 'no-fire', 'all-fire current', 'no-fire current'], boards=[LC, LP])

C('Pyro channel', F, r'''A switched circuit that delivers a controlled current pulse to an [[igniter]]. On [[Board 1]] each of two channels is: armed 13 V pyro rail (PYRO_ARMED_12V) → limiter resistor → e-match → low-side MOSFET (AO3400A) → ground, with a flyback Schottky and a supply TVS.''',
how=[r'''Arming: the XT30 arm plug connects the pyro pack to the pyro rail; without it there is no energy on the channel at all ([[Arming plug]]).''',
     r'''Firing: the Teensy drives the AO3400A gate (Rds(on) 48 mΩ max at 2.5 V gate). Current is set by $I = V/(R_{lim} + R_{match} + R_{wiring})$, about 3.8 A with the 2.35 Ω limiter.''',
     r'''When the match burns open, lead inductance kicks the drain; the Schottky (D3/D4, anode at PYRO_x_LO, cathode at the rail) catches it, because the AO3400A has no avalanche rating. Firmware limits fire time to 50 ms.'''],
why=[r'''A VTVL vehicle needs pyro for recovery or staging, commanded by the flight computer.''',
     r'''The limiter caps current so a shorted match can't pull the pack's full short-circuit current ([[Pyro current limiting resistor]]).''',
     r'''The audit found the limiters 7 mm from the baro and 10.6 mm from the mag (FND-005), no real limiter part (FND-006) and thin low-side copper with no Schottkys (FND-009); all fixed in rev B. Pyro/recovery is still a hazardous function whose failure behaviour needs an independent review (FND-016).'''],
math=r'''$$I = \frac{V_{pyro}}{R_{lim} + R_{match} + R_{w}} \approx \frac{13}{2.35 + 1.0} \approx 3.8\ \text{A},\qquad P_{lim} = I^2 R_{lim} \approx 34\ \text{W},\qquad E = P\,t = 34 \times 0.05 = 1.7\ \text{J}$$''',
used='Board 1 pyro block x 35-68, y 70-97; return through In1 under the block only, ≥28 mm from IMU/baro/mag. XT30 pads for 16 AWG. NPTH wire-relief holes (FND-024).',
fails=r'''- Limiter too small for the pulse → it fuses open, or worse, fails short.
- No flyback path → drain overvoltage on a FET with no avalanche rating.
- Pyro return through the sensor area → mag/baro glitches, ground bounce.''',
alts=['Relay and MCU launch controller'],
sources=['Bourns CRM2512 datasheet', 'AOS AO3400A datasheet', 'NASA LaRC pyro firing circuit design'],
see=['Pyro current limiting resistor', 'Flyback diode', 'TVS diode', 'Arming plug', 'Dummy load', 'Biot-Savart law', 'MOSFET'],
tags=['pyro', 'power'], aliases=['pyro channels', 'pyro', 'pyro FET', 'pyro FETs', 'PYRO_ARMED_12V', 'pyro block'], boards=[B1])

C('Pyro current limiting resistor', F, r'''A series resistor in a pyro channel that sets the fire current and limits it if the igniter or wiring is shorted. On Board 1 it is **2× Bourns CRM2512-JW-4R7ELF in parallel per channel (2.35 Ω)**.''',
how=[r'''It turns the pyro pack's low impedance into a defined current source: $I \approx V/R$.''',
     r'''During the pulse it absorbs most of the energy, $I^2 R t$, far more than its steady 2 W rating, so what matters is its **pulse rating curve** (power vs pulse width).''',
     r'''Two parts in parallel split the power: each takes 16.8 W for the pulse, about 2.3× margin against the CRM2512 curve at 50 ms.'''],
why=[r'''A single 2.2 Ω part at 34 W for 50 ms has about 12 % margin on the CRM2512 curve (about 39 W at 50 ms read off the log scale) and fails outright as a CRCW-HP ([[B1 DEC-001|DEC-001]]).''',
     r'''The alternative was one part and a 20 ms firmware limit (about 63 W allowed, 1.8× margin), but that relies on firmware and on the e-match firing in 20 ms.''',
     r'''Its heat (34-38 W while firing) is why it had to move out of the sensor area ([[B1 FND-005|FND-005]]).'''],
math=r'''$$P = \frac{V^2 R}{(R+R_m)^2}\ \text{per channel},\qquad P_{each} = P/2$$ With 13 V, $R=2.35$ Ω, $R_m \approx 1$ Ω: $I = 3.88$ A, $P = 35.4$ W, $P_{each} = 17.7$ W (the audit used 16.8 W). See [[Pulse power rating]].''',
used='Board 1 DEC-001 (PYRO-002, PYRO-003). Stock on Digi-Key not readable (JavaScript); check when ordering.',
sources=['Bourns CRM2512 datasheet'],
see=['Pyro channel', 'Pulse power rating', 'Derating'], tags=['pyro', 'component'], aliases=['R_PYRO', 'pyro limiter', 'limiter resistor', 'CRM2512', 'CRM2512-JW-4R7ELF', 'pyro limiter resistor'], kind='concept', boards=[B1])

C('Pulse power rating', F, r'''How much power a resistor can take for a **short** pulse, given as a curve of power (or energy) against pulse width. For short pulses the element has no time to heat the substrate, so it can take many times its steady rating, but only up to the point where the thin film itself overheats.''',
how=['For very short pulses the limit is energy into the resistive element\'s own heat capacity (adiabatic).', 'For long pulses it approaches the steady power rating (heat flowing out through the terminals).', 'In between the curve is roughly a straight line on log-log axes.'],
why=['A pyro pulse is 10-1000 ms at tens of watts: firmly in the pulse regime.', 'Reading the curve wrongly by a factor of two decides whether a part survives.', 'Board 1\'s single 2.2 Ω choice failed this check; the parallel pair passes with 2.3× margin.'],
math=r'''CRM2512 (≥1 Ω) read from the datasheet curve: about 90 W at 10 ms, 27 W at 100 ms, 39 W at 50 ms. Log-log interpolation: $P(t) = P_1 (t/t_1)^{\log(P_2/P_1)/\log(t_2/t_1)}$, exponent $= \log(27/90)/\log(10) = -0.52$, so $P(50) = 90 \times 5^{-0.52} \approx 39$ W.''',
see=['Pyro current limiting resistor', 'Derating'], tags=['component', 'math'], aliases=['pulse rating', 'pulse curve', 'pulse withstanding'], boards=[B1])

C('Flyback diode', F, r'''A diode across an inductive load (or from a switch node back to the supply) that gives the inductor's current somewhere to go when the switch opens, clamping the voltage spike.''',
how=['Current in an inductance cannot stop instantly: $V = L\\,di/dt$.', 'When the FET opens (or the match burns open), the drain flies up until something conducts.', 'The Schottky from PYRO_x_LO to the rail conducts first and clamps the drain at rail + about 0.4 V.'],
why=['The AO3400A has no avalanche rating, so it must never be driven into breakdown.', 'Metres of match leads are an inductance of several µH.', 'The TVS (D1) only protects the supply rail, not the drain.'],
math=r'''Lead inductance $\approx 1\,\mu$H/m for a loose pair. At 4 A interrupted in 1 µs: $V = L\,di/dt = 2\,\mu\text{H}\times 4\,\text{A}/1\,\mu\text{s} = 8$ V above the rail, and much more for faster interruption.''',
used='Board 1 D3/D4 (SS14-class, SMA) added in rev B ([[B1 FND-009|FND-009]]).',
see=['Pyro channel', 'Schottky diode', 'TVS diode', 'MOSFET'], tags=['protection'], aliases=['flyback Schottky', 'freewheel diode', 'catch diode'], boards=[B1])

C('TVS diode', F, r'''A **transient voltage suppressor**: a large-area avalanche diode that stays off below its standoff voltage and clamps fast above its breakdown, absorbing surges.''',
how=['Below standoff it leaks only µA.', 'Above breakdown it conducts hard, holding the line near its clamp voltage.', 'Bidirectional (CA) parts clamp either polarity.'],
why=['Pack hot-plugging, lead inductance and ESD can spike a rail beyond IC ratings.', 'LC1 SMBJ10CA: standoff 10 V above the 8.4 V pack (19 % margin), clamp 17 V below the eFuse\'s 28 V abs max.', 'Board 1 D1 protects the 13 V pyro rail.'],
math=r'''Standoff margin $= (10 - 8.4)/8.4 = 19\%$. Clamp margin to eFuse abs max: $28/17 = 1.6\times$.''',
used='LC1 D3 SMBJ10CA; Board 1 D1 on the pyro rail.',
see=['Flyback diode', 'eFuse'], tags=['protection'], aliases=['TVS', 'SMBJ10CA', 'transient suppressor'], boards=[B1, LC])

C('Arming plug', F, r'''A removable connector that physically completes the pyro energy path. Unplugged, the fire circuit has no energy no matter what the electronics do.''',
how=['The pyro pack connects to the board through an XT30.', 'A second XT30 "arm" pigtail plugs in from outside the case on Board 1.', 'Until it is inserted, the pyro rail is dead ([[Dead bus fire path]]).'],
why=['Mechanical interlocks do not depend on firmware or on a transistor staying off.', 'Range codes (NAR, NFPA 1127) expect the igniter to be safe until the operator arms at the pad.', 'Making it reachable from outside the case means arming happens last, with the lid shut.'],
used='Board 1 XT30 arm pigtail; LC1 uses a key switch and ABORT in series instead ([[Key switch and ABORT]]).',
sources=['NFPA 1127 Code for High Power Rocketry', 'NAR safety codes'],
see=['Pyro channel', 'Dead bus fire path', 'Key switch and ABORT', 'Shorting plug'], tags=['safety', 'pyro'], aliases=['arm plug', 'XT30 arm plug', 'XT30'], boards=[B1])

C('Shorting plug', F, r'''A plug that shorts the igniter leads together (and often to ground) while the vehicle is handled, so no induced current or static can develop a voltage across the bridgewire.''',
how=['Leads are shorted at the pad until arming.', 'A short across the bridgewire means any induced current goes around it, not through it.', 'It is removed as a deliberate last step.'],
why=['RF, static and induced currents are the main unintended-ignition mechanisms in handling.', 'It complements an arming plug, which removes energy but leaves the leads floating.', 'The LC1 paper design keeps igniter leads twisted (less induced pickup) and relies on the key and ABORT for energy removal.'],
used='Recommended field practice; not a board part.',
sources=['NASA LaRC pyro firing circuit design', 'NFPA 1127 Code for High Power Rocketry'],
see=['Arming plug', 'Static bleed', 'igniter'], tags=['safety', 'pyro'], aliases=['shunt plug'], boards=[LC, B1])

C('Static bleed', F, r'''A high-value resistor (or path) that lets static charge on igniter leads drain away instead of building up a voltage across the initiator.''',
how=['Static on long leads can reach kilovolts.', 'A bleed resistor to ground discharges it slowly and harmlessly.', 'On LC1 the sense network (1 kΩ R_S/R_R, 100k/33k dividers, 100 kΩ INA inputs) already gives FIRE± a DC path to ground.'],
why=['ESD across the bridgewire, or bridgewire-to-case, can ignite some initiators.', 'A bleed makes the leads sit at a defined potential.', 'It must be high enough that it is not a fire path itself; its current is part of the fault-current budget.'],
see=['Shorting plug', 'Continuity sense', 'TVS diode'], tags=['safety'], aliases=['bleed resistor', 'ESD bleed'], boards=[LC])

C('Dummy load', F, r'''A power resistor (1 Ω here) wired in place of the igniter for testing, so the fire path can be exercised at full current with nothing energetic connected.''',
how=['Wire a 1 Ω power resistor to the pyro terminals.', 'Fire as normal; scope the current (voltage across the resistor) and log sensors.', 'Check timing, current and side effects (mag glitch about 15 µT, no reset on the box).'],
why=['Until an independent reviewer checks the pyro failure behaviour, Board 1 pyro testing stays on 1 Ω dummy loads.', 'LC1 test plan TP15 states which tests use a non-energetic simulated load.', 'It turns safety claims into measurements with no risk.'],
used='Board 1 bring-up; combined box/Board 1 test list item 5 (pyro dry fire, no spike on box channels).',
see=['Pyro channel', 'Bring-up procedure', 'igniter', 'FNIRSI 2C53T scope'], tags=['test', 'safety'], aliases=['1 Ω dummy load', 'dummy loads', 'simulated load'], boards=[B1, LC])

C('Dead bus fire path', F, r'''The LC1 paper design's thesis: **the fire path is a dead bus except inside one hardware-bounded window that only a continuous human press can open.** "Hardware owns energy and time; firmware owns information."''',
how=[r'''Energy: the key's NO contact and ABORT's NC contact are in series with the fire current, ahead of the eFuse, so key out or ABORT pressed removes energy mechanically ([[Key switch and ABORT]]).''',
     r'''Time: the high-side eFuse is enabled only by HS_EN = USED ∧ NOT_EXPIRED ∧ COUNT_OK ∧ WDOG_OK and the low-side FET only by LS_GATE = COUNT_OK ∧ FIRE_CMD ∧ WDOG_OK ∧ PRESSED, all hardware ([[Hardware sequencer]]).''',
     r'''Information: firmware runs the countdown, display, lamps and checks, but its outputs (FIRE_REQ edge, FIRE_CMD level) are only two of the inputs to the AND gates; it cannot open the window alone.'''],
why=[r'''A firmware bug is the most likely failure in a hobby launch controller; the design makes a bug unable to fire without a human pressing LAUNCH for at least 8.3 s.''',
     r'''Two independent switches (high side and low side) mean one shorted transistor is not enough to fire ([[Cut set]]).''',
     r'''It was proved, not just argued: the [[Formal model checking]] found no first-order cut set.'''],
used='LC paper design (frozen Berk submission) and LC1 PCB.',
alts=['Relay and MCU launch controller'],
sources=['Berk launch controller paper design', 'NASA LaRC pyro firing circuit design', 'AFSPCMAN 91-710 Vol 3 range safety'],
see=['Hardware sequencer', 'Key switch and ABORT', 'Fire window one-shot', 'Dead-man LAUNCH button', 'Cut set', 'Separation of measurement and firing'],
tags=['safety', 'architecture'], aliases=['dead bus', 'hardware owns energy and time', 'fire path'], boards=[LC, LP])

C('Hardware sequencer', F, r'''The ARM-domain logic on the launch controller that decides, without firmware, when fire current may flow. Signals: PRESSED/RELEASED, COUNT_OK, USED, NOT_EXPIRED, POR_N, WDOG_OK, combined in two separate SN74LV21A 4-input AND packages into HS_EN and LS_GATE.''',
how=[r'''**COUNT_OK** (CD74HC4060): an RC oscillator and 14-stage counter held in reset by RELEASED. After 8192 cycles of continuous press (nominal 10.4 s, 8.3-12.5 s) Q14 rises and a diode from Q14 to the oscillator node stops the count, latching COUNT_OK until release ([[Ripple counter timer]]).''',
     r'''**USED** (74LVC1G74 D flip-flop): D = COUNT_OK, CLK = FIRE_REQ rising edge, CLR = POR_N. It sets once per ARM power cycle. **NOT_EXPIRED** (comparator on an RC): high until about 1.5 s after USED sets, then low until ARM power cycles ([[Fire window one-shot]]).''',
     r'''**HS_EN** = USED ∧ NOT_EXPIRED ∧ COUNT_OK ∧ WDOG_OK drives the eFuse; **LS_GATE** = COUNT_OK ∧ FIRE_CMD ∧ WDOG_OK ∧ PRESSED drives the low-side FET. They are in separate packages (D45) so one package fault cannot set both.'''],
why=[r'''It bounds *when* (not before 8.3 s of press), *how long* (at most 1.8 s) and *how often* (once per ARM cycle) fire current can flow, independent of firmware.''',
     r'''FIRE_REQ and FIRE_CMD are different MCU pins: a stuck FIRE_REQ makes no edge, a stuck FIRE_CMD alone leaves the high side off.''',
     r'''Every gate has a 100 kΩ pull-down and the MCU-to-ARM inputs are Ioff-tolerant LV-A/LVC parts through 1 kΩ, so an unpowered ARM domain holds both switches off ([[Partial power-down Ioff]]).'''],
math=r'''$$HS\_EN = USED \wedge NOT\_EXPIRED \wedge COUNT\_OK \wedge WDOG\_OK$$
$$LS\_GATE = COUNT\_OK \wedge FIRE\_CMD \wedge WDOG\_OK \wedge PRESSED$$
$$I_{fire} \ne 0 \Rightarrow HS\_EN \wedge LS\_GATE \wedge KEY_{ARM} \wedge \neg ABORT$$''',
used='LC paper design; LC1 U9/U10 SN74LV21A, CD74HC4060, 74LVC1G74, TLV7031 (was TLV3201, [[LC1 DEC-017|DEC-017]]), TPS3430. Firmware cross-checks every signal and FAULTs on disagreement.',
sources=['TI SN74LV21A datasheet', 'TI SN74LVC1G74 datasheet', 'TI TPS3430 window watchdog datasheet', 'Berk launch controller paper design'],
see=['Dead bus fire path', 'Fire window one-shot', 'Ripple counter timer', 'Window watchdog', 'Power-on reset', 'Cut set', 'Formal model checking'],
tags=['safety', 'logic'], aliases=['sequencer', 'HS_EN', 'LS_GATE', 'COUNT_OK', 'USED flip-flop', 'USED', 'NOT_EXPIRED'], boards=[LC, LP])

C('Ripple counter timer', F, r'''A long, repeatable delay made from an RC oscillator and a binary counter: the counter divides the oscillator by $2^{n}$, so a fast, small-capacitor oscillator makes a seconds-long time. LC1 uses a CD74HC4060 (14 stages), taking Q14 (÷8192 to first rise).''',
how=[r'''The 4060's internal inverters plus external $R_t$, $C_t$ form an oscillator with $f \approx 1/(k R_t C_t)$, $k \approx 2.2$.''',
     r'''Each stage halves the frequency; Q14 first rises after $2^{13} = 8192$ cycles.''',
     r'''MR (master reset) is tied to RELEASED, so any release resets the count to zero instantly; a diode from Q14 to the oscillator node stops the oscillator once Q14 is high, latching it (D50).'''],
why=[r'''A pure RC delay of 10 s needs a huge capacitor and a high-impedance node that leakage would ruin; a counter needs only 10 nF.''',
     r'''The time is set by a ratio of cycles, so it tolerates threshold drift better than a single comparator.''',
     r'''Without the latch, Q14 would fall again after $2 \times T_{count}$ (16.6 s minimum), which would drop COUNT_OK mid-sequence.'''],
math=r'''$$T_{count} = \frac{2^{13}}{f} = 8192\,k\,R_t C_t = 8192 \times 2.2 \times 57.6\,\text{k}\Omega \times 10\,\text{nF} \approx 10.4\ \text{s}$$
With the ±20 % design allowance: 8.3 to 12.5 s. Monte Carlo (10 000 runs, tolerances only): 9.09-11.74 s ([[Monte Carlo tolerance analysis]]).''',
used='LC paper design COUNT_OK; LC1 same.',
see=['Hardware sequencer', 'Monte Carlo tolerance analysis', 'Dead-man LAUNCH button'], tags=['logic', 'timing', 'math'], aliases=['CD74HC4060', '74HC4060', '4060 counter', 'Q14'], boards=[LC, LP])

C('Fire window one-shot', F, r'''The analog timer that closes the fire window: when USED sets, it charges a capacitor C_W through R_W; a comparator drops NOT_EXPIRED when C_W passes half the ARM rail. The window can open only once per ARM power cycle.''',
how=[r'''USED going high drives R_W into C_W; $V_C = V_{ARM}(1-e^{-t/RC})$.''',
     r'''A comparator (TLV3201 in the paper, TLV7031 on LC1) compares $V_C$ with $V_{ref} = V_{ARM}/2$; NOT_EXPIRED is high while $V_C < V_{ref}$.''',
     r'''It crosses at $t = RC\ln 2$. When ARM falls a diode (BAS116 on LC1, 5 nA leakage) dumps C_W into the rail so the next ARM cycle starts from zero.'''],
why=[r'''It bounds how long fire current can flow even if firmware never ends the pulse: firmware fires for 1.0 s; the window lasts 1.2-1.8 s (paper) and closes well before the 2.0 s POWER_UP re-check (D35).''',
     r'''Using a ratio ($V_{ARM}/2$) of the same rail that charges the cap makes the time independent of the rail voltage.''',
     r'''LC1 changed the 1 µF ±20 % film cap (out of stock) to 220 nF C0G 5 % with R_W 9.76 MΩ; the 4.5× higher resistance makes leakage matter, hence the 5 nA diode and pA-bias comparator ([[LC1 DEC-018|DEC-018]]).'''],
math=r'''$$V_C(t) = V_{ARM}\left(1-e^{-t/R_W C_W}\right),\qquad V_C = \tfrac12 V_{ARM} \Rightarrow t_{win} = R_W C_W \ln 2$$
Paper: $2.15\,\text{M}\Omega \times 1\,\mu\text{F} \times 0.693 = 1.49$ s. LC1: $9.76\,\text{M}\Omega\times 220\,\text{nF}\times0.693 = 1.49$ s; worst case 1.37-1.73 s with 1 % divider, 5 mV offset and 15 nA leakage. See [[Fire window calculation]].''',
used='LC paper design D4/D30/D35; LC1 C28/R59/D10/U8.',
sources=['TI TLV3201 datasheet', 'TI TLV7031 datasheet', 'KEMET C0G MLCC catalog', 'Diodes BAS116 datasheet'],
see=['Hardware sequencer', 'Window comparator', 'Fire window calculation', 'C0G dielectric', 'Monte Carlo tolerance analysis'],
tags=['safety', 'timing', 'math'], aliases=['fire window', 'window one-shot', 'C_W', 'T_win'], boards=[LC, LP])

C('Window comparator', F, r'''A comparator whose output changes when an input crosses a reference. In LC1 one comparator turns the fire-window capacitor's voltage into the NOT_EXPIRED logic level.''',
how=['Two inputs, one output; output high when IN+ > IN−.', 'IN− = capacitor voltage, IN+ = ARM/2 from a divider.', 'Push-pull output (TLV7031) needs no pull-up; input bias must be tiny (pA) so it does not load the 9.76 MΩ timing node.'],
why=['A logic gate threshold drifts with supply and temperature; a comparator against a ratio is precise.', 'Input bias current flows through R_W and would shift the time.', 'A "stuck high" comparator is one of the modelled faults (WINDOW_STUCK_HIGH).'],
math=r'''Timing error from bias current $I_b$: equivalent voltage $I_b R_W$. At 15 nA total leakage and 9.76 MΩ: 146 mV against a 1.65 V threshold, about 9 % (included in the 1.37-1.73 s worst case).''',
see=['Fire window one-shot', 'Voltage divider'], tags=['analog'], aliases=['comparator', 'TLV7031', 'TLV3201'], boards=[LC, LP])

C('Window watchdog', F, r'''A supervisor that expects a "kick" pulse inside a time **window**: too late *or too early* means the processor is not running correctly, and it asserts reset/fault. LC1 uses a TI TPS3430 (WDOG_OK open-drain on MAIN).''',
how=['Firmware kicks every 50 ms, only after a full checked pass of the 1 ms super-loop.', 'The TPS3430 flags a kick earlier than its lower bound (11.0 ms max) or later than its upper bound (72.9 ms min); target window 20-80 ms.', 'WDOG_OK feeds both HS_EN and LS_GATE, and also resets the MCU; the MCU\'s own IWDG (100 ms) is a second layer.'],
why=['An ordinary watchdog only catches a hung MCU; a window watchdog also catches a runaway loop that kicks too fast.', 'Putting WDOG_OK into the fire AND gates means a confused MCU can\'t hold the fire path open.', 'At power-up, firmware tests the watchdog: a backup-register flag marks an expected reset; a watchdog reset without it is a hard fault (D49).'],
sources=['TI TPS3430 window watchdog datasheet'],
see=['Hardware sequencer', 'Launch controller state machine'], tags=['safety', 'firmware'], aliases=['watchdog', 'TPS3430', 'WDOG_OK', 'IWDG'], boards=[LC, LP])

C('Power-on reset', F, r'''A circuit that holds logic in a known state for a moment after power comes up. LC1's POR_N is an RC (100 kΩ, 1 µF) from the ARM rail, holding USED cleared for the first ~100 ms of each ARM power-up, with a diode to discharge it when the rail falls.''',
how=['The cap starts at 0 V when ARM appears, so POR_N is low (clear active).', 'It charges through 100 kΩ ($\\tau = 0.1$ s) and releases the clear.', 'The diode empties it when ARM falls so the next arming starts fresh.'],
why=['A flip-flop powers up in a random state; USED must start cleared.', 'A slow edge on an asynchronous clear is harmless: it can only clear, never set.', 'This is what makes "one window per ARM power cycle" true.'],
math=r'''$\tau = RC = 100\,\text{k}\Omega\times1\,\mu\text{F} = 0.1$ s.''',
see=['Hardware sequencer', 'Fire window one-shot'], tags=['logic'], aliases=['POR', 'POR_N'], boards=[LC, LP])

C('Partial power-down Ioff', F, r'''A logic family feature (LV-A, LVC) where an input or output that is unpowered presents high impedance instead of conducting through its ESD diodes. Lets one domain stay off while a powered domain drives its inputs.''',
how=['Normal CMOS inputs have a diode to VCC; drive an unpowered chip and you power it through that diode.', 'Ioff parts block that path.', 'LC1 feeds MCU outputs (powered from MAIN) into ARM-domain logic through 1 kΩ to Ioff inputs.'],
why=['If the MCU could back-power the ARM domain through an input, the ARM logic would come alive without the key, ABORT or LDO.', 'That would break the "ARM exists only when key in ARM, ABORT released, no charger" guarantee.', '1 kΩ also limits current if something does conduct.'],
see=['Hardware sequencer', 'Charger interlock'], tags=['logic', 'safety'], aliases=['Ioff', 'back-powering', 'partial power down'], boards=[LC, LP])

C('Dead-man LAUNCH button', F, r'''LAUNCH must be **held** through the hold, the countdown and the fire pulse; releasing it at any time stops the sequence in hardware. This replaced the baseline's HOLD_DONE timer and LATCH flip-flop.''',
how=['LAUNCH contact A is SPDT: common = ARM 3.3 V, NO → PRESSED, NC → RELEASED, each with a 100 kΩ pull-down.', 'RELEASED resets the 4060 counter at once, dropping COUNT_OK; PRESSED is an input to LS_GATE.', 'Contact B goes to firmware; A and B must agree or it is a FAULT.'],
why=['The operator\'s hand is the most reliable abort.', 'It removed two timing elements and the ABORT_REQ line from the design.', 'Firmware: hold 3.0 s, then 10.0 s countdown (fire command at 13.0 s after press); hardware floor 8.3 s, so a firmware error with LAUNCH held could at most fire 4.7 s early.'],
math=r'''Early-fire gap $= t_{fw} - T_{count,min} = 13.0 - 8.3 = 4.7$ s. Firmware margin after the latest COUNT_OK: $13.0 - 12.5 = 0.5$ s.''',
see=['Hardware sequencer', 'Ripple counter timer', 'Launch controller state machine', 'Key switch and ABORT'], tags=['safety', 'ui'], aliases=['dead-man', 'LAUNCH button', 'LAUNCH', 'dead man switch'], boards=[LC, LP])

C('Key switch and ABORT', F, r'''The two mechanical controls in series with the fire current. The **key** (NO contact) must be in ARM; **ABORT** (a latching turn-to-release mushroom, ZB5AS844, NC contact) must be released. The node after them, VINT, also feeds the ARM LDO.''',
how=[r'''POWER → F1 8 A fuse → KEY (NO) → KEY_SENSE tap → ABORT (NC) → VINT → eFuse and ARM LDO.''',
     r'''Arming procedure (D47): latch ABORT, turn the key to ARM (firmware sees key in ARM, ABORT NO closed, no ARM rail), then twist ABORT out (ARM rail appears). This proves ABORT works at every arming.''',
     r'''Pressing ABORT opens the fire path and kills the ARM rail with the same contact. Key NO and NC contacts are both read; disagreement is FAULT (D36).'''],
why=[r'''Mechanical contacts are independent of every electronic failure.''',
     r'''One action (key out or ABORT) removes both the energy and the logic that could close the switches.''',
     r'''The formal model found a key contact welding *after* boot was a first-order cut set; the NC block has positive opening and does not share the weld, so reading both contacts closes it.'''],
math=r'''Contact rating 10 A vs 5.3 A max limited current: $10/5.3 = 1.9\times$ margin.''',
used='LC1 J5 KEY NO, J6 ABORT NC (screw terminals), J10 KEY NC / ABORT NO (sense).',
sources=['Berk launch controller paper design', 'NAR safety codes'],
fails=r'''The 2026-11-12 independent review found that all fire current ran through 9.6 mm of 0.2 mm KEY_SENSE track between the key and ABORT terminals ([[LC1 FND-025]], R-01). DRC could not see it because a netclass width is only a preference. Fix [[LC1 DEC-025]]: J5.2 to J6.1 is one 1.5 mm track (about 3.6 mOhm), and a custom DRC rule now enforces 0.6 mm minimum on fire nets. Other review fixes in the same round: a Schottky from FIRE_P to GND ([[LC1 DEC-026]]), Kelvin shunt sense ([[LC1 DEC-027]]) and the window resistor moved next to U8 ([[LC1 DEC-028]]). Still open: the eFuse limits for 129-202 ms then latches, which may not light a slow igniter ([[LC1 FND-030]], decided with UNK-001).''',
see=['Dead bus fire path', 'Arming plug', 'Charger interlock', 'Launch controller state machine', 'Cut set'], tags=['safety'], aliases=['key switch', 'ABORT', 'ABORT button', 'key', 'VINT', 'ZB5AS844'], boards=[LC, LP])

C('Charger interlock', F, r'''On LC1 the ARM rail cannot exist while USB charging power (VBUS) is present: a 2N7002 pulls the ARM LDO's EN low when VBUS is detected (D48).''',
how=['ARM LDO EN is pulled up from MAIN 3.3 V.', 'VBUS present turns on the 2N7002, which pulls EN low.', 'Firmware also sees it: any armed state goes to ABORTED with "CHARGING".'],
why=['A charger adds a second energy source and a ground connection to a laptop or wall supply.', 'Arming while plugged in would mean the operator is standing at the controller, cable attached, during a fire.', 'It is enforced in hardware so a firmware bug cannot arm while charging.'],
used='LC1 Q-series 2N7002, TPS70933 EN; paper D48.',
sources=['TI TPS709 LDO datasheet', 'TI BQ25886 datasheet'],
see=['Key switch and ABORT', 'Hardware sequencer', 'BQ25886', 'TPS70933'], tags=['safety', 'power'], aliases=['charger lockout', 'VBUS interlock'], boards=[LC, LP])

C('Continuity sense', F, r'''LC1's measurement of the igniter loop resistance before firing, using a tiny current that cannot fire it. Source: ARM 3.3 V → R_S 1.0 kΩ → Schottky → FIRE+; return: FIRE− → R_R 1.0 kΩ → GND. INA333 (gain 100) reads FIRE+ − FIRE−.''',
how=[r'''The loop current is **measured**, not assumed: $I = V(FIRE^-)/R_R$. Resistance is $R = V_{diff}/I$, which removes the diode drop and rail tolerance.''',
     r'''Every 100 ms the reading is classified: ABSENT (open), PRESENT (0.6-2.6 Ω, drift < 10 %/s; needs 10 agreeing readings), INDETERMINATE (short, high resistance or intermittent), or FAULT (FIRE+ > 4 V outside the window: high-side short; FIRE− < 0.2 V with FIRE+ < 0.2 V: low-side short).''',
     r'''READY needs PRESENT stable for 1 s; continuity lost for 200 ms aborts HOLD/COUNTDOWN. Checks are suspended in FIRE (D56).'''],
why=[r'''Firing into an open circuit wastes an attempt; into a short means the leads are damaged or touching.''',
     r'''The upper band edge was lowered from 3.0 to 2.6 Ω so the cold, low-battery worst case still exceeds all-fire.''',
     r'''The test current (1.60 mA max) is 1.6 % of no-fire and 16 % of the strictest maker's 10 mA test limit; the worst single fault (eFuse shorted) gives 8.7 mA, still under 10 mA.'''],
math=r'''$$I_{test} = \frac{V_s - V_f}{R_S + R_R + R_{loop}} \approx \frac{3.3-0.2}{2000+1.3} \approx 1.5\ \text{mA}$$
Signal: $1.5\,\text{mA}\times1.3\,\Omega = 1.9$ mV → ×100 = 195 mV; ADC LSB 0.81 mV → 5.4 mΩ resolution. Measurement error bound 68 mΩ.''',
used='LC paper D15, D26; LC1 same. The loop value is also sent in the FIRE event (loop_mohm).',
sources=['TI INA333 datasheet', 'Berk launch controller paper design', 'MJG Firewire initiator ratings'],
see=['Instrumentation amplifier', 'igniter', 'All-fire and no-fire current', 'Launch controller state machine', 'Continuity fault current calculation'],
tags=['safety', 'analog'], aliases=['continuity', 'continuity test', 'continuity check', 'loop resistance', 'R_S', 'R_R'], boards=[LC, LP])

C('Launch controller state machine', F, r'''The LC firmware's transition table: POWER_UP, SAFE, ARMED (NOT READY), READY, HOLD, COUNTDOWN, FIRE, LOCKOUT, ABORTED, FAULT. One 1 ms super-loop, no RTOS; state stored with its bitwise complement; `write_outputs(state)` is the only writer of FIRE_REQ and FIRE_CMD.''',
how=[r'''SAFE → ARMED needs the D47 arming procedure, no charger, VBAT ≥ 7.0 V. ARMED → READY needs continuity PRESENT for 1 s. A fresh LAUNCH press (released ≥ 100 ms before) → HOLD; held 3.0 s → COUNTDOWN; 10.0 s → FIRE (only if COUNT_OK rose inside its window); 1.0 s pulse → LOCKOUT 60 s.''',
     r'''Any ABORT, key leaving ARM, charger, VBAT < 6.8 V, continuity lost 200 ms, or failed check → ABORTED. Any FW/HW disagreement → FAULT (soft, hard or critical; critical needs service and shows SERVICE, DO NOT ARM).''',
     r'''An MCU reset in any state goes to POWER_UP and never resumes. Key in ARM at boot is a soft FAULT. The lockout start lives in an RTC backup register so a reset cannot shorten it (D61).'''],
why=[r'''Firmware owns information: it makes the sequence understandable and checks the hardware every pass.''',
     r'''Storing state with its complement catches a corrupted RAM word; a single writer of the fire outputs makes them easy to review.''',
     r'''It was model-checked together with the hardware: properties P1-P11 pass, including "no deadlock" and "a reset never resumes a sequence" ([[Formal model checking]]).'''],
math=r'''Battery thresholds (2S, 6.0-8.4 V): warn < 7.4 V, NOT READY < 7.0 V, countdown abort < 6.8 V, pack cutoff 6.0 V.''',
used='LC paper design; LC1 firmware not written yet.',
sources=['Berk launch controller paper design', 'NAR safety codes'],
see=['Hardware sequencer', 'Formal model checking', 'Dead-man LAUNCH button', 'Key switch and ABORT', 'Continuity sense', 'Window watchdog', 'Status lamps', 'Countdown dial'],
tags=['firmware', 'safety'], aliases=['state machine', 'FSM', 'firmware state machine', 'LOCKOUT', 'super-loop'], boards=[LC, LP])

C('Formal model checking', F, r'''Exhaustively exploring every reachable state of a model of a system to prove properties hold in all of them, instead of testing a few cases. The LC paper design's `analysis/model/fsm.py` is an explicit-state model of the hardware sequencer, fire path and firmware FSM, with an optional **adversarial MCU** that may output anything.''',
how=[r'''Time is discrete (0.2 s ticks). Each tick: firmware sees inputs and last tick's hardware readbacks, writes FIRE_REQ/FIRE_CMD/kick; hardware settles; the unintended-launch predicate U is evaluated.''',
     r'''A breadth-first search visits every state: 43 152 states and 4.7 million transitions with correct firmware (21.5 s), 1 781 states with an adversarial MCU. Properties P1-P11 are checked in each.''',
     r'''Then faults are injected (27 kinds: each signal stuck at 0/1, HS/LS short, fast oscillator, window stuck, welded contacts, adversarial firmware) in every combination up to order 3 to find [[Cut set]]s.'''],
why=[r'''A safety argument written in prose can miss an interleaving; a search cannot (within its model's assumptions, which are listed in the model).''',
     r'''It found a real design gap: a key contact welding after boot was a first-order cut set, fixed by reading the NC contact too (D36).''',
     r'''It turns "no single fault can fire" into a checked claim: first-order cut sets = 0 (CONFIRMED).'''],
math=r'''Unintended launch predicate: $U \equiv I_{fire}\neq 0 \wedge \neg(\text{press}\ge T_{count,min} \wedge KEY_{ARM} \wedge \neg ABORT)$. Verified: $\square\,\neg U$ with no faults (correct and adversarial firmware).''',
used='LC paper design; results.json (runtime 168 s).',
sources=['Berk launch controller paper design'],
see=['Cut set', 'Hardware sequencer', 'Launch controller state machine', 'FMEA', 'Monte Carlo tolerance analysis'],
tags=['analysis', 'safety'], aliases=['model checking', 'formal model', 'formal verification', 'fsm.py'], boards=[LP, LC])

C('Cut set', F, r'''A set of component faults that together are enough to cause the top event (here: unintended fire current). A **minimal** cut set has no smaller subset that also works; its size is its **order**.''',
how=['List every fault mode.', 'For each combination, ask: does the top event become reachable?', 'Keep the minimal ones; order 1 means a single-point failure.'],
why=['"No first-order cut set" is the formal way of saying "no single failure can fire".', 'LC paper results: order 1: none. Order 2: 8, of which 4 are hardware-only (HS_EN stuck-1 or HS short, combined with LS_GATE stuck-1 or LS short), and 4 need an adversarial MCU plus one hardware fault (ABORT welded, COUNT_OK stuck-1, key welded, or fast oscillator). Order 3: 10.', 'Every second-order set still needs the operator to have the key in ARM and LAUNCH pressed, so a human action is part of each.'],
math=r'''For independent faults with probabilities $p_i$, a cut set's probability is $\prod p_i$; the top event is approximately $\sum_{\text{cut sets}}\prod p_i$. Moving from order 1 to order 2 multiplies by another small $p$.''',
used='LC paper design formal analysis.',
see=['Formal model checking', 'FMEA', 'Dead bus fire path'], tags=['analysis', 'safety', 'math'], aliases=['cut sets', 'minimal cut set', 'first-order cut set', 'single-point failure'], boards=[LP, LC])

C('FMEA', F, r'''**Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it.''',
how=['List components and their failure modes (open, short, stuck, drift).', 'Trace each to its effect on the system.', 'Record detection (firmware cross-check, lamp) and mitigation.'],
why=['The Berk brief listed 14 failure modes; the paper design added HS short, LS short, each sequencer signal stuck, oscillator fast, window stuck, watchdog silent, induced current/ESD, display/buzzer failure, and welded key or ABORT contacts.', 'Formal cut-set search then checks combinations FMEA alone cannot.', 'Board 1 FND-016 asks for the same discipline on the pyro/recovery function.'],
see=['Cut set', 'Formal model checking', 'B1 FND-016'], tags=['analysis', 'safety'], aliases=['failure modes and effects analysis', 'failure analysis'], boards=[LP, LC, B1])

C('Monte Carlo tolerance analysis', F, r'''Estimating the spread of a circuit's output by simulating it thousands of times with each component value drawn randomly from its tolerance distribution.''',
how=['Model the output as a function of component values (e.g. $T = 8192\\,k R_t C_t$).', 'Draw each value from its distribution (uniform or normal within tolerance) for N = 10 000 trials.', 'Report min/max or percentiles, and compare with the hand worst-case corners.'],
why=['Pure worst-case stacking is pessimistic; Monte Carlo shows the realistic spread.', 'The LC paper design uses both: Monte Carlo count timer 9.09-11.74 s and worst case 9.02-11.82 s (14 %); window 1.36-1.62 s vs 1.35-1.64 s (10 %).', 'The design allowance (±20 % → 8.3-12.5 s, 1.2-1.8 s) is wider still, covering temperature and ageing not in the model.'],
math=r'''$$\hat\mu = \frac1N\sum T_i,\quad \text{spread} = [\min T_i, \max T_i]$$ $N=10\,000$, $R_t = 57.6$ kΩ, $C_t = 10$ nF, $R_W = 2.15$ MΩ, $C_W = 1.0$ µF (E96 nearest values).''',
used='LC paper `analysis/mc_timers.py`.',
see=['Ripple counter timer', 'Fire window one-shot', 'Number ledger'], tags=['analysis', 'math'], aliases=['Monte Carlo', 'tolerance analysis', 'worst-case analysis'], boards=[LP, LC])

C('Separation of measurement and firing', F, r'''The project-wide rule that the system that **measures** (static test box) never fires anything, and the system that **fires** (Board 1, LC1) shares no conductor with it.''',
how=['The box is passive: it has no output that any fire logic acts on.', 'LC1 sends the box log-only events; the box sends LC1 data it only displays.', 'All links are isolated (opto, Ethernet magnetics).'],
why=['A measurement fault (bad packet, crashed logger) can never become a fire.', 'Fire currents can never corrupt measurements through a shared ground.', 'LOGGER_RDY was considered only as a "don\'t waste a motor" permissive, never a safety interlock, and later dropped.'],
used='Box ↔ Board 1 integration review; LC1 UDP spec; LC1 DEC-007/DEC-014.',
sources=['Box and Board 1 integration review', 'LC1 UDP packet spec'],
see=['Galvanic isolation', 'LC1 UDP link', 'SYNC link Board 1 to box', 'Dead bus fire path', 'Ground loop'], tags=['safety', 'architecture'], aliases=['box never fires', 'measurement and firing separation'], boards=[CV, B1, LC])

C('Range safety codes', F, r'''Hobby and amateur rocketry safety rules that set the operating envelope: NAR Model and High Power safety codes, NFPA 1127, and (for reference) the US range safety manual AFSPCMAN 91-710.''',
how=['They set minimum distances (NAR: 15 ft for small motors), a countdown (NAR HPR: 5 s), and a wait before approaching a misfire (60 s).', 'They require the launch system to be safe until armed at the pad, with a removable safety interlock.', 'Professional range manuals set stricter rules for inhibits and independent verification.'],
why=['LC1\'s 60 s lockout and 10 s minimum countdown come from these codes (with margin).', 'The key switch is the removable interlock.', 'They are what a launch-site safety officer will check.'],
math=r'''LC1 vs NAR: countdown ≥ 10 s (NAR 5 s); lockout 60 s (NAR wait 60 s).''',
sources=['NAR safety codes', 'NFPA 1127 Code for High Power Rocketry', 'AFSPCMAN 91-710 Vol 3 range safety'],
see=['Launch controller state machine', 'Key switch and ABORT', 'Countdown dial'], tags=['safety', 'standards'], aliases=['NAR', 'NFPA 1127', 'range safety'], boards=[LC, LP])


from records import EXTRA as _EX
_EX[('LC1','FND-025')] = "The fire path is only as strong as its thinnest copper. A generated board can pass DRC with a 0.2 mm neck in a 5 A path, so the review solved the net as a resistor network between its real terminals. See [[Key switch and ABORT]]."
_EX[('LC1','FND-030')] = "Bridgewire e-matches fire in a few ms, well inside the eFuse's current-limit time. A slow, low-resistance igniter may not, so this stays open until the igniter model (UNK-001) is chosen and tested on a 0.7 Ohm dummy load."
_EX[('LC1','FND-036')] = "The hardware counter floor (8.3 s) is below the 10 s dial minimum. It only works because firmware adds the 3 s LAUNCH hold first, so that hold is now a written firmware requirement (FW-02). See [[Dead-man LAUNCH button]]."
