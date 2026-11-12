---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
boards:
  - "[[Carrier v3]]"
---

# MOC Carrier v3

> [!tip] Everything that applies to [[Carrier v3]]: concepts, parts, calculations and alternatives. Its records are listed in the record MOCs and on the board note itself.

| Note | What it is |
|---|---|
| [[4-layer carrier board]] | Make carrier v3 a 4-layer board with internal ground and power planes. |
| [[ADP7118 low-noise LDO]] | An ultra-low-noise, high-PSRR LDO class (e.g. ADI ADP7118) for the carrier's analog 5 V rail. |
| [[ADS1220]] | TI's 24-bit delta-sigma ADC with a PGA (gain 1-128), two differential or four single-ended inputs, external reference inputs and SPI. The [[Static test measurement box\|static test box]] uses t |
| [[Analog and digital supply split]] | Feeding sensitive analog parts from a filtered branch of a rail ([[Board 1]] 3V3_A via a ferrite) or from a separate low-noise regulator (carrier +5VA via LP2985),  |
| [[Analog and digital zoning]] | Separating analog and digital circuits by **placement** on the board (different regions) while keeping one shared, unsplit ground. |
| [[Annular ring]] | The copper ring left around a drilled hole: $(D_{pad} - D_{hole})/2$. |
| [[Anti-alias filter]] | A low-pass filter in front of an ADC that removes frequencies above half the sample rate, which would otherwise fold back as false low-frequency signals. |
| [[Autorouter blind spots]] | What an autorouter (Freerouting here) does not know: [[Hot loop\|hot loops]], return paths, analog criticality, current capacity, thermal, mechanical stress. |
| [[BOM]] | The **bill of materials**: every part, its quantity, [[Reference designator\|reference designators]], value, footprint and an orderable part number. |
| [[Board outline]] | The Edge.Cuts shape of the PCB: what the fab routes out. |
| [[Bring-up procedure]] | The first power-on and test sequence for a new board, step by step, measuring before trusting. |
| [[Bulk capacitance]] | Larger capacitors (µF to mF) on a rail that hold up the voltage during slower load steps and supply the low-frequency part of a converter's ripple current. |
| [[CRC32]] | A 32-bit **cyclic redundancy check**: the remainder of dividing the message (as a polynomial over GF(2)) by a fixed generator polynomial. The receiver recompute |
| [[Chassis bond]] | A deliberate connection between a circuit's ground and the metal enclosure or frame (chassis). It sets where the enclosure's potential sits and gives fault and  |
| [[Chip select]] | The active-low line that tells one SPI device "you are being addressed". Every other device on the bus must ignore the clock and release MISO. |
| [[Clearance]] | The minimum distance between copper of different nets. |
| [[Cold-junction compensation]] | Correcting a thermocouple reading for the temperature of the point where its wires join the copper circuit, which is measured separately. |
| [[Common impedance coupling]] | Interference that happens because two circuits **share a conductor** (a ground wire, a plane neck, a via): one circuit's current through that shared impedance b |
| [[Common-mode voltage]] | The **average** voltage of a differential pair relative to ground, $V_{CM} = (V_+ + V_-)/2$, as opposed to the **difference** $V_+ - V_-$ that carries the signa |
| [[Continuous integration]] | GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official KiCad 10.0.8 Docker image (same ver |
| [[Copper pour]] | A zone that fills empty board area with copper of one net (usually GND), with clearance to other nets. |
| [[Courtyard]] | The [[Keepout rule area\|keep-out]] outline around a footprint that no other part's courtyard may overlap. |
| [[Critical analog track]] | A trace carrying a low-amplitude, high-resolution analog signal. ECSS 70-12C calls these "highly critical": ground plane, minimum length, one layer, minimal via |
| [[Crosstalk]] | Unwanted signal transfer between neighbouring traces, capacitive and inductive. |
| [[Custom design rules]] | A KiCad `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass clearances, minimum spoke counts, hole-to-edge distances. |
| [[DRC]] | **Design rule check**: KiCad compares the board against its rules (clearance, track width, annular ring, courtyards, unconnected items, zone fills, thermal reli |
| [[Decoupling capacitor]] | A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the  |
| [[Delta-sigma ADC]] | An ADC that samples very fast with a 1-bit (or few-bit) quantiser in a feedback loop and gets resolution by digital filtering and decimation. |
| [[Derating]] | Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 re |
| [[Differential signal]] | A signal carried as the difference between two wires, so noise that hits both equally (common mode) cancels. |
| [[Drill file]] | The Excellon file listing every hole: position, diameter and whether it is plated (PTH) or not (NPTH). |
| [[Edge clearance]] | Distance from copper to the board edge. |
| [[Electrochemical migration]] | **ECM**: metal ions dissolving at one conductor and depositing as dendrites toward another across a board *surface*, in the presence of moisture, bias and ionic |
| [[Ethernet]] | Wired 10/100 Mbit networking over twisted pairs, with a transformer ("magnetics") at each end of every link. |
| [[Executed vs proposed checks]] | A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `ev |
| [[FNIRSI 2C53T scope]] | bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail. |
| [[FR-4]] | The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C. |
| [[Floating input]] | A logic or ADC input that is connected to nothing (or to a high-impedance source that is off). Its voltage drifts with leakage and coupled noise, so it reads ga |
| [[Footprint]] | The PCB land pattern of a part: pads, holes, silk, courtyard and fab outline. |
| [[Freerouting]] | An open-source Java autorouter that reads a Specctra DSN file exported from KiCad and writes a SES session file back. |
| [[Galvanic isolation]] | **Galvanic isolation** means two circuits exchange a signal or power with **no conductive path** between them: the information crosses as light (optocoupler), a |
| [[Gate status]] | The per-board table of Gates 1-7 with state and blocker. Carrier v3 (2026-11-08): no gate closed; Gate 4 routed with DRC 0/0; Gate 5 draft outputs only. Board 1 |
| [[Geometry checks script]] | Python scripts that read the `.kicad_pcb` S-expression directly and measure things DRC does not: trace lengths of critical nets, layers and vias used, fill frac |
| [[Gerber files]] | The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, solder mask, silkscreen, paste and outline. The fab plots them dire |
| [[Grid router]] | The small A*/maze router written for carrier v3 (`tools_routing/router3.py`) with line-of-sight smoothing, used instead of Freerouting. |
| [[Ground loop]] | A **ground loop** forms when two pieces of equipment are joined by more than one ground path (for example a signal cable's ground and a USB or mains ground). Th |
| [[HASL]] | Hot-air solder levelling: the board is dipped in molten (lead-free) solder and excess blown off with hot air knives. |
| [[Hand soldering]] | Soldering parts one at a time with an iron. The carrier boards are designed for it: through-hole wherever possible, only three SMD parts (LP2985 SOT-23-5, BAT54 |
| [[Hatched copper pours]] | Pours made of a crosshatch grid instead of solid copper. |
| [[Hold-up capacitor]] | A large capacitor meant to keep a system alive briefly through a supply drop (e.g. while writing a file before shutdown). |
| [[IPC classes]] | IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aer |
| [[Inrush current]] | The current spike when a discharged capacitor is suddenly connected to a supply: $i = C\,dv/dt$, limited only by source and wiring resistance. |
| [[Isolation clearance]] | Extra copper spacing between two circuits that must never connect, such as Board 1 ground and the box ground on the carrier. |
| [[JLC DFM]] | JLC's web-based design-for-manufacture checker (JLCDFM): upload Gerbers, get a report of "danger" and "warning" items against their process. |
| [[JLC capabilities]] | JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, annular ring, via-to-via, copper-to-edge, silkscreen size and slot widt |
| [[Junction temperature]] | The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$. |
| [[KiCad 7 versus KiCad 10]] | The cloud container has KiCad 7; bro's PC and CI use KiCad 10.0.8. They differ in DRC checks, zone fill, teardrop tools and file format. |
| [[KiCad hotkeys]] | The PCB editor shortcuts used in the walkthroughs. |
| [[LC1 UDP link]] | The Ethernet/UDP protocol between the static test box and the [[LC1\|launch controller]] LC1 (draft v0.2, 2026-11-12). The box broadcasts thrust and pressure on **po |
| [[LDO]] | A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low drop |
| [[LDO dissipation calculation]] | How hot the carrier's LP2985 analog regulator runs. |
| [[LP2985]] | TI 150 mA low-noise, low-dropout regulator, SOT-23-5, fixed output (5.0 V version here). |
| [[Li-ion 2S pack]] | Two lithium-ion cells in series (2S), 6.0-8.4 V, nominal 7.2-7.4 V. LC1 uses a 2S1P 18650 pack (assumed 2.9 Ah minimum). |
| [[Library source check]] | `tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.cs |
| [[Load cell]] | A metal beam with four **strain gauges** bonded to it and wired as a Wheatstone bridge. Force bends the beam, the gauges stretch or compress, their resistan |
| [[Load cell counts per kg derivation]] | What the bench slope of about 20,800 counts/kg means electrically, and what full scale it implies. |
| [[Long shielded pair to the ADS1220]] | Keep the ADS1220 module next to the Teensy and run the load-cell signal to it as a long (shielded or guarded) pair. |
| [[Loop inductance]] | The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the  |
| [[MAX31856]] | Analog Devices thermocouple-to-digital converter with cold-junction compensation, fault detection and SPI. Four Adafruit-style breakouts are on the carrier. |
| [[MLCC]] | **Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default dec |
| [[Metal whiskers]] | Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors. |
| [[Mounting holes]] | Holes for screws/standoffs (M3 here), with keepouts so screw heads cannot touch copper. |
| [[NPTH and PTH]] | **PTH**: plated through-hole (copper barrel, electrical). **NPTH**: non-plated through-hole (mechanical only). |
| [[Netclass]] | A named set of nets that share routing rules (track width, clearance, via size). |
| [[Optocoupler]] | An **optocoupler** (opto-isolator) is an LED and a phototransistor in one package, facing each other across a clear insulating gap. Current through the LED make |
| [[PCB evidence workflow]] | bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decisi |
| [[Package types]] | The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HT |
| [[Pad size]] | The copper land diameter or shape for a component lead or SMD terminal. |
| [[Parts order]] | The non-PCB purchase list for integrating and building: opto parts, connectors, caps, SD cards, [[Pyro current limiting resistor\|pyro limiter]] resistors. Prepared around $128 (2026-11-10 review) |
| [[Placement by noise and function]] | Placing parts so noisy and sensitive circuits are far apart, each block is next to what it connects to, and cables leave from one edge. |
| [[Plane splits]] | Gaps or slots that divide a ground (or power) plane into separate regions. |
| [[Pressure transducer]] | A 5 V-powered sensor with a 0.5-4.5 V ratiometric output for 0-80 psi (per the parts sheet; exact model and range not verified). It measures chamber or feed pre |
| [[Programmable gain amplifier]] | An amplifier inside an ADC whose gain is set by a register (ADS1220: 1 to 128), used to stretch a small signal over the ADC's full range. |
| [[Pull-up resistor]] | A resistor from a signal to the supply that sets a defined **high** level when nothing drives the line; a **pull-down** goes to ground and sets a defined low. |
| [[Ratiometric measurement]] | Measuring a sensor against the **same** voltage that powers it, so supply changes cancel out of the result. |
| [[Release package]] | The output of `tools/kicad_release/release.py`: Gerbers, drill, BOM, position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the relea |
| [[Return current path]] | The path the current takes back to its source. Every signal and power current flows in a loop; the "ground" half of the loop is the return path. |
| [[SPI]] | **Serial Peripheral Interface**: a synchronous bus with a clock (SCK), data out (MOSI/SDO), data in (MISO/SDI) and one chip-select per device. The master clocks |
| [[SYNC link Board 1 to box]] | The one-wire time-alignment link from Board 1 ([[VTVL avionics system\|VTVL]] flight computer) to the static test box. At the ignition command Board 1 sends a ~10 ms high pulse; the  |
| [[Schottky OR diode]] | A Schottky diode in series with an alternative supply so that it can feed a rail without being back-fed (a "diode-OR"). |
| [[Schottky diode]] | A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode. |
| [[Sensor self-heating]] | A temperature or pressure sensor reading high because nearby parts (or its own dissipation) warm it above the air it is meant to measure. |
| [[Separation of measurement and firing]] | The project-wide rule that the system that **measures** (static test box) never fires anything, and the system that **fires** (Board 1, LC1) shares no conductor |
| [[Silkscreen]] | The printed ink layer with reference designators, polarity marks, labels and logos. |
| [[Slivers]] | Very thin copper or solder-mask features that can peel or break off during fabrication. |
| [[Solder mask]] | The coloured polymer layer over the copper, with openings only where parts are soldered. |
| [[Solid ground plane]] | A whole copper layer (or nearly whole) connected to ground with no tracks, slots or splits in it, sitting right under the signal layer. |
| [[Split AGND and DGND planes]] | Cut the ground plane into an analog part and a digital part, joined at one point (often under the ADC). |
| [[Stackup]] | The order, thickness and material of every copper and dielectric layer in a PCB. |
| [[Starved thermal relief]] | A thermal relief where fewer spokes than required actually connect, because other copper blocks the rest. |
| [[Static IP addressing]] | Each device is given a fixed IP address by hand instead of asking a DHCP server. On the test stand there is no router, so a static scheme is the only one that a |
| [[Static test box prototype stages]] | The breadboard prototype plan for the static test box, P1-P7, that came before the carrier boards. |
| [[Strain gauge]] | A resistive foil sensor whose resistance changes in proportion to strain: $\Delta R / R = GF\,\varepsilon$. |
| [[Surface finish]] | The coating on exposed copper pads that protects them until soldering. Options here: **HASL** (lead-free hot-air solder level, JLC default) and **[[ENIG]]** (electr |
| [[Tare and calibration]] | **Tare** subtracts the zero-load reading; **calibration** finds the slope (counts per newton) from known weights. Together: $F = (\text{counts} - \text{tare})/k |
| [[Teensy 4.1]] | PJRC microcontroller board: NXP i.MX RT1062 Cortex-M7 at 600 MHz, 3.3 V I/O (not 5 V tolerant), microSD, Ethernet PHY pads (with kit), USB. |
| [[Teensy VIN VUSB pad]] | On the Teensy 4.1, VIN and VUSB are joined by a small cuttable pad. Unless it is cut, whatever is on VIN is also on the USB 5 V line. |
| [[Tented via]] | A via covered by solder mask instead of left with exposed copper. |
| [[Test points]] | Dedicated pads (or hooks) for probing a net with a meter or scope. |
| [[Thermal relief]] | Connecting a pad to a copper pour through a few thin spokes instead of solid copper. |
| [[Thermal relief everywhere]] | Use thermal-relief spokes on every pad connected to a pour, SMD included. |
| [[Thermal resistance]] | How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better. |
| [[Thermocouple]] | Two dissimilar metal wires joined at a hot junction. A temperature difference along the wires makes a small voltage (Seebeck effect, about 41 µV/°C for type K). |
| [[Trace current capacity]] | How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts. |
| [[Track width]] | The width of a copper trace; sets resistance, current capacity and (on RF) impedance. |
| [[Untented vias per ECSS]] | Leave vias uncovered by solder mask, as ECSS-Q-ST-70-12C prefers for space (no trapped contaminants under mask). |
| [[Via]] | A plated hole that connects copper on different layers. Described by drill (hole) diameter and pad (ring) diameter, e.g. 0.6/0.3 mm. |
| [[Voltage divider]] | Two resistors in series across a voltage; the midpoint is a fixed fraction of it: $V_{out} = V_{in} R_2/(R_1+R_2)$. |
| [[Wheatstone bridge]] | Four resistors in a diamond, excited across one diagonal and read across the other. When balanced the output is zero; any small change in one arm gives an outpu |
| [[X7R and X5R dielectrics]] | Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High [[Dielectric constant\|permittivity]], but lose capacitance with [[MLCC DC bias derating\|DC bias]] and age logarithmically. |
