from core import C
F = '20 Concepts/Fabrication and assembly'
FC = '20 Concepts/Components'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('Gerber files', F, r'''The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, solder mask, silkscreen, paste and outline. The fab plots them directly.''',
how=['KiCad (or `kicad-cli pcb export gerbers`) writes one file per layer.', 'A drill file (Excellon) gives hole positions and sizes separately ([[Drill file]]).', 'They are zipped and uploaded; JLC renders them and runs DFM checks.'],
why=['The fab never sees your KiCad project, only these files, so they *are* the design as built.', 'A release must be the exact zip that passed checks: Board 1 order spec names `vtvl_board1_r35_kicad10_gerbers_UNAPPROVED.zip` (later superseded by r36 because r35 had off-board drill holes).', 'CI regenerates Gerbers on every push so they are always downloadable ([[Continuous integration]]).'],
used='Board 1 fab/REV-B_r35, r36 in PR #4; carrier v3; LC1 via `tools/kicad_release`.',
fails='Exporting from a stale copy or wrong revision → the fab makes the wrong board. Missing outline layer → fab rejects or guesses.',
sources=['GSFC-STD-8001 QA requirements for PCBs'],
see=['Drill file', 'JLC DFM', 'Release package', 'BOM', 'Pick and place file'], tags=['fab'], aliases=['Gerbers', 'Gerber', 'gerber zip'], boards=[B1, CV, LC])

C('Drill file', F, r'''The Excellon file listing every hole: position, diameter and whether it is plated (PTH) or not (NPTH).''',
how=['Exported alongside the Gerbers.', 'PTH and NPTH are often separate files.', 'Slots are routed paths, flagged by JLC if narrower than its minimum (0.6 mm USB-C slots on Board 1).'],
why=['Holes are drilled before plating, so a wrong flag gives plated holes where you wanted insulation or vice versa.', 'Board 1 r35 had **off-board drill holes**, which is why r35 must not be ordered (see board1-r36 review).', 'Hole positions are checked against the outline by the geometry script.'],
used='Board 1 r36; NPTH wire-relief holes on the XT30 pigtails ([[B1 FND-024|FND-024]]).',
see=['Gerber files', 'NPTH and PTH', 'Board outline', 'Geometry checks script'], tags=['fab'], aliases=['Excellon', 'drill files', 'drill holes'], boards=[B1, CV, LC])

C('BOM', F, r'''The **bill of materials**: every part, its quantity, reference designators, value, footprint and an orderable part number.''',
how=['Generated from the schematic symbols\' fields.', 'For assembly, each line maps to an LCSC/JLC part number.', 'For hand assembly, it is the shopping list and the kitting sheet.'],
why=['A BOM line without a voltage rating or dielectric is not orderable correctly: Board 1 FND-013 found most capacitors listed only as "22u 1206".', 'LC1 writes the voltage derating into each capacitor\'s spec in design.py and bom.csv ([[LC1 DEC-022|DEC-022]]).', 'Stock decides parts: LC1 swapped TLV3201 (no stock until 2027-02), the 1 µF film cap and the 2.9 A ferrite for in-stock parts.'],
used='Board 1 BOM (181 parts), carrier v3 BOM (3 SMD parts only, SYS-004), LC1 lc1/bom/bom.csv.',
see=['Derating', 'MLCC DC bias derating', 'Reference designator', 'Pick and place file', 'Parts order'], tags=['fab', 'process'], aliases=['bill of materials', 'bom.csv'], boards=[B1, CV, LC])

C('Pick and place file', F, r'''The CPL (component placement list): X, Y, rotation and side for every SMD part, used by the assembly machine.''',
how=['Exported from KiCad\'s footprint positions.', 'JLC matches it to the BOM by reference designator.', 'Rotations often need correcting per library because footprint zero-orientation conventions differ.'],
why=['Wrong rotation = a diode or IC placed backwards, which DRC cannot catch.', 'Board 1 orders "+SMT Stencil" only, so bro places parts by hand and the CPL is a reference, not a machine input.', 'Pin-1 marks on silk (e.g. MMC5983MA dot on pad 1) are the human version of the CPL.'],
see=['BOM', 'Gerber files', 'Hand soldering', 'Solder paste stencil'], tags=['fab'], aliases=['CPL', 'centroid file', 'pick-and-place'], boards=[B1, LC])

C('Solder paste stencil', F, r'''A laser-cut steel sheet with openings matching the SMD pads. Paste is squeegeed through it so every pad gets the right amount before parts are placed and reflowed.''',
how=['Made from the paste layer Gerber.', 'Paste volume is set by opening area times stencil thickness.', 'Large thermal pads use windowpaned openings so the part does not float.'],
why=['Fine-pitch LGA/QFN parts (BMI088, BMP581, BQ25622, TPS61088) cannot be hand-soldered reliably with an iron.', 'A stencil plus hot plate gives repeatable joints.', 'It works best on a flat finish, one reason ENIG was chosen ([[Surface finish]]).'],
used='Board 1 order includes +SMT Stencil.',
see=['Hand soldering', 'Surface finish', 'Reflow soldering'], tags=['fab', 'assembly'], aliases=['stencil', 'SMT stencil', 'solder paste'], boards=[B1])

C('Reflow soldering', F, r'''Melting pre-applied solder paste on all pads at once by heating the whole board through a temperature profile (preheat, soak, reflow peak, cool).''',
how=['Preheat evaporates solvents and activates flux.', 'Peak (about 240-250 °C for lead-free) melts the solder; surface tension self-aligns parts.', 'Controlled cooling forms the joints without thermal shock.'],
why=['Hot-plate reflow is how bro will assemble Board 1.', 'Too fast cooling or local heating cracks MLCCs ([[MLCC cracking]]).', 'So the bring-up rules say preheat with the board, cool naturally (≤ 2-3 °C/s, no fan).'],
used='Board 1 FND-022 assembly rules.',
sources=['Teverovsky Cracking problems in low-voltage chip ceramic capacitors', 'ECSS-Q-ST-70-61C High reliability assembly'],
see=['Hand soldering', 'MLCC cracking', 'Solder paste stencil'], tags=['assembly'], aliases=['reflow', 'hot plate', 'hot-plate reflow'], boards=[B1])

C('Hand soldering', F, r'''Soldering parts one at a time with an iron. The carrier boards are designed for it: through-hole wherever possible, only three SMD parts (LP2985 SOT-23-5, BAT54S SOT-23, JST-GH).''',
how=['Heat the pad and lead together, feed solder to the joint, not the iron.', 'For SMD caps, heat the pad, not the capacitor body (≤ 30 W iron).', 'Clean flux with IPA afterwards.'],
why=['bro assembles the boards himself.', 'An iron on an MLCC body is a classic crack initiator; residual flux drives electrochemical migration ([[Electrochemical migration]]).', 'ECSS-Q-ST-70-61 sets the high-reliability rules; the project takes the practical subset.'],
used='Carrier v3 SYS-004; Board 1 FND-022 rules; bench lesson: solder headers, don\'t use loose jumpers.',
sources=['ECSS-Q-ST-70-61C High reliability assembly', 'Teverovsky Cracking problems in low-voltage chip ceramic capacitors'],
see=['MLCC cracking', 'Reflow soldering', 'Staking', 'Electrochemical migration'], tags=['assembly'], aliases=['hand assembly', 'hand-soldering', 'soldering iron'], boards=[CV, B1])

C('Staking', F, r'''Bonding heavy or tall parts and wires to the board with RTV or epoxy so vibration loads go through the adhesive, not the solder joints.''',
how=['Apply adhesive between the part body and the board, or around a wire at the board edge.', 'It stiffens the mass-spring system and raises its resonance.', 'Strain relief keeps cable pull off the pads.'],
why=['ECSS-Q-ST-70-61 calls for staking parts above a mass threshold.', 'The NASA SpaceCube analysis shows solder-joint fatigue is driven by board flex near heavy parts.', 'A VTVL vehicle and a static fire stand both vibrate hard; Board 1\'s Teensy and radio sit in friction sockets that would walk out (FND-015).'],
used='Board 1: stake XT30 pigtails, screw terminals, L1/L_BOOST1; plan a socket hold-down for the Teensy and radio.',
sources=['ECSS-Q-ST-70-61C High reliability assembly', 'NASA SpaceCube life cycle analysis (physics of failure)'],
see=['Solder joint fatigue', 'Hand soldering'], tags=['assembly', 'reliability'], aliases=['RTV staking', 'strain relief', 'stake'], boards=[B1])

C('Solder joint fatigue', F, r'''Cracking of solder joints from repeated strain: thermal cycling (different expansion of part and board) or vibration (board flex).''',
how=['Each cycle plastically deforms the solder a little.', 'Damage accumulates (Coffin-Manson for thermal, Basquin/Miner for vibration).', 'A crack grows until the joint opens, often intermittently first.'],
why=['It is the dominant hardware wear-out mechanism in the SpaceCube life-cycle analysis.', 'Heavy parts near the board centre see the most flex.', 'It is why heavy parts are staked and boards get four mounting holes with standoffs.'],
math=r'''Coffin-Manson: $N_f = C\,(\Delta\varepsilon_p)^{-n}$, $n \approx 2$. Miner's rule: failure when $\sum n_i/N_i = 1$.''',
sources=['NASA SpaceCube life cycle analysis (physics of failure)'],
see=['Staking', 'Mounting holes', 'MLCC cracking'], tags=['reliability'], aliases=['joint fatigue', 'Coffin-Manson'], boards=[B1])

C('Surface finish', F, r'''The coating on exposed copper pads that protects them until soldering. Options here: **HASL** (lead-free hot-air solder level, JLC default) and **ENIG** (electroless nickel, immersion gold). Board 1 chose ENIG (bro's call, logged).''',
how=['HASL dips the board in solder and blows off the excess: cheap, robust, but leaves uneven domes.', 'ENIG plates nickel (the solderable barrier) then a thin gold layer that keeps it from oxidising; it is flat.', 'The gold dissolves into the solder; the joint forms on the nickel.'],
why=['Uneven HASL domes on fine-pitch LGA/QFN pads (BMI088, BMP581, MMC5983, BQ25622, TPS61088) under a stencil cause opens and tilts ([[B1 FND-021|FND-021]]).', 'ENIG\'s risk is "black pad": corroded nickel from a bad plating bath makes brittle joints ([[Black pad]]).', 'Sood\'s reliability papers frame this trade; the flat finish won for a sensor-dense board.'],
used='Board 1: ENIG. Carrier v3: through-hole hand assembly, HASL fine.',
sources=['Sood Building reliable PCBs lessons learned', 'Sood PCB quality metrics that drive reliability'],
see=['ENIG', 'HASL', 'Black pad', 'Solder paste stencil'], tags=['fab'], aliases=['finish', 'surface finishes'], boards=[B1, CV, LC])

C('ENIG', F, r'''Electroless nickel / immersion gold surface finish: about 3-6 µm Ni under 0.05-0.1 µm Au. Flat, solderable, good shelf life.''',
how=['Nickel is deposited chemically (no current) on copper.', 'Immersion gold displaces a thin layer of nickel atoms.', 'At soldering, gold dissolves and solder bonds to nickel.'],
why=['Flat pads for fine-pitch stencil printing.', 'Chosen for Board 1 at order.', 'Costs more than HASL and has a process-control risk (black pad).'],
see=['Surface finish', 'Black pad', 'HASL'], tags=['fab'], aliases=['electroless nickel immersion gold'], boards=[B1])

C('HASL', F, r'''Hot-air solder levelling: the board is dipped in molten (lead-free) solder and excess blown off with hot air knives.''',
how=['Solder wets all exposed copper.', 'Air knives level it, imperfectly.', 'The result is a solder-coated pad with a domed profile.'],
why=['Cheapest and most robust finish; JLC default.', 'Fine for through-hole and coarse SMD (carrier v3).', 'Domes cause problems on fine-pitch LGA/QFN.'],
see=['Surface finish', 'ENIG'], tags=['fab'], aliases=['lead-free HASL', 'hot air solder levelling'], boards=[B1, CV])

C('Black pad', F, r'''An ENIG defect: during immersion gold, the nickel is over-corroded, leaving a dark, phosphorus-rich layer that solder wets poorly. Joints look fine but fracture under low stress.''',
how=['Immersion gold is a displacement reaction that attacks nickel.', 'Poor bath control lets it attack nickel grain boundaries aggressively.', 'The joint forms on a weak layer and fails brittle.'],
why=['It is the main reason not to pick ENIG blindly.', 'It is a fab process issue you cannot see on delivery.', 'For a hobby board from a large fab the risk is low compared with HASL opens on LGA parts.'],
sources=['Sood Building reliable PCBs lessons learned'],
see=['ENIG', 'Surface finish'], tags=['fab', 'reliability'], aliases=['black-pad'], boards=[B1])

C('Conductive anodic filament', F, r'''**CAF**: copper filaments that grow inside the laminate along glass fibres between two conductors at different voltages (usually closely spaced vias), eventually shorting them.''',
how=['Drilling cracks the resin-glass bond, leaving a path along a fibre.', 'Moisture and bias drive copper ions from the anode along that path.', 'The filament grows until it bridges to the cathode.'],
why=['Coarse glass weaves like 7628 have bigger fibre bundles and more risk.', 'Risk scales with voltage and inverse spacing.', 'Board 1 max is about 13 V on the pyro nets with hole spacing ≥ DRC, so it was accepted as low risk ([[B1 FND-023|FND-023]]).'],
sources=['Sood Building reliable PCBs lessons learned', 'Sood PCB quality metrics that drive reliability'],
see=['Electrochemical migration', 'FR-4', 'JLC04161H-7628 stackup'], tags=['reliability', 'fab'], aliases=['CAF'], boards=[B1])

C('Electrochemical migration', F, r'''**ECM**: metal ions dissolving at one conductor and depositing as dendrites toward another across a board *surface*, in the presence of moisture, bias and ionic contamination (often flux residue).''',
how=['Moisture plus ionic residue forms an electrolyte film.', 'Bias dissolves metal at the anode.', 'Ions plate out at the cathode as dendrites that grow back to the anode.'],
why=['Residual flux from hand soldering is the main contaminant.', 'Hence "clean flux with IPA after soldering" in the Board 1 assembly rules.', 'Outdoor use in a closed case in the sun makes condensation likely.'],
sources=['Sood Building reliable PCBs lessons learned'],
see=['Conductive anodic filament', 'Hand soldering', 'Metal whiskers'], tags=['reliability'], aliases=['ECM', 'dendrites', 'dendritic growth'], boards=[B1, CV])

C('Metal whiskers', F, r'''Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors.''',
how=['Compressive stress in the plating (from intermetallic growth, scratches, bending) is relieved by extruding a filament.', 'Pure tin finishes are most prone.', 'Whiskers can grow mm long over years.'],
why=['NASA\'s whisker appreciation paper documents satellite failures from them.', 'Lead-free finishes raised the risk.', 'For this project: a background risk, reviewed and recorded as not applicable to design rules.'],
sources=['NASA The art of metal whisker appreciation'],
see=['Electrochemical migration', 'Surface finish'], tags=['reliability'], aliases=['tin whiskers', 'whiskers'], boards=[B1, CV, LC])

C('FR-4', F, r'''The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C.''',
how=['Glass cloth (style 7628, 2116, 1080...) is impregnated with resin.', 'Cured sheets are cores; partly cured sheets are prepreg, used to bond layers.', 'Its dielectric constant sets impedance; its glass weave sets CAF and skew risk.'],
why=['Cheap, strong and good enough to a few GHz.', 'Its $\\varepsilon_r$ (4.4 used for JLC 7628 prepreg) sets the GPS trace width.', 'Its thermal conductivity is poor (~0.3 W/m·K), so copper and vias do the heat spreading.'],
see=['Prepreg and core', 'Dielectric constant', 'JLC04161H-7628 stackup', 'Conductive anodic filament'], tags=['fab', 'material'], aliases=['FR4', 'laminate'], boards=[B1, CV, LC])

C('IPC classes', F, r'''IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aerospace). They set workmanship and acceptance criteria.''',
how=['A class sets minimum annular ring, plating thickness, solder fillet requirements.', 'Fabs quote Class 2 by default (JLC).', 'Space standards (ECSS, NASA-STD-8739) go beyond Class 3.'],
why=['The project reads ECSS and NASA documents as rationale, not as compliance targets.', 'Ordering at Class 2 from JLC is a known, documented gap versus space practice.', 'Where a rule is cheap (teardrops, tented vias decisions, MLCC size limits) the project adopts it anyway.'],
see=['JLC capabilities', 'GSFC-STD-8001 QA requirements for PCBs'], tags=['standards', 'fab'], aliases=['IPC Class 2', 'IPC Class 3', 'IPC-6012'], boards=[B1, CV, LC])

C('JLC capabilities', F, r'''JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, annular ring, via-to-via, copper-to-edge, silkscreen size and slot widths.''',
how=['Published as a capabilities table on their website.', '`tools/jlc_precheck` encodes the limits that matter and checks every push in CI.', 'Board rules (LC1 DEC-012): 0.15 mm minimum clearance and track, 0.3 mm minimum hole.'],
why=['JLC has no public DFM API, so a local check catches capability hits before the one web upload per release candidate.', 'Designing at the limit invites yield problems; designing comfortably inside it is free on these boards.', 'Some flags are expected (stock footprints, same-net features) and get explained, not fixed.'],
used='All three boards (CI jlc_precheck).',
see=['JLC DFM', 'Custom design rules', 'Continuous integration'], tags=['fab'], aliases=['JLC limits', 'JLCPCB capabilities', 'JLC standard capability'], boards=[B1, CV, LC])

C('JLC DFM', F, r'''JLC's web-based design-for-manufacture checker (JLCDFM): upload Gerbers, get a report of "danger" and "warning" items against their process.''',
how=['bro uploads the release-candidate zip.', 'The report flags spacing, mask bridges, silk on pads/holes, slot widths, via-to-pad distances.', 'Each item is fixed or explained in a finding row with evidence (own geometry check scripts).'],
why=['It is the last word on what the fab will accept.', 'It is upload-only (no API), so the CI precheck exists to make it one upload per candidate.', 'Board 1 r34 report → 15 vias moved, 43 labels moved (CHG-006); r36 report → all danger rows explained as same-net or stock-footprint features (FND-031).'],
used='Board 1 FND-020, FND-031; carrier v3 jlcdfm_r1/r2 2026-11-08.',
see=['JLC capabilities', 'Same-net via to pad spacing', 'Silkscreen', 'Geometry checks script', 'B1 FND-020', 'B1 FND-031'],
tags=['fab', 'process'], aliases=['JLCDFM', 'DFM', 'design for manufacture', 'DFM report'], boards=[B1, CV, LC])

C('Parts order', F, r'''The non-PCB purchase list for integrating and building: opto parts, connectors, caps, SD cards, pyro limiter resistors. Prepared around $128 (2026-11-10 review), waiting on bro.''',
how=['Collected from each thread\'s "to order" lists.', 'Each part is checked for stock and price before stating it (bro\'s standing preference).', 'Stock that cannot be read (Digi-Key JavaScript pages) is marked unverified.'],
why=['Integration needs 2× PC817C, 1× SM02B-GHS-TB, 1× 10 nF disc cap, maybe a 3rd SD card.', 'Board 1 needs CRM2512-JW-4R7ELF stock confirmed.', 'Claude never orders: spending is bro\'s call.'],
see=['BOM', 'Optocoupler', 'Pyro current limiting resistor'], tags=['process'], aliases=['order list', 'parts list'], boards=[B1, CV, LC])

# ---------------- components ----------------
C('MLCC', FC, r'''**Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default decoupling and bulk capacitor on all three boards.''',
how=['Capacitance $C = \\varepsilon_0\\varepsilon_r N A/d$ grows with layer count and permittivity.', 'Class 1 dielectrics (C0G) are stable; Class 2 (X5R, X7R) give much more capacitance but lose it with voltage, temperature and age.', 'Very low ESR/ESL makes them ideal for fast decoupling.'],
why=['Small, cheap and fast, which switching converters need.', 'But Class 2 parts lose a large fraction of capacitance at DC bias ([[MLCC DC bias derating]]) and crack under flex ([[MLCC cracking]]).', 'So every MLCC needs a voltage, dielectric and size chosen deliberately, which Board 1 originally lacked (FND-013).'],
math=r'''$$C = \frac{\varepsilon_0 \varepsilon_r N A}{d}$$ Thinner layers $d$ give more C but higher field $E = V/d$, which is exactly what drives DC-bias loss and breakdown.''',
used='All boards. Board 1: no MLCC 1210 or larger (cracking rule); biggest are 1206 boost caps. LC1: every ceramic at ≤ 50 % of rating ([[LC1 DEC-022|DEC-022]]); C28 is a 1210 C0G (stability over crack size).',
sources=['Teverovsky Cracking problems in low-voltage chip ceramic capacitors', 'KEMET C0G MLCC catalog'],
see=['MLCC DC bias derating', 'MLCC cracking', 'C0G dielectric', 'X7R and X5R dielectrics', 'Decoupling capacitor', 'Derating'],
tags=['component', 'capacitor'], aliases=['MLCCs', 'ceramic capacitor', 'ceramic capacitors', 'ceramic cap'], boards=[B1, CV, LC])

C('MLCC DC bias derating', FC, r'''Class 2 MLCCs (X5R/X7R) lose capacitance as DC voltage is applied, often 50-80 % at rated voltage in small packages, because the ferroelectric dielectric's permittivity falls with field strength.''',
how=['BaTiO₃-based dielectrics have domains that align with the applied field.', 'Aligned domains no longer contribute to polarisation, so $\\varepsilon_r$ drops.', 'Smaller packages with thinner layers see higher field at the same voltage and lose more.'],
why=['A "22 µF" on a 5 V boost output can be 5-8 µF in reality, so the loop sees less capacitance than designed.', 'Board 1 FND-013: a 6.3 V part on 5 V is at 79 % of its rating and loses much of its capacitance.', 'The fix is a higher voltage rating and/or bigger package, checked against the maker\'s DC-bias curve.'],
math=r'''Effective capacitance: $C_{eff} = C_{nom}\,(1 - k(V))$. Ripple scales as $\Delta V = \frac{I\,D}{f\,C_{eff}}$: if $C_{eff}$ halves, ripple doubles. Board 1 boost: $3 \times 22\,\mu\text{F}$ nominal 16 V parts.''',
used='Board 1 rule: ≥ 16 V on 5 V rails, ≥ 10 V on VSYS/BAT and 3.3 V, all X5R/X7R. LC1 rule: ≤ 50 % of rating (25 V on pack nets, 16 V on REGN, 10 V on 3.3 V).',
sources=['NASA-STD-8739.10 EEE parts assurance', 'Teverovsky Cracking problems in low-voltage chip ceramic capacitors'],
see=['MLCC', 'Derating', 'X7R and X5R dielectrics', 'Boost converter'], tags=['component', 'derating'], aliases=['DC bias', 'DC-bias derating', 'capacitance loss with voltage'], boards=[B1, LC])

C('MLCC cracking', FC, r'''Cracks in a ceramic capacitor body from board flex (flex cracks, at the terminations) or thermal shock (from soldering). A cracked MLCC may work at first, then fail short as moisture and bias grow a conductive path.''',
how=['Ceramic is strong in compression, weak in tension ([[Ceramic compression vs tension]]).', 'Board bending or a fast temperature change puts the body in tension at the termination edge.', 'A crack between electrodes of opposite polarity becomes a leakage path, then a short: on a power rail, a fire.'],
why=['Teverovsky\'s NASA papers show bigger cases (1210+) and high-CV parts crack more easily.', 'Board 1 rule: no MLCC 1210 or larger; LC1 avoids maximum-CV parts.', 'Assembly rules: preheat, cool naturally, iron on the pad, no prying the board.'],
used='Board 1 FND-022 rules; LC1 DEC-022 (SRC-024).',
sources=['Teverovsky Cracking problems in low-voltage chip ceramic capacitors', 'Teverovsky Cracking failures in ceramic capacitors and screening'],
math=r'''Bending a board of thickness $t$ to radius $R$ stretches its surface by a strain $\varepsilon \approx \dfrac{t}{2R}$. A chip of length $L$ on that surface has its terminations pulled apart by about $$\Delta L \approx \varepsilon L = \frac{t\,L}{2R}$$ so at the same bend a 1210 ($L \approx 3.2$ mm) gets about twice the stretch of an 0603 ($L \approx 1.6$ mm). Ceramic takes roughly ten times more compression than tension, $\sigma_{comp} \approx 10\,\sigma_{tens}$, so the stretched side is where it breaks.''',
extra=r'''## Flex cracks in plain words
- **What a [[Flex crack|flex crack]] is.** A crack caused by the board bending ([[Board flex]]), as opposed to a thermal-shock crack from soldering.
- **Length matters, not surface area.** When the board bends, the chip's two ends get pulled apart. A longer chip spans more of the curve, so its ends move further. That is why a 1210 cracks before an 0603.
- **Thicker is worse, not thinner.** A thick, stiff body can't bend with the board, so it takes the strain instead. Thin chips are not the problem.
- **Which side breaks.** The outside of the curve stretches and the inside squeezes. A cap on the stretched side gets pulled, and ceramic is weak when pulled ([[Ceramic compression vs tension]]).
- **Where it starts.** At the edge of a [[MLCC terminations|termination]] (the metal end cap that gets soldered), under the solder, running diagonally at about 45° into the ceramic.
- **Why it's dangerous.** You often can't see it. It can cross the internal plates and short the cap, which shorts whatever rail it sits on. Sometimes that only shows up later, with heat or vibration.

## Where to put big MLCCs
Short version of [[MLCC placement for board flex]]:
- Big MLCCs go **away from edges, toward the middle**. "Small parts in the middle, big parts at the edges" is backwards.
- Keep them clear of board edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, [[Mounting holes|mounting holes]] and connectors, where strain is highest.
- Turn the long axis **parallel** to any nearby bend or snap line, so both ends sit at the same point on the curve.
- If a big cap has to sit somewhere risky, use a soft-termination ("flex-term") part or split it into several smaller caps.

## Flex versus warpage
[[Board flex]] (board flexure) is bending that springs back. [[Warpage]] is a board that stays bowed. A warped board screwed down flat is being flexed the whole time.''',
see=['MLCC', 'Hand soldering', 'Reflow soldering', 'Solder joint fatigue', 'Board flex', 'Warpage', 'MLCC terminations', 'Ceramic compression vs tension', 'MLCC placement for board flex', 'Flex crack', 'V-score'], tags=['reliability', 'component'], aliases=['cracked capacitor', 'capacitor cracking'], boards=[B1, LC])

C('C0G dielectric', FC, r'''Class 1 ceramic (also NP0): capacitance changes less than ±30 ppm/°C, has no DC-bias loss and no ageing. Low permittivity, so small values only.''',
how=['Paraelectric (not ferroelectric) ceramic, so no domains to align.', 'Capacitance is nearly independent of voltage, temperature and time.', 'Available up to about 100 nF-1 µF in larger packages.'],
why=['Timing circuits need a capacitor that is the same value at every temperature and voltage.', 'LC1 replaced a ±20 % 1 µF film cap with 220 nF C0G 5 % for the fire window ([[LC1 DEC-018|DEC-018]]).', 'An X7R there would drift with voltage as it charges, making the window time depend on itself.'],
sources=['KEMET C0G MLCC catalog'],
see=['MLCC', 'Fire window one-shot', 'X7R and X5R dielectrics'], tags=['component', 'capacitor'], aliases=['C0G', 'NP0', 'Class 1 dielectric'], boards=[LC])

C('X7R and X5R dielectrics', FC, r'''Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High permittivity, but lose capacitance with DC bias and age logarithmically.''',
how=['The code is (low temp)(high temp)(tolerance over that range).', 'The ±15 % is at zero bias: DC bias loss is extra.', 'Ageing loses a few % per decade-hour, reset by heating above the Curie point (soldering).'],
why=['They are the only way to get µF in small packages for decoupling and bulk.', 'Every design rule here specifies X5R/X7R with a voltage rating chosen for DC bias.', 'LC1\'s small 100n/10n/47n parts are 50 V X7R: cheap, and the bias loss is negligible at 3.3-8.4 V.'],
see=['MLCC', 'MLCC DC bias derating', 'C0G dielectric'], tags=['component', 'capacitor'], aliases=['X7R', 'X5R', 'Class 2 dielectric'], boards=[B1, CV, LC])

C('Derating', FC, r'''Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 requires a derating rule for every part type; NASA EEE-INST-002 gives the numbers.''',
how=['Pick a stress ratio: applied / rated.', 'Apply a rule per part type (e.g. ceramic caps ≤ 50 % voltage; resistors ≤ 50-60 % power; semiconductors $T_J$ limits).', 'Check each part against it and record the result.'],
why=['Failure rates rise steeply with stress (Arrhenius for temperature, power laws for voltage).', 'Ratings are absolute maxima at ideal conditions, not operating points.', 'The derating table is evidence: carrier v3 `evidence/03_analysis/derating.md`, LC1 DEC-022, Board 1 FND-013.'],
math=r'''Stress ratio $S = X_{applied}/X_{rated}$. Arrhenius acceleration: $AF = e^{\frac{E_a}{k}\left(\frac1{T_1}-\frac1{T_2}\right)}$; roughly 2× failure rate per 10 °C. Example: 5 V on a 16 V cap: $S = 0.31$; on 6.3 V: $S = 0.79$ (fails a 50 % rule).''',
used='All boards. LC1 also derates the ferrite beads (FB1/FB2 12 A part replaces a 2.9 A part below the 4.81 A eFuse limit, [[LC1 DEC-019|DEC-019]]) and the switch contacts (1.9×).',
sources=['NASA-STD-8739.10 EEE parts assurance', 'NASA EEE-INST-002 parts selection and derating'],
see=['MLCC DC bias derating', 'Pulse power rating', 'Junction temperature'], tags=['reliability', 'component'], aliases=['derate', 'derating rule', 'voltage derating', 'stress ratio'], boards=[B1, CV, LC])

C('Ferrite bead', FC, r'''A ferrite sleeve or chip that acts as a frequency-dependent resistor: near zero at DC, hundreds of ohms (mostly resistive) at tens to hundreds of MHz. Used to keep HF noise off a branch.''',
how=['Current makes flux in the ferrite; at high frequency the ferrite\'s losses turn that flux into heat.', 'So it dissipates noise rather than reflecting it like an inductor.', 'Its impedance falls with DC current as the ferrite saturates; datasheets give curves.'],
why=['Board 1 feeds 3V3_A for sensors from 3V3_D through a ferrite.', 'LC1 FB1/FB2 sit in the fire leads to keep fast edges and RF off the long igniter wires.', 'The rated current must cover the worst case: the BLM31KN601 is only 2.9 A at 85 °C, below the 4.81 A eFuse limit, so it was changed to BLM31SN500 (12 A, 1.6 mΩ).'],
sources=['Murata BLM31SN ferrite bead spec', 'Murata BLM31KN ferrite bead spec'],
see=['Analog and digital supply split', 'Derating'], tags=['component', 'emc'], aliases=['ferrite', 'ferrite beads', 'FB1', 'BLM31SN500'], boards=[B1, LC])

C('Schottky diode', FC, r'''A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode.''',
how=['A metal-semiconductor junction conducts by majority carriers only.', 'No minority-carrier storage, so no reverse-recovery delay.', 'Leakage rises steeply with temperature.'],
why=['Flyback clamps need fast turn-on (Board 1 D3/D4).', 'Low drop matters in the continuity source (BAT54W on LC1) and OR-ing.', 'Leakage is why the fire-window discharge diode is a BAS116 (PN, 5 nA) instead.'],
see=['Flyback diode', 'Schottky OR diode', 'TVS diode'], tags=['component'], aliases=['Schottky', 'Schottkys', 'SS14', 'BAT54W', 'BAT54S'], boards=[B1, CV, LC])

C('MOSFET', FC, r'''A voltage-controlled transistor: gate voltage above threshold forms a channel between drain and source with resistance $R_{DS(on)}$. N-channel low-side switches are used on both pyro boards.''',
how=['Gate is a capacitor; no DC gate current.', 'Above $V_{GS(th)}$ the channel conducts; $R_{DS(on)}$ is specified at particular $V_{GS}$ (2.5 V for logic-level parts).', 'Dissipation $P = I^2 R_{DS(on)}$ while on; switching loss in transitions.'],
why=['Board 1 AO3400A: 48 mΩ max at 2.5 V, about 0.8 W for 50 ms (negligible), but no avalanche rating, so a flyback diode is required.', 'LC1 uses two AO3400A in parallel (DEC-003) and CSD17577Q3A back-to-back for pack protection (DEC-004).', 'A gate must never float: 100 kΩ pull-downs and 10 Ω gate resistors.'],
math=r'''$P = I^2 R_{DS(on)}$: LC1 $5.3^2\times 0.02\ \Omega \approx 0.6$-$0.8$ W (ledger 0.8 W hot), $\Delta T \le 35$ °C, $T_J \le 80$ °C.''',
sources=['AOS AO3400A datasheet', 'TI CSD17577Q3A datasheet'],
see=['Pyro channel', 'Back-to-back MOSFETs', 'Flyback diode', 'Pull-up resistor'], tags=['component'], aliases=['MOSFETs', 'FET', 'FETs', 'AO3400A', 'CSD17577Q3A', 'low-side switch', 'low-side MOSFET'], boards=[B1, LC])

C('Fuse', FC, r'''A deliberately weak conductor that melts open above its rated current for long enough. LC1 F1 is an 8 A Littelfuse NANO2 451/453 in the fire supply.''',
how=['$I^2t$ heats the element; it opens when its melting $I^2t$ is exceeded.', 'Fast for big overloads, slow for small ones (time-current curve).', 'It is the last line behind the eFuse current limit.'],
why=['The eFuse limits at 4.3-5.3 A; the fuse catches a shorted eFuse (unlimited short ≈ 37 A).', 'Running it at 66 % of rating during the 1 s pulse keeps it from nuisance-opening.', 'Board 1 instead relies on the BATFET and pack protection.'],
math=r'''Fuse load: $5.3/8 = 66\%$. Melting criterion $\int i^2\,dt > (I^2t)_{melt}$.''',
sources=['Littelfuse NANO2 451 453 fuse'],
see=['eFuse', 'Current limiting', 'Battery protection IC'], tags=['component', 'protection'], aliases=['fuses', 'F1', 'NANO2'], boards=[LC, LP])

C('Loop inductance', FC, r'''The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the loop radiates or picks up.''',
how=['Current around a loop makes flux through it; $L = \\Phi/I$.', 'Bigger area, more flux, more inductance.', 'Putting the return directly under the outgoing path (over a plane, or twisting wires) shrinks the area.'],
why=['It is the physics behind the [[Hot loop]] rule: keep the switching loop tiny.', 'Twisted igniter and SYNC leads have small loop area, so less pickup and less radiation.', 'Long loose pyro leads have µH of inductance, hence flyback clamps.'],
math=r'''Two parallel wires, length $l$, spacing $d$, radius $a$: $L \approx \frac{\mu_0 l}{\pi}\ln\frac{d}{a}$. For $l = 1$ m, $d = 10$ mm, $a = 0.5$ mm: $L \approx 0.4\,\mu\text{H}\times\ln 20 \approx 1.2\,\mu$H.''',
see=['Hot loop', 'Via inductance', 'Flyback diode', 'Return current path'], tags=['emc', 'math'], aliases=['loop area', 'parasitic inductance'], boards=[B1, CV, LC])

C('Package types', FC, r'''The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HTSSOP, QFN/SON, LGA, LQFP.''',
how=['Chip sizes are imperial codes: 0603 = 0.06 × 0.03 in (1.6 × 0.8 mm), 2512 = 6.3 × 3.2 mm.', 'Leaded (SOT, SOIC, TSSOP, LQFP) can be inspected and reworked by hand; leadless (QFN, SON, LGA) hide joints underneath.', 'Exposed thermal pads need vias to a plane and paste windowing.'],
why=['The carrier is THT-first so bro can hand-solder it; only three SMD parts.', 'Board 1 has fine-pitch LGA sensors, hence stencil and ENIG.', 'LC1 swapped some parts for packages with verified KiCad footprints (TPS26636 HTSSOP-20, AO3400A SOT-23, CSD17577Q3A SON).'],
see=['Footprint', 'Land pattern verification', 'Hand soldering', 'Solder paste stencil'], tags=['component'], aliases=['package', 'packages', 'SOT-23', 'QFN', 'LGA', '0603', '1206', '2512'], boards=[B1, CV, LC])

# ---- added 2026-12-03: MLCC flex cracking study notes ----
C('Ceramic compression vs tension', FC, r'''Ceramics like the BaTiO₃ inside an [[MLCC]] are brittle: they hold up well when squeezed (compression) but break easily when pulled apart (tension). Rule of thumb: about **10×** stronger in compression.''',
how=['Every ceramic body has tiny built-in flaws: pores, grain boundaries, micro-cracks from firing.', 'Pulling (tension) opens a flaw and concentrates stress at its tip, so it grows into a crack with nothing to stop it. Squeezing (compression) pushes flaws shut instead.', 'Metals survive this by bending (yielding) first. Ceramic cannot yield, so it goes straight from fine to broken.'],
why=['A bent board stretches on the outside of the curve and squeezes on the inside ([[Board flex]]).', 'A capacitor on the outside of the curve gets pulled, which is the load ceramic handles worst.', 'So flex cracks come from the stretched side, and the layout rules aim to keep MLCCs from ever being pulled hard ([[MLCC placement for board flex]]).'],
math=r'''$$\sigma_{comp} \approx 10\,\sigma_{tens}$$ Technical ceramics typically have compressive strength in the thousands of MPa and tensile strength in the low hundreds. The exact ratio depends on the material; 10× is the rule of thumb.''',
used=r'''This is why [[Board 1]] bans MLCCs 1210 and larger, and why the assembly rules say never pry or flex the board.''',
see=['MLCC cracking', 'MLCC', 'Board flex', 'MLCC terminations'], tags=['component', 'reliability', 'mechanical'], aliases=['strong in compression', 'weak in tension', 'brittle ceramic', 'compressive vs tensile strength'], img='ceramic_compression_vs_tension.gif', boards=[B1, LC])

C('MLCC terminations', FC, r'''The metal end caps on each end of a chip capacitor. They connect the internal plates and are the part that gets soldered to the pads.''',
how=['Inside, the plates alternate: every other plate reaches the left end cap, the rest reach the right one.', 'Each end cap is built in layers: a fired copper or silver base, a nickel barrier, then tin plating that takes the solder.', 'Soft-termination ("flex-term") parts add a conductive polymer layer that can give a little when the board bends.'],
why=['The edge of the termination, under the solder fillet, is where board strain concentrates, so [[Flex crack|flex cracks]] start there.', 'From there the crack runs diagonally (about 45°) into the ceramic and can cut across plates of opposite polarity, shorting the cap.', 'Soft terminations absorb some of that strain, which is why they are the fix when a big MLCC has to sit near an edge, hole or connector.'],
used=r'''Standard tin-plated terminations on all boards so far. Soft termination is the option to reach for if a big MLCC has to go somewhere the board flexes ([[MLCC placement for board flex]]).''',
see=['MLCC', 'MLCC cracking', 'MLCC placement for board flex', 'Board flex'], tags=['component', 'reliability'], aliases=['MLCC termination', 'end caps', 'end terminations', 'soft termination', 'flex termination', 'flex-term', 'flexible termination'], img='mlcc_terminations_layers.gif', boards=[B1, LC])

C('Board flex', F, r'''Bending of a PCB under a load that springs back when the load is removed. Also called **board flexure**. The capacitor damage it causes is a **[[Flex crack|flex crack]]** ([[MLCC cracking]]).''',
how=['Bending stretches the outside of the curve and squeezes the inside; the middle of the board (the neutral axis) does neither.', 'Surface strain grows as the bend gets tighter: $\\varepsilon \\approx t/(2R)$ for board thickness $t$ and bend radius $R$.', 'Strain is highest where the board is held, snapped or pushed: edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, screw holes and connectors.'],
why=['Common causes: snapping boards out of a panel ([[Depanelization]]), screwing a board onto uneven standoffs, pushing connectors in, test fixtures pressing on it, and prying during rework.', 'Parts that cannot bend with the board (ceramic chips, big solder joints) take the strain instead.', 'The result is [[Flex crack|flex cracks]] in capacitors and cracked [[Solder joint fatigue|solder joints]], often invisible until later.'],
math=r'''Surface strain for a board of thickness $t$ bent to radius $R$: $$\varepsilon \approx \frac{t}{2R}$$ A 1.6 mm board bent to $R = 500$ mm gives $\varepsilon \approx 0.0016$ (0.16 %). The stretch across a chip of length $L$ is $\Delta L \approx \varepsilon L$, so longer chips get stretched more.''',
used=r'''[[Board 1]]: no MLCC 1210 or larger, and no prying the board during assembly. Placement rules are in [[MLCC placement for board flex]].''',
fails=r'''Flex cracks in MLCCs, cracked solder joints, lifted pads. The board usually still works on the bench, which is what makes it dangerous.''',
see=['Warpage', 'MLCC cracking', 'MLCC placement for board flex', 'Ceramic compression vs tension', 'Mounting holes', 'Staking'], tags=['mechanical', 'reliability'], aliases=['board flexure', 'PCB flex', 'PCB flexure', 'PCB bending', 'board bending'], img='board_flex_strain.gif', boards=[B1, LC])

C('Warpage', F, r'''A board that stays bowed or twisted with no load on it. IPC calls it **bow and twist**. Different from [[Board flex]], which springs back when the load goes away.''',
how=['Bow: the board curves like part of a cylinder. Twist: one corner lifts off a flat surface.', 'Common causes: copper spread unevenly between layers, an unbalanced [[Stackup|stackup]], and heat from reflow or hot-plate assembly.', 'The board settles into whatever shape relieves its internal stresses.'],
why=['A warped board can lift parts off their paste during reflow, giving open or weak joints.', 'Screwing a warped board down flat flexes it the whole time, a steady load on every MLCC ([[MLCC cracking]]).', 'So balanced copper and a symmetric stackup matter mechanically, not just electrically.'],
math=r'''Bow and twist is given as a percentage of board length: $$\text{bow} = \frac{h_{max}}{L} \times 100\,\%$$ IPC-6012 allows 0.75 % for boards with surface-mount parts (1.5 % otherwise). For a 140 mm board that is about 1 mm.''',
used=r'''[[Board 1]] is 74 × 140 mm, so about 1 mm of bow along its length is the IPC limit.''',
see=['Board flex', 'MLCC cracking', 'Stackup', 'Reflow soldering', 'Copper pour'], tags=['mechanical', 'fab'], aliases=['warp', 'board warp', 'bow and twist', 'PCB warpage'], img='warpage_bow.gif', boards=[B1, LC])


C('Flex crack', FC, r'''A crack in a [[MLCC|ceramic chip capacitor]] caused by the board bending ([[Board flex]]), as opposed to a thermal-shock crack from soldering. It starts at the edge of a [[MLCC terminations|termination]] and runs diagonally into the ceramic.''',
how=['Bending pulls the two ends of the chip apart, and the strain piles up at the termination edge under the solder fillet.', 'Ceramic is weak in tension ([[Ceramic compression vs tension]]), so a crack starts there and runs at about 45° into the body.', 'If it crosses plates of opposite polarity, moisture and voltage slowly grow a conductive path through it.'],
why=['You often cannot see it: it hides under the solder and the end cap.', 'The cap may test fine, then short weeks later with heat or vibration, shorting whatever rail it sits on.', 'So prevention (chip size, placement, handling) matters more than inspection ([[MLCC placement for board flex]]).'],
math=r'''The stretch across a chip of length $L$ on a board of thickness $t$ bent to radius $R$: $$\Delta L \approx \frac{t\,L}{2R}$$ Double the length (0603 → 1210) and the stretch doubles.''',
used=r'''[[Board 1]] rule: no MLCC 1210 or larger. [[LC1]] C28 (220 nF C0G capacitor) is a 1210, the most flex-sensitive chip on that board.''',
see=['MLCC cracking', 'Board flex', 'MLCC terminations', 'Ceramic compression vs tension', 'MLCC placement for board flex', 'V-score'], tags=['reliability', 'component'], aliases=['flex crack', 'flex cracks', 'flex cracking'], img='flex_crack_45deg.gif', boards=[B1, LC])

C('V-score', F, r'''A V-shaped groove cut partway through the top and bottom of a PCB panel along a straight line, so the boards can be snapped apart after assembly. Also called a **V-cut** or **V-groove**.''',
how=['The fab cuts a groove from each side, leaving a thin web of board (roughly a third of the thickness) in the middle.', 'After assembly the panel is snapped along the line by hand, or run through a wheel-type depaneler.', 'Grooves can only run in straight lines, edge to edge across the whole panel.'],
why=['Snapping bends the board right at the line, the highest strain it will likely ever see ([[Board flex]]).', 'Chips near the line, especially big MLCCs lying across it, can get [[Flex crack|flex cracks]] during the snap.', 'So keep big MLCCs back from V-score lines and turn their long axis parallel to the line ([[MLCC placement for board flex]]).'],
used=r'''Matters whenever a board is ordered panelised with V-cuts: leave parts clear of the score line ([[Edge clearance]]).''',
fails=r'''Parts too close to the score line get cracked or knocked off, and the snapped edge is left rough.''',
see=['Depanelization', 'Breakaway tabs', 'Board flex', 'Flex crack', 'MLCC placement for board flex', 'Edge clearance'], tags=['fab', 'mechanical'], aliases=['V-cut', 'V-groove', 'V score', 'V-scoring', 'score line'], img='v_score_snap.gif', boards=[B1, LC])

C('Breakaway tabs', F, r'''Small bridges of board that hold a PCB in its panel, usually perforated with a row of small holes (**mouse bites**) so they snap off cleanly. Used when the board is not rectangular or [[V-score]] lines will not fit.''',
how=['The fab routes around the board outline, leaving a few short tabs joining it to the panel frame.', 'A row of small drilled holes across each tab weakens it, like perforated paper.', 'After assembly the tabs are snapped or cut, leaving small bumps on the edge that can be sanded off.'],
why=['Snapping a tab bends the board locally around it, so the area next to each tab sees high strain ([[Board flex]]).', 'MLCCs near a tab can get [[Flex crack|flex cracks]] during depanelling.', 'So keep big MLCCs away from tab locations, and cut tabs rather than snap them when parts are close.'],
see=['V-score', 'Depanelization', 'Board flex', 'Flex crack', 'Board outline'], tags=['fab', 'mechanical'], aliases=['breakaway tab', 'mouse bites', 'mouse bite', 'tab routing', 'perforated tabs'], img='breakaway_tabs.gif', boards=[B1, LC])

C('Depanelization', F, r'''Separating individual boards from the production panel after assembly: snapping [[V-score]] lines, breaking [[Breakaway tabs|breakaway tabs]], or cutting with a router, saw or laser.''',
how=['Hand snapping is fast and free but bends the board the hardest.', 'Wheel ("pizza cutter") depanelers roll along V-score lines and bend the board much less.', 'Router or laser depaneling cuts the tabs with almost no bending, the gentlest option.'],
why=["It is often the single biggest flex event in a board's life ([[Board flex]]).", 'Hand-snapping near big MLCCs is a classic way to get [[Flex crack|flex cracks]].', 'So either keep big caps away from separation lines or use a low-stress method.'],
see=['V-score', 'Breakaway tabs', 'Board flex', 'Flex crack', 'MLCC placement for board flex'], tags=['fab', 'mechanical'], aliases=['depanelling', 'depaneling', 'depanelisation', 'depanel', 'panel separation'], img='depanelization_methods.gif', boards=[B1, LC])
