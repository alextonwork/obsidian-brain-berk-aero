---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
boards:
  - "[[LC1]]"
---

# MOC LC1

> [!tip] Everything that applies to [[LC1]]: concepts, parts, calculations and alternatives. Its records are listed in the record MOCs and on the board note itself.

| Note | What it is |
|---|---|
| [[1 uF film timing capacitor]] | The [[LC paper design\|paper design]]'s fire-window capacitor: 1 µF film, ±20 %, with R_W 2.15 MΩ. |
| [[15 A eFuse that never limits]] | Use an eFuse whose current limit (about 15 A) sits far above any fire current, so it acts only as a switch and a short-circuit cut-off. |
| [[3S pack for the launch controller]] | Use a three-cell (11.1 V nominal, 12.6 V full) Li-ion pack instead of 2S. |
| [[All-fire and no-fire current]] | The two currents that bound an initiator: **all-fire** is the lowest current that fires 99.9 % (at a stated confidence) within a stated time; **no-fire** is the |
| [[Anti-alias filter]] | A low-pass filter in front of an ADC that removes frequencies above half the sample rate, which would otherwise fold back as false low-frequency signals. |
| [[Autorouter blind spots]] | What an autorouter (Freerouting here) does not know: hot loops, return paths, analog criticality, current capacity, thermal, mechanical stress. |
| [[BOM]] | The **bill of materials**: every part, its quantity, [[Reference designator\|reference designators]], value, footprint and an orderable part number. |
| [[BQ25886]] | TI standalone 2-cell boost charger from 5 V USB, no [[I2C]], TS/NTC input, STAT output. |
| [[Back-to-back MOSFETs]] | Two N-channel MOSFETs in series with their drains (or sources) joined, so their body diodes point opposite ways and the pair can block current in **both** direc |
| [[Battery charging CC-CV]] | The standard lithium charge profile: constant current (CC) until the cell reaches its termination voltage, then constant voltage (CV) while the current tapers,  |
| [[Battery protection IC]] | A small IC on a lithium pack that watches each cell and the pack current, and opens two back-to-back MOSFETs on over-charge, over-discharge or over-current. |
| [[Battery sag]] | The drop in battery terminal voltage under load because of the cell's internal resistance: $V = V_{oc} - I R_{int}$, worse when cold. |
| [[Board flex]] | Bending of a PCB under a load that springs back when the load is removed. Also called **board flexure**. The capacitor damage it causes is a **Flex crack/flex |
| [[Board generator pipeline]] | LC1's schematic and PCB are **generated** from Python: `lc1/gen/design.py` is the netlist (netlist as code), generators write the `.kicad_sch` and `.kicad_pcb`, |
| [[Board outline]] | The Edge.Cuts shape of the PCB: what the fab routes out. |
| [[Breakaway tabs]] | Small bridges of board that hold a PCB in its panel, usually perforated with a row of small holes (**mouse bites**) so they snap off cleanly. Used when the boar |
| [[Bring-up procedure]] | The first power-on and test sequence for a new board, step by step, measuring before trusting. |
| [[Buck converter]] | A switching regulator that makes a **lower** output voltage: a high-side switch chops the input, and an LC filter averages the chopped waveform to $V_{out} = D\ |
| [[C0G dielectric]] | Class 1 ceramic (also NP0): capacitance changes less than ±30 ppm/°C, has no DC-bias loss and no ageing. Low [[Dielectric constant\|permittivity]], so small values only. |
| [[CRC32]] | A 32-bit **cyclic redundancy check**: the remainder of dividing the message (as a polynomial over GF(2)) by a fixed generator polynomial. The receiver recompute |
| [[Ceramic compression vs tension]] | Ceramics like the BaTiO₃ inside an MLCC are brittle: they hold up well when squeezed (compression) but break easily when pulled apart (tension). Rule of thu |
| [[Charger interlock]] | On LC1 the ARM rail cannot exist while USB charging power (VBUS) is present: a 2N7002 pulls the ARM LDO's EN low when VBUS is detected (D48). |
| [[Clearance]] | The minimum distance between copper of different nets. |
| [[Common impedance coupling]] | Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance b |
| [[Common-mode voltage]] | The **average** voltage of a differential pair relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signa |
| [[Continuity fault current calculation]] | The current that flows through the igniter during a continuity test, and in the worst single fault, compared with no-fire and the strictest maker's test limit. |
| [[Continuity sense]] | LC1's measurement of the igniter loop resistance before firing, using a tiny current that cannot fire it. Source: ARM 3.3 V → R_S 1.0 kΩ → Schottky → FIRE+; ret |
| [[Continuous integration]] | GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official KiCad 10.0.8 Docker image (same ver |
| [[Copper pour]] | A zone that fills empty board area with copper of one net (usually GND), with clearance to other nets. |
| [[Countdown dial]] | LC1's 12-position selector that sets the firmware countdown: positions 1-6 are 10, 15, 20, 30, 45 and 60 s, read as an analog voltage from a resistor ladder; po |
| [[Current limiting]] | Deliberately capping the current a source can deliver, so a fault (short, stall, low-resistance load) cannot draw destructive current. |
| [[Custom design rules]] | A KiCad `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass clearances, minimum spoke counts, hole-to-edge distances. |
| [[Cut set]] | A set of component faults that together are enough to cause the top event (here: unintended fire current). A **minimal** cut set has no smaller subset that also |
| [[DRC]] | **Design rule check**: KiCad compares the board against its rules (clearance, track width, [[Annular ring\|annular ring]], [[Courtyard\|courtyards]], unconnected items, zone fills, thermal reli |
| [[Dead bus fire path]] | The LC1 paper design's thesis: **the fire path is a dead bus except inside one hardware-bounded window that only a continuous human press can open.** "Hardware  |
| [[Dead-man LAUNCH button]] | LAUNCH must be **held** through the hold, the countdown and the fire pulse; releasing it at any time stops the sequence in hardware. This replaced the baseline' |
| [[Decoupling capacitor]] | A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the  |
| [[Depanelization]] | Separating individual boards from the production panel after assembly: snapping V-score lines, breaking Breakaway tabs/breakaway tabs, or cutting with a |
| [[Derating]] | Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 re |
| [[Differential signal]] | A signal carried as the difference between two wires, so noise that hits both equally (common mode) cancels. |
| [[Drill file]] | The Excellon file listing every hole: position, diameter and whether it is plated ([[NPTH and PTH\|PTH]]) or not (NPTH). |
| [[Dropout voltage]] | The minimum input-to-output difference at which an LDO still regulates. Below it the pass element is fully on and the output just follows the input minus $I |
| [[Dummy load]] | A power resistor (1 Ω here) wired in place of the igniter for testing, so the fire path can be exercised at full current with nothing energetic connected. |
| [[Energy budget]] | How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing. |
| [[Ethernet]] | Wired 10/100 Mbit networking over twisted pairs, with a transformer ("magnetics") at each end of every link. |
| [[Executed vs proposed checks]] | A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `ev |
| [[FMEA]] | **Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it. |
| [[FNIRSI 2C53T scope]] | bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail. |
| [[FR-4]] | The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C. |
| [[Ferrite bead]] | A ferrite sleeve or chip that acts as a frequency-dependent resistor: near zero at DC, hundreds of ohms (mostly resistive) at tens to hundreds of MHz. Used to k |
| [[Fire current worst case calculation]] | The lowest fire current the launch controller can deliver while still allowed to fire: cold battery, at the abort threshold, highest loop that still reads PRESE |
| [[Fire window calculation]] | How long the hardware fire window stays open after USED sets, including tolerances and leakage. |
| [[Fire window one-shot]] | The analog timer that closes the fire window: when USED sets, it charges a capacitor C_W through R_W; a comparator drops NOT_EXPIRED when C_W passes half the AR |
| [[Flex crack]] | A crack in a MLCC/ceramic chip capacitor caused by the board bending (Board flex), as opposed to a thermal-shock crack from soldering. It starts at the  |
| [[Floating input]] | A logic or ADC input that is connected to nothing (or to a high-impedance source that is off). Its voltage drifts with leakage and coupled noise, so it reads ga |
| [[Footprint]] | The PCB land pattern of a part: [[Pad size\|pads]], holes, silk, courtyard and fab outline. |
| [[Formal model checking]] | Exhaustively exploring every reachable state of a model of a system to prove properties hold in all of them, instead of testing a few cases. The LC paper design |
| [[Freerouting]] | An open-source Java autorouter that reads a Specctra DSN file exported from KiCad and writes a SES session file back. |
| [[Fuse]] | A deliberately weak conductor that melts open above its rated current for long enough. LC1 F1 is an 8 A Littelfuse NANO2 451/453 in the fire supply. |
| [[Galvanic isolation]] | **Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a |
| [[Gate status]] | The per-board table of Gates 1-7 with state and blocker. [[Carrier v3]] (2026-11-08): no gate closed; Gate 4 routed with DRC 0/0; Gate 5 draft outputs only. [[Board 1]] |
| [[Geometry checks script]] | Python scripts that read the `.kicad_pcb` S-expression directly and measure things DRC does not: trace lengths of critical nets, layers and vias used, fill frac |
| [[Gerber files]] | The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, solder mask, silkscreen, paste and outline. The fab plots them dire |
| [[Grid router]] | The small A*/maze router written for carrier v3 (`tools_routing/router3.py`) with line-of-sight smoothing, used instead of Freerouting. |
| [[Ground loop]] | A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). Th |
| [[Hardware sequencer]] | The ARM-domain logic on the launch controller that decides, without firmware, when fire current may flow. Signals: PRESSED/RELEASED, COUNT_OK, USED, NOT_EXPIRED |
| [[Hot loop]] | The current loop in a switching converter where current changes abruptly every cycle (high di/dt). Its area sets how much the converter radiates and how big its |
| [[IPC classes]] | IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aer |
| [[IPC-2221 trace width calculation]] | How much current a trace can carry for a given temperature rise. |
| [[Inductor saturation]] | When the current through an inductor gets so high that its [[Prepreg and core\|core]] cannot store more magnetic flux, its inductance collapses and current rises very steeply. |
| [[Instrumentation amplifier]] | A precision differential amplifier with very high input impedance and common-mode rejection, whose gain is set by one resistor. LC1 uses a TI INA333 at gain 100 |
| [[JLC DFM]] | JLC's web-based design-for-manufacture checker (JLCDFM): upload Gerbers, get a report of "danger" and "warning" items against their process. |
| [[JLC capabilities]] | JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, annular ring, via-to-via, copper-to-edge, silkscreen size and slot widt |
| [[JLC04161H-7628 stackup]] | JLCPCB's standard 4-layer 1.6 mm stackup using 7628 glass prepreg: outer prepreg about 0.2104 mm, εr about 4.4. |
| [[Junction temperature]] | The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$. |
| [[Key switch and ABORT]] | The two mechanical controls in series with the fire current. The **key** (NO contact) must be in ARM; **ABORT** (a latching turn-to-release mushroom, ZB5AS844,  |
| [[KiCad 7 versus KiCad 10]] | The cloud container has KiCad 7; bro's PC and CI use KiCad 10.0.8. They differ in DRC checks, zone fill, teardrop tools and file format. |
| [[KiCad hotkeys]] | The PCB editor shortcuts used in the walkthroughs. |
| [[LC1 UDP link]] | The Ethernet/UDP protocol between the [[Static test measurement box\|static test box]] and the launch controller LC1 (draft v0.2, 2026-11-12). The box broadcasts thrust and pressure on **po |
| [[LDO]] | A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low drop |
| [[LDO dissipation calculation]] | How hot the carrier's [[LP2985]] analog regulator runs. |
| [[LDO for the 3.3 V rail]] | Make Board 1's or LC1's 3.3 V with an LDO instead of a buck. |
| [[Land pattern verification]] | Checking a footprint's pads against the manufacturer's drawing: positions, sizes, pitch, pin 1, exposed pad. |
| [[Launch controller state machine]] | The LC firmware's transition table: POWER_UP, SAFE, ARMED (NOT READY), READY, HOLD, COUNTDOWN, FIRE, LOCKOUT, ABORTED, FAULT. One 1 ms super-loop, no RTOS; stat |
| [[Li-ion 2S pack]] | Two lithium-ion cells in series (2S), 6.0-8.4 V, nominal 7.2-7.4 V. LC1 uses a 2S1P 18650 pack (assumed 2.9 Ah minimum). |
| [[Library source check]] | `tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.cs |
| [[Loop inductance]] | The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the  |
| [[MLCC]] | **Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default dec |
| [[MLCC DC bias derating]] | Class 2 MLCCs (X5R/X7R) lose capacitance as DC voltage is applied, often 50-80 % at rated voltage in small packages, because the ferroelectric dielectric's perm |
| [[MLCC cracking]] | Cracks in a ceramic capacitor body from board flex (flex cracks, at the terminations) or thermal shock (from soldering). A cracked MLCC may work at first, then  |
| [[MLCC placement for board flex]] | Layout rules that keep MLCC/ceramic capacitors, especially big ones, out of the places where the board bends most, so they don't get Flex crack/flex crack |
| [[MLCC terminations]] | The metal end caps on each end of a chip capacitor. They connect the internal plates and are the part that gets soldered to the pads. |
| [[MOSFET]] | A voltage-controlled transistor: gate voltage above threshold forms a channel between drain and source with resistance $R_{DS(on)}$. N-channel low-side switches |
| [[Memory LCD]] | A Sharp memory-in-pixel LCD: each pixel holds its state in a tiny SRAM cell, so the display is reflective, needs no backlight and draws microwatts while static. |
| [[Metal whiskers]] | Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors. |
| [[Monte Carlo tolerance analysis]] | Estimating the spread of a circuit's output by simulating it thousands of times with each component value drawn randomly from its tolerance distribution. |
| [[Mounting holes]] | Holes for screws/standoffs (M3 here), with keepouts so screw heads cannot touch copper. |
| [[NTC divider calculation]] | What voltage the charger's TS pin sees across temperature, so the charge window lands where intended. |
| [[NTC temperature window]] | A thermistor (negative temperature coefficient) on the battery, read by the charger's TS pin through a resistor divider, so charging only happens between a cold |
| [[Neck-down]] | A short narrow section where a wide track must enter a small pad at fine pitch. |
| [[Netclass]] | A named set of nets that share routing rules (track width, clearance, via size). |
| [[PCB evidence workflow]] | bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decisi |
| [[Package types]] | The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HT |
| [[Partial power-down Ioff]] | A logic family feature (LV-A, LVC) where an input or output that is unpowered presents high impedance instead of conducting through its ESD diodes. Lets one dom |
| [[Parts order]] | The non-PCB purchase list for integrating and building: [[Optocoupler\|opto]] parts, connectors, caps, SD cards, [[Pyro current limiting resistor\|pyro limiter]] resistors. Prepared around $128 (2026-11-10 review) |
| [[Pick and place file]] | The CPL (component placement list): X, Y, rotation and side for every SMD part, used by the assembly machine. |
| [[Placement by noise and function]] | Placing parts so noisy and sensitive circuits are far apart, each block is next to what it connects to, and cables leave from one edge. |
| [[Power budget]] | A table of every load's typical and peak current on each rail, used to size regulators, switches, traces and batteries. |
| [[Power path charger]] | A battery charger IC that sits **between** the input (USB), the system rail and the battery, so the system can run from USB while the battery charges, or from t |
| [[Power-on reset]] | A circuit that holds logic in a known state for a moment after power comes up. LC1's POR_N is an RC (100 kΩ, 1 µF) from the ARM rail, holding USED cleared for t |
| [[Pull-up resistor]] | A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low. |
| [[Quadrature encoder]] | A rotary knob with two switch outputs (A and B) 90° out of phase. The order in which they change tells the direction; the count of changes tells how far. |
| [[Range safety codes]] | Hobby and amateur rocketry safety rules that set the operating envelope: NAR Model and High Power safety codes, NFPA 1127, and (for reference) the US range safe |
| [[Relay and MCU launch controller]] | The common hobby design: a microcontroller runs the countdown and closes a relay (or one MOSFET) that connects the battery to the igniter. |
| [[Release package]] | The output of `tools/kicad_release/release.py`: Gerbers, drill, BOM, position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the relea |
| [[Return current path]] | The path the current takes back to its source. Every signal and power current flows in a loop; the "ground" half of the loop is the return path. |
| [[Ripple counter timer]] | A long, repeatable delay made from an RC oscillator and a binary counter: the counter divides the oscillator by $2^{n}$, so a fast, small-capacitor oscillator m |
| [[S-8252]] | ABLIC 2-cell Li-ion protection IC: over-charge, over-discharge and over-current detection, driving two external back-to-back MOSFETs. |
| [[SPI]] | **Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one [[Chip select\|chip-select]] per device. The master clocks |
| [[STM32G071RB]] | ST Cortex-M0+ microcontroller, 64 MHz, 128 KB flash, 12-bit ADC (up to 16 channels), LQFP-64. |
| [[Schottky diode]] | A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode. |
| [[Separation of measurement and firing]] | The project-wide rule that the system that **measures** (static test box) never fires anything, and the system that **fires** (Board 1, LC1) shares no conductor |
| [[Shorting plug]] | A plug that shorts the igniter leads together (and often to ground) while the vehicle is handled, so no induced current or static can develop a voltage across t |
| [[Silkscreen]] | The printed ink layer with reference designators, polarity marks, labels and logos. |
| [[Solder mask]] | The coloured polymer layer over the copper, with openings only where parts are soldered. |
| [[Solid ground plane]] | A whole copper layer (or nearly whole) connected to ground with no tracks, slots or splits in it, sitting right under the signal layer. |
| [[Stackup]] | The order, thickness and material of every copper and dielectric layer in a PCB. |
| [[Static IP addressing]] | Each device is given a fixed IP address by hand instead of asking a DHCP server. On the test stand there is no router, so a static scheme is the only one that a |
| [[Static bleed]] | A high-value resistor (or path) that lets static charge on igniter leads drain away instead of building up a voltage across the initiator. |
| [[Status lamps]] | LC1's twelve front-panel LEDs in one row, in panel order: POWER, CHG, ARMED, HOT, SAFE, CONT green, CONT red, READY, HOLD, COUNTDOWN, ABORT, FAULT. |
| [[Surface finish]] | The coating on exposed copper pads that protects them until soldering. Options here: **[[HASL]]** (lead-free hot-air solder level, JLC default) and **[[ENIG]]** (electr |
| [[TPS259470L eFuse]] | The paper design's original high-side eFuse (TI TPS25947 family, R_ILM 698 Ω, about 4.8 A). |
| [[TPS26636]] | TI 4.5-60 V industrial eFuse with adjustable current limit, UVLO, and latch-off or auto-retry, HTSSOP-20 (PWP). |
| [[TPS62177]] | TI 28 V, 0.5 A step-down converter with DCS-control and sleep mode, fixed 3.3 V version. |
| [[TPS70933]] | TI 150 mA, 30 V input, ultra-low-Iq LDO, 3.3 V, with enable. |
| [[TVS diode]] | A **transient voltage suppressor**: a large-area avalanche diode that stays off below its standoff voltage and clamps fast above its breakdown, absorbing surges |
| [[Test points]] | Dedicated pads (or hooks) for probing a net with a meter or scope. |
| [[Thermal resistance]] | How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better. |
| [[Thermal shutdown]] | A built-in temperature sensor that turns an IC off near its junction limit (TPS2663x: about 154 °C). |
| [[Thermal vias]] | An array of plated holes under a part's exposed pad that conducts heat into inner and bottom copper. |
| [[Trace current capacity]] | How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts. |
| [[Track width]] | The width of a copper trace; sets resistance, current capacity and (on RF) impedance. |
| [[Under-voltage lockout]] | A circuit that keeps a device off until its supply is above a threshold, and turns it off if the supply falls below. |
| [[V-score]] | A V-shaped groove cut partway through the top and bottom of a PCB panel along a straight line, so the boards can be snapped apart after assembly. Also called a  |
| [[Via]] | A plated hole that connects copper on different layers. Described by drill (hole) diameter and pad (ring) diameter, e.g. 0.6/0.3 mm. |
| [[Voltage divider]] | Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$. |
| [[Warpage]] | A board that stays bowed or twisted with no load on it. IPC calls it **bow and twist**. Different from Board flex, which springs back when the load goes awa |
| [[Window comparator]] | A comparator whose output changes when an input crosses a reference. In LC1 one comparator turns the fire-window capacitor's voltage into the NOT_EXPIRED logic  |
| [[Window watchdog]] | A supervisor that expects a "kick" pulse inside a time **window**: too late *or too early* means the processor is not running correctly, and it asserts reset/fa |
| [[X7R and X5R dielectrics]] | Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High permittivity, but lose capacitance with DC bias and age logarithmically. |
| [[eFuse]] | An "electronic fuse": an integrated high-side MOSFET with a precise, fast **active current limit**, under-voltage lockout, enable/shutdown pin and thermal shutd |
| [[eFuse limit dissipation calculation]] | How much power the high-side eFuse burns while it is current-limiting into a low-resistance loop or a short, and whether it survives. |
| [[igniter]] | The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature  |
