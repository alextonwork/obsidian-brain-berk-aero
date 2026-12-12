---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
boards:
  - "[[Board 1]]"
---

# MOC Board 1

> [!tip] Everything that applies to [[Board 1]]: concepts, parts, calculations and alternatives. Its records are listed in the record MOCs and on the board note itself.

| Note | What it is |
|---|---|
| [[2S battery for Board 1]] | Run the [[VTVL avionics system\|VTVL]] flight computer from a [[Li-ion 2S pack\|2S pack]] and buck down to 5 V and 3.3 V instead of boosting from 1S. |
| [[Analog and digital supply split]] | Feeding sensitive analog parts from a filtered branch of a rail (Board 1 3V3_A via a ferrite) or from a separate low-noise regulator (carrier +5VA via [[LP2985]]),  |
| [[Analog and digital zoning]] | Separating analog and digital circuits by **placement** on the board (different regions) while keeping one shared, unsplit ground. |
| [[Annular ring]] | The copper ring left around a drilled hole: $(D_{pad} - D_{hole})/2$. |
| [[Arming plug]] | A removable connector that physically completes the pyro energy path. Unplugged, the fire circuit has no energy no matter what the electronics do. |
| [[Autorouter blind spots]] | What an autorouter (Freerouting here) does not know: hot loops, return paths, analog criticality, current capacity, thermal, mechanical stress. |
| [[BATFET]] | The internal MOSFET in a power-path charger that connects the battery to the system rail. Its over-current protection (OCP) shuts it off if battery discharge cu |
| [[BETAFPV Lava II 680 mAh LiHV]] | A 1S 680 mAh LiHV (4.35 V full) drone battery on a BT2.0 pigtail. |
| [[BOM]] | The **bill of materials**: every part, its quantity, reference designators, value, footprint and an orderable part number. |
| [[BQ25622]] | TI single-cell Li-ion/LiPo switch-mode charger with power path (NVDC), I2C control, 3.5 A charge, BATFET with 6 A discharge OCP. |
| [[Barometer]] | Board 1's Bosch BMP581 [[Pressure transducer\|pressure sensor]], used for altitude. Address 0x46 on I2C; SPI_CS tied to VDDIO; INT tied to GND so `int_en` must stay off. |
| [[Battery charging CC-CV]] | The standard lithium charge profile: constant current (CC) until the cell reaches its termination voltage, then constant voltage (CV) while the current tapers,  |
| [[Battery current vs BATFET limit]] | Whether the 5 V loads on Board 1 can pull more current from the cell than the BQ25622 BATFET allows (6 A over-current trip). |
| [[Biot-Savart law]] | The law giving the magnetic field produced by a current-carrying conductor: each small piece of current $I\,d\vec l$ contributes $d\vec B = \frac{\mu_0}{4\pi}\f |
| [[Black pad]] | An ENIG defect: during immersion gold, the nickel is over-corroded, leaving a dark, phosphorus-rich layer that solder wets poorly. Joints look fine but fracture |
| [[Board 1 layout walkthrough]] | The guided tour of Board 1: why each block sits where it does (from `board1/LAYOUT_WALKTHROUGH.md`). |
| [[Board flex]] | Bending of a PCB under a load that springs back when the load is removed. Also called **board flexure**. The capacitor damage it causes is a **Flex crack/flex |
| [[Board outline]] | The Edge.Cuts shape of the PCB: what the fab routes out. |
| [[Boost converter]] | A switching regulator that makes an output voltage **higher** than its input by storing energy in an inductor while a low-side switch is on, then releasing it i |
| [[Boost converter current calculation]] | How much current the TPS61088 draws from the cell, and how high the inductor current peaks, at the worst-case input voltage. |
| [[Breakaway tabs]] | Small bridges of board that hold a PCB in its panel, usually perforated with a row of small holes (**mouse bites**) so they snap off cleanly. Used when the boar |
| [[Bring-up procedure]] | The first power-on and test sequence for a new board, step by step, measuring before trusting. |
| [[Buck converter]] | A switching regulator that makes a **lower** output voltage: a high-side switch chops the input, and an LC filter averages the chopped waveform to $V_{out} = D\ |
| [[Bulk capacitance]] | Larger capacitors (µF to mF) on a rail that hold up the voltage during slower load steps and supply the low-frequency part of a converter's ripple current. |
| [[CAN bus]] | **Controller Area Network**: a two-wire differential, multi-drop bus where every node can transmit, and collisions are resolved bit by bit without losing the wi |
| [[CAN bus termination]] | A 120 Ω resistor across CAN_H and CAN_L at **each of the two physical ends** of the bus, matching the twisted pair's characteristic impedance so edges are absor |
| [[Capacitive coupling]] | Noise injected from one conductor into a nearby one through their mutual capacitance: $i = C_m\,dV/dt$. |
| [[Ceramic compression vs tension]] | Ceramics like the BaTiO₃ inside an MLCC are brittle: they hold up well when squeezed (compression) but break easily when pulled apart (tension). Rule of thu |
| [[Chassis bond]] | A deliberate connection between a circuit's ground and the metal enclosure or frame (chassis). It sets where the enclosure's potential sits and gives fault and  |
| [[Chip select]] | The active-low line that tells one SPI device "you are being addressed". Every other device on the bus must ignore the clock and release MISO. |
| [[Clearance]] | The minimum distance between copper of different nets. |
| [[Common impedance coupling]] | Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance b |
| [[Common-mode voltage]] | The **average** voltage of a differential pair relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signa |
| [[Compensation network]] | The resistor-capacitor network on a converter's COMP pin that shapes the control loop's gain and phase so it responds fast but does not oscillate. |
| [[Conductive anodic filament]] | **CAF**: copper filaments that grow inside the laminate along glass fibres between two conductors at different voltages (usually closely spaced vias), eventuall |
| [[Continuous integration]] | GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official KiCad 10.0.8 Docker image (same ver |
| [[Coplanar waveguide]] | A trace with ground copper on both sides on the same layer (CPWG when there is also a plane below), often with via fences. |
| [[Coplanar waveguide for GPS]] | Route the GPS feed as grounded coplanar waveguide (signal with ground pour on both sides) instead of plain microstrip. |
| [[Copper islands]] | Isolated pieces of copper left by a pour that connect to nothing (or to their net by a single thin neck). |
| [[Copper pour]] | A zone that fills empty board area with copper of one net (usually GND), with clearance to other nets. |
| [[Copper weight]] | PCB copper thickness given as ounces per square foot: 1 oz ≈ 35 µm, 0.5 oz ≈ 17.5 µm. |
| [[Courtyard]] | The keep-out outline around a footprint that no other part's courtyard may overlap. |
| [[Current limiting]] | Deliberately capping the current a source can deliver, so a fault (short, stall, low-resistance load) cannot draw destructive current. |
| [[Custom design rules]] | A KiCad `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass clearances, minimum spoke counts, hole-to-edge distances. |
| [[DRC]] | **Design rule check**: KiCad compares the board against its rules (clearance, track width, annular ring, courtyards, unconnected items, zone fills, thermal reli |
| [[DRC passes is not the same as good]] | The lesson from Board 1: a board with 0 DRC errors can still be electrically bad. |
| [[Decoupling capacitor]] | A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the  |
| [[Depanelization]] | Separating individual boards from the production panel after assembly: snapping V-score lines, breaking Breakaway tabs/breakaway tabs, or cutting with a |
| [[Derating]] | Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 re |
| [[Dielectric constant]] | Relative permittivity $\\varepsilon_r$ of the PCB insulation: how much it slows signals and increases capacitance compared with vacuum. FR-4 is about 4.2-4.6. |
| [[Differential signal]] | A signal carried as the difference between two wires, so noise that hits both equally (common mode) cancels. |
| [[Drill file]] | The Excellon file listing every hole: position, diameter and whether it is plated (PTH) or not (NPTH). |
| [[Dropout voltage]] | The minimum input-to-output difference at which an LDO still regulates. Below it the pass element is fully on and the output just follows the input minus $I |
| [[Dummy load]] | A power resistor (1 Ω here) wired in place of the igniter for testing, so the [[Dead bus fire path\|fire path]] can be exercised at full current with nothing energetic connected. |
| [[ENIG]] | Electroless nickel / immersion gold surface finish: about 3-6 µm Ni under 0.05-0.1 µm Au. Flat, solderable, good shelf life. |
| [[Edge clearance]] | Distance from copper to the board edge. |
| [[Electrical length]] | A trace's length measured in wavelengths at the signal frequency. Rule of thumb: above about λ/10 a trace must be treated as a transmission line. |
| [[Electrochemical migration]] | **ECM**: metal ions dissolving at one conductor and depositing as dendrites toward another across a board *surface*, in the presence of moisture, bias and ionic |
| [[Energy budget]] | How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing. |
| [[Executed vs proposed checks]] | A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `ev |
| [[FMEA]] | **Failure modes and effects analysis**: for each part and each way it can fail, write down the effect, how it is detected and what limits it. |
| [[FNIRSI 2C53T scope]] | bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail. |
| [[FR-4]] | The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C. |
| [[Feedback divider]] | Two resistors that scale a regulator's output down to its internal reference voltage; their ratio sets the output voltage. |
| [[Ferrite bead]] | A ferrite sleeve or chip that acts as a frequency-dependent resistor: near zero at DC, hundreds of ohms (mostly resistive) at tens to hundreds of MHz. Used to k |
| [[Firmware must-dos for Board 1]] | Hardware decisions on Board 1 that only work if firmware does its part. |
| [[Flex crack]] | A crack in a MLCC/ceramic chip capacitor caused by the board bending (Board flex), as opposed to a thermal-shock crack from soldering. It starts at the  |
| [[Flyback diode]] | A diode across an inductive load (or from a switch node back to the supply) that gives the inductor's current somewhere to go when the switch opens, clamping th |
| [[Footprint]] | The PCB land pattern of a part: pads, holes, silk, courtyard and fab outline. |
| [[Forced PWM mode]] | A converter mode that keeps switching at a fixed frequency even at light load (versus "PFM/auto" modes that skip pulses to save power). |
| [[Freerouting]] | An open-source Java autorouter that reads a Specctra DSN file exported from KiCad and writes a SES session file back. |
| [[GND stitching vias]] | Vias that tie ground pours on different layers together at regular spacing (Board 1: about every 3 mm). |
| [[GPS antenna feed]] | The RF trace from Board 1's u.FL connector (J_GPS1) to the MAX-M10S GPS module's RF_IN pin, plus the antenna bias network (L3/R8/C14) that powers an active ante |
| [[GPS microstrip calculation]] | What trace width gives 50 Ω for Board 1's GPS feed on the JLC04161H-7628 stackup. |
| [[Galvanic isolation]] | **Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a |
| [[Gate status]] | The per-board table of Gates 1-7 with state and blocker. [[Carrier v3]] (2026-11-08): no gate closed; Gate 4 routed with DRC 0/0; Gate 5 draft outputs only. Board 1 |
| [[Geometry checks script]] | Python scripts that read the `.kicad_pcb` S-expression directly and measure things DRC does not: trace lengths of critical nets, layers and vias used, fill frac |
| [[Gerber files]] | The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, solder mask, silkscreen, paste and outline. The fab plots them dire |
| [[Ground loop]] | A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). Th |
| [[HASL]] | Hot-air solder levelling: the board is dipped in molten (lead-free) solder and excess blown off with hot air knives. |
| [[HASL surface finish for Board 1]] | Order Board 1 with JLC's default lead-free HASL. |
| [[Hand soldering]] | Soldering parts one at a time with an iron. The carrier boards are designed for it: through-hole wherever possible, only three SMD parts (LP2985 SOT-23-5, BAT54 |
| [[Hard-iron calibration]] | Removing a constant magnetic offset (from magnets, steel or steady currents on the board) from a magnetometer by rotating it through all orientations and findin |
| [[Hot loop]] | The current loop in a switching converter where current changes abruptly every cycle (high di/dt). Its area sets how much the converter radiates and how big its |
| [[I2C]] | A two-wire bus (SDA data, SCL clock), open-drain with pull-ups, where each device has a 7-bit address. |
| [[IMU]] | An **inertial measurement unit**: accelerometers and gyroscopes in one package. Board 1 has a Bosch BMI088 (±24 g accel, ±2000 °/s gyro) plus an ADXL375 (±200 g |
| [[IPC classes]] | IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aer |
| [[IPC-2221 trace width calculation]] | How much current a trace can carry for a given temperature rise. |
| [[IR drop]] | Voltage lost along a conductor because of its resistance: $V = IR$, with $P = I^2R$ turned into heat. |
| [[Inductor saturation]] | When the current through an inductor gets so high that its core cannot store more magnetic flux, its inductance collapses and current rises very steeply. |
| [[Inrush current]] | The current spike when a discharged capacitor is suddenly connected to a supply: $i = C\,dv/dt$, limited only by source and wiring resistance. |
| [[JLC DFM]] | JLC's web-based design-for-manufacture checker (JLCDFM): upload Gerbers, get a report of "danger" and "warning" items against their process. |
| [[JLC capabilities]] | JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, annular ring, via-to-via, copper-to-edge, silkscreen size and slot widt |
| [[JLC04161H-7628 stackup]] | JLCPCB's standard 4-layer 1.6 mm stackup using 7628 glass prepreg: outer prepreg about 0.2104 mm, εr about 4.4. |
| [[Junction temperature]] | The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$. |
| [[Keepout rule area]] | A KiCad rule area that forbids tracks, vias, copper or pads on chosen layers inside a region. |
| [[KiCad 7 versus KiCad 10]] | The cloud container has KiCad 7; bro's PC and CI use KiCad 10.0.8. They differ in DRC checks, zone fill, teardrop tools and file format. |
| [[KiCad hotkeys]] | The PCB editor shortcuts used in the walkthroughs. |
| [[LDO]] | A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low drop |
| [[LDO for the 3.3 V rail]] | Make Board 1's or [[LC1]]'s 3.3 V with an LDO instead of a buck. |
| [[Land pattern verification]] | Checking a footprint's pads against the manufacturer's drawing: positions, sizes, pitch, pin 1, exposed pad. |
| [[LiHV cell]] | A "lithium high-voltage" lithium-polymer cell that charges to **4.35 V** instead of the standard 4.2 V, for about 5-10 % more energy. |
| [[Library source check]] | `tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.cs |
| [[Linear regulator for 5 V from 1S]] | Make 5 V from the single cell with a linear regulator. |
| [[LoRa radio link]] | Board 1's telemetry radio: an RFM96W (Semtech SX1276 LoRa) breakout at 433 MHz on SPI1, sending to a ground station that bridges to the laptop on 127.0.0.1:9002 |
| [[Load shedding]] | Turning off non-essential loads when the battery runs low, to keep the essential ones (and the battery current) within limits. |
| [[Load switch]] | A small IC that switches a power rail on and off under logic control and limits the current through it, so a downstream short does not drag the source down. |
| [[Loop inductance]] | The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the  |
| [[MEMS package stress]] | Mechanical stress on a MEMS sensor package (from copper steps, solder, vias or traces under it, or board flex) that bends the tiny silicon structure and shifts  |
| [[MLCC]] | **Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default dec |
| [[MLCC DC bias derating]] | Class 2 MLCCs (X5R/X7R) lose capacitance as DC voltage is applied, often 50-80 % at rated voltage in small packages, because the ferroelectric dielectric's perm |
| [[MLCC cracking]] | Cracks in a ceramic capacitor body from board flex (flex cracks, at the terminations) or thermal shock (from soldering). A cracked MLCC may work at first, then  |
| [[MLCC placement for board flex]] | Layout rules that keep MLCC/ceramic capacitors, especially big ones, out of the places where the board bends most, so they don't get Flex crack/flex crack |
| [[MLCC terminations]] | The metal end caps on each end of a chip capacitor. They connect the internal plates and are the part that gets soldered to the pads. |
| [[MOSFET]] | A voltage-controlled transistor: gate voltage above threshold forms a channel between drain and source with resistance $R_{DS(on)}$. N-channel low-side switches |
| [[Magnetometer]] | Board 1's MEMSIC MMC5983MA 3-axis magnetometer (±8 G = ±800 µT range), I2C address 0x30, axes rotated 90° on the board (handled in firmware). |
| [[Metal whiskers]] | Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors. |
| [[Microstrip impedance]] | The characteristic impedance $Z_0$ of a trace on an outer layer over a ground plane, set by trace width $w$, dielectric height $h$, copper thickness $t$ and εr. |
| [[Mounting holes]] | Holes for screws/standoffs (M3 here), with keepouts so screw heads cannot touch copper. |
| [[Move load switches to the bottom edge]] | Rework option (b) in the Board 1 audit: put the TPS2557 load switches and J_PWR ports at the bottom edge next to the boost, so the 5 V run is short. |
| [[NPTH and PTH]] | **PTH**: plated through-hole (copper barrel, electrical). **NPTH**: non-plated through-hole (mechanical only). |
| [[NTC divider calculation]] | What voltage the charger's TS pin sees across temperature, so the charge window lands where intended. |
| [[NTC temperature window]] | A thermistor (negative temperature coefficient) on the battery, read by the charger's TS pin through a resistor divider, so charging only happens between a cold |
| [[Neck-down]] | A short narrow section where a wide track must enter a small pad at fine pitch. |
| [[Netclass]] | A named set of nets that share routing rules (track width, clearance, via size). |
| [[Optocoupler]] | An **optocoupler** (opto-isolator) is an LED and a phototransistor in one package, facing each other across a clear insulating gap. Current through the LED make |
| [[PCB evidence workflow]] | bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decisi |
| [[PMID capacitor loop]] | In the BQ25622, PMID is the node between the input blocking FET and the high-side switch. The PMID capacitor and the IC's GND pin form the charger's highest-di/ |
| [[Package types]] | The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HT |
| [[Pad size]] | The copper land diameter or shape for a component lead or SMD terminal. |
| [[Parts order]] | The non-PCB purchase list for integrating and building: opto parts, connectors, caps, SD cards, pyro limiter resistors. Prepared around $128 (2026-11-10 review) |
| [[Pick and place file]] | The CPL (component placement list): X, Y, rotation and side for every SMD part, used by the assembly machine. |
| [[Placement by noise and function]] | Placing parts so noisy and sensitive circuits are far apart, each block is next to what it connects to, and cables leave from one edge. |
| [[Power budget]] | A table of every load's typical and peak current on each rail, used to size regulators, switches, traces and batteries. |
| [[Power path charger]] | A battery charger IC that sits **between** the input (USB), the system rail and the battery, so the system can run from USB while the battery charges, or from t |
| [[Power pours]] | Wide copper areas (zones) used for power nets instead of traces, to carry amps with little drop and heat. |
| [[Prepreg and core]] | The two dielectric materials in a multilayer PCB. **Core** is fully cured laminate with copper on both sides; **prepreg** is resin-impregnated glass cloth that  |
| [[Pull-up resistor]] | A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low. |
| [[Pulse power rating]] | How much power a resistor can take for a **short** pulse, given as a curve of power (or energy) against pulse width. For short pulses the element has no time to |
| [[Pyro channel]] | A switched circuit that delivers a controlled current pulse to an igniter. On Board 1 each of two channels is: armed 13 V pyro rail (PYRO_ARMED_12V) → l |
| [[Pyro current limiting resistor]] | A series resistor in a pyro channel that sets the fire current and limits it if the igniter or wiring is shorted. On Board 1 it is **2× Bourns CRM2512-JW-4R7ELF |
| [[RFM96W]] | HopeRF 433 MHz LoRa transceiver module (Semtech SX1276), on an Adafruit-style breakout. |
| [[Reference designator]] | The unique label of each part (R21, U9, C5...). |
| [[Reflection]] | When a fast edge on a transmission line meets a change of impedance, part of it bounces back. The size and sign are set by the reflection coefficient. |
| [[Reflow soldering]] | Melting pre-applied solder paste on all pads at once by heating the whole board through a temperature profile (preheat, soak, reflow peak, cool). |
| [[Release package]] | The output of `tools/kicad_release/release.py`: Gerbers, drill, BOM, position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the relea |
| [[Return current path]] | The path the current takes back to its source. Every signal and power current flows in a loop; the "ground" half of the loop is the return path. |
| [[Right-half-plane zero]] | A feature of boost (and buck-boost) converter dynamics: when the duty cycle increases to raise the output, the output first **drops** (because the switch is on  |
| [[SPI]] | **Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one chip-select per device. The master clocks |
| [[SYNC link Board 1 to box]] | The one-wire time-alignment link from Board 1 (VTVL flight computer) to the [[Static test measurement box\|static test box]]. At the ignition command Board 1 sends a ~10 ms high pulse; the  |
| [[Same-net via to pad spacing]] | A via very close to a pad of the **same** net. Electrically fine; for the fab it can leave no room for a solder-mask dam between them. |
| [[Schottky diode]] | A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode. |
| [[Sensor self-heating]] | A temperature or pressure sensor reading high because nearby parts (or its own dissipation) warm it above the air it is meant to measure. |
| [[Separation of measurement and firing]] | The project-wide rule that the system that **measures** (static test box) never fires anything, and the system that **fires** (Board 1, LC1) shares no conductor |
| [[Shorting plug]] | A plug that shorts the igniter leads together (and often to ground) while the vehicle is handled, so no induced current or static can develop a voltage across t |
| [[Silkscreen]] | The printed ink layer with reference designators, polarity marks, labels and logos. |
| [[Single 2.2 ohm pyro limiter]] | One 2.2 Ω 2512 resistor per pyro channel, as the original Board 1 spec said ("2.2 Ω 3 W pulse 2512"). |
| [[Soft start]] | A converter or switch feature that ramps its output up slowly at turn-on. |
| [[Solder joint fatigue]] | Cracking of solder joints from repeated strain: thermal cycling (different expansion of part and board) or vibration (board flex). |
| [[Solder mask]] | The coloured polymer layer over the copper, with openings only where parts are soldered. |
| [[Solder mask dam]] | The strip of solder mask left between two adjacent openings (also called a web or bridge). |
| [[Solder paste stencil]] | A laser-cut steel sheet with openings matching the SMD pads. Paste is squeegeed through it so every pad gets the right amount before parts are placed and reflow |
| [[Solid ground plane]] | A whole copper layer (or nearly whole) connected to ground with no tracks, slots or splits in it, sitting right under the signal layer. |
| [[Split AGND and DGND planes]] | Cut the ground plane into an analog part and a digital part, joined at one point (often under the ADC). |
| [[Stackup]] | The order, thickness and material of every copper and dielectric layer in a PCB. |
| [[Staking]] | Bonding heavy or tall parts and wires to the board with RTV or epoxy so vibration loads go through the adhesive, not the solder joints. |
| [[Starved thermal relief]] | A thermal relief where fewer spokes than required actually connect, because other copper blocks the rest. |
| [[Surface finish]] | The coating on exposed copper pads that protects them until soldering. Options here: **HASL** (lead-free hot-air solder level, JLC default) and **ENIG** (electr |
| [[Switch node]] | The node between a converter's switch(es) and its inductor (SW). It swings between ground and the input/output voltage at the switching frequency with very fast |
| [[Switching frequency]] | How many times per second a converter switches. Set on the TPS61088 by R_FREQ (270k → about 600 kHz). |
| [[TCAN1042V CAN transceiver]] | TI TCAN1042V, a common CAN FD transceiver, for Board 1. |
| [[TLV62569]] | TI 2 A synchronous buck converter, 2.5-5.5 V in, 0.6 V reference, SOT-23-6. |
| [[TPS2557]] | TI current-limited USB power-distribution load switch, adjustable limit 0.5-5 A via R_ILIM, soft start, fault flag, [[Thermal shutdown\|thermal shutdown]]. |
| [[TPS2557 current limit calculation]] | What R_ILIM sets the TPS2557 port current limits on Board 1, and how wide the min-max band is. |
| [[TPS61088]] | TI 10 A-switch synchronous boost converter, 2.7-12 V in, adjustable output, 200 kHz-2.2 MHz, selectable PFM/forced PWM. |
| [[TVS diode]] | A **transient voltage suppressor**: a large-area avalanche diode that stays off below its standoff voltage and clamps fast above its breakdown, absorbing surges |
| [[Teardrop]] | A tapered copper fillet where a narrow track meets a larger pad or via. |
| [[Teensy 4.1]] | PJRC microcontroller board: NXP i.MX RT1062 Cortex-M7 at 600 MHz, 3.3 V I/O (not 5 V tolerant), microSD, [[Ethernet]] PHY pads (with kit), USB. |
| [[Teensy VIN VUSB pad]] | On the Teensy 4.1, VIN and VUSB are joined by a small cuttable pad. Unless it is cut, whatever is on VIN is also on the USB 5 V line. |
| [[Tented via]] | A via covered by solder mask instead of left with exposed copper. |
| [[Test points]] | Dedicated pads (or hooks) for probing a net with a meter or scope. |
| [[Thermal relief]] | Connecting a pad to a copper pour through a few thin spokes instead of solid copper. |
| [[Thermal relief everywhere]] | Use thermal-relief spokes on every pad connected to a pour, SMD included. |
| [[Thermal resistance]] | How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better. |
| [[Thermal vias]] | An array of plated holes under a part's exposed pad that conducts heat into inner and bottom copper. |
| [[Trace current capacity]] | How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts. |
| [[Trace resistance calculation]] | The resistance and voltage drop of a copper trace or neck. |
| [[Track width]] | The width of a copper trace; sets resistance, current capacity and (on RF) impedance. |
| [[Untented vias per ECSS]] | Leave vias uncovered by solder mask, as ECSS-Q-ST-70-12C prefers for space (no trapped contaminants under mask). |
| [[V-score]] | A V-shaped groove cut partway through the top and bottom of a PCB panel along a straight line, so the boards can be snapped apart after assembly. Also called a  |
| [[Via]] | A plated hole that connects copper on different layers. Described by drill (hole) diameter and pad (ring) diameter, e.g. 0.6/0.3 mm. |
| [[Via fence]] | A row of ground vias along both sides of an RF trace, stitching the side copper to the plane. |
| [[Via in pad]] | A via placed inside an SMD pad. |
| [[Via inductance]] | The small series inductance of a via barrel, roughly $L \approx 0.2\,h[\ln(4h/d)+1]$ nH with $h$ and $d$ in mm. |
| [[Vias per amp]] | A rule of thumb (TI SLVA773): use about one standard via per amp when a high current changes layers. |
| [[Voltage divider]] | Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$. |
| [[Warpage]] | A board that stays bowed or twisted with no load on it. IPC calls it **bow and twist**. Different from Board flex, which springs back when the load goes awa |
| [[X7R and X5R dielectrics]] | Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High permittivity, but lose capacitance with DC bias and age logarithmically. |
| [[XAL4020-102]] | Coilcraft 1.0 µH shielded power inductor, Isat 8.7 A (30 % drop). |
| [[igniter]] | The **initiator** (e-match, igniter) is a small bridgewire coated in pyrogenic compound. Enough current heats the wire past the compound's ignition temperature  |
