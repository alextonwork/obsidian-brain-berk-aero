from core import C
F = '25 Process and tools'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

C('PCB evidence workflow', F, r'''bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decision, change and verification gets a stable ID in a CSV/MD record, and the board moves through **Gates 1-7**. Claude is designer, reviewer and evidence clerk; **only bro closes a gate or approves a requirement, waiver or deviation.**''',
how=[r'''Records per board in `evidence/`: requirements.csv, assumptions_and_unknowns.csv (UNK), source_register.csv (SRC), findings_and_waivers.csv (FND), design_decisions.md (DEC), CHANGES.md (CHG), verification_matrix.csv (VER) and GATE_STATUS.md.''',
     r'''Gates: 1 Requirements baseline, 2 Architecture, 3 Schematic, 4 Layout, 5 Fabrication release, 6 Bring-up, 7 Acceptance. Each lists what it needs, its state and who it waits on.''',
     r'''Rules: mark UNKNOWN/TBD instead of guessing; keep **executed** checks separate from **proposed** ones; cite a library SRC id (page/section) in every DEC/CHG/FND; commit and push after every change.'''],
why=[r'''An AI-assisted design can sound confident while being wrong; IDs and evidence make every claim checkable.''',
     r'''Separating proposed from executed checks stops "we planned to test it" being read as "it was tested".''',
     r'''Approval authority stays with the human who will build and fly the hardware. This whole vault is generated from those records: every record note links back to its CSV row.'''],
used='Board 1 (avionics-board), carrier v3 (static-test-rig), LC1 (berk-launch-controller).',
sources=['GSFC-STD-8001 QA requirements for PCBs', 'NASA-STD-8739.10 EEE parts assurance', 'bro research note on AI-assisted carrier workflow'],
see=['Gate status', 'Continuous integration', 'Release package', 'Library source check', 'Executed vs proposed checks'],
tags=['process'], aliases=['evidence workflow', 'pcb-evidence-workflow', 'Gates 1-7', 'gated process'], boards=[B1, CV, LC])

C('Gate status', F, r'''The per-board table of Gates 1-7 with state and blocker. Carrier v3 (2026-11-08): no gate closed; Gate 4 routed with DRC 0/0; Gate 5 draft outputs only. Board 1: cleared to order (r36 replacing r35), bro to place the order and the VTVL thread to mark Gate 5 released and tag the repo.''',
how=['Each gate row says what it needs, its state and who it is waiting on.', 'Claude updates states with evidence; only bro writes "closed".', 'A release (Gate 5) requires Gates 1-4 to be closed.'],
why=['It answers "can I order this board?" in one table.', 'It makes blockers explicit (datasheets missing, decisions pending).', 'It prevents ordering a revision with a known problem (r35 off-board drill holes).'],
see=['PCB evidence workflow', 'Release package', 'Bring-up procedure'], tags=['process'], aliases=['GATE_STATUS', 'GATE_STATUS.md', 'gates', 'Gate 5'], boards=[B1, CV, LC])

C('Executed vs proposed checks', F, r'''A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `evidence/`.''',
how=['Verification matrix rows start PROPOSED.', 'Running the check writes a report (drc_v3.rpt, ci_runs.md) and moves the row to executed, still not "approved".', 'Bench results from bro are recorded with who ran them and when.'],
why=['Avoids the most common evidence failure: a plan read as a result.', 'Lets a reviewer see exactly what is known.', 'The CLAUDE.md rules require it.'],
see=['PCB evidence workflow', 'Continuous integration'], tags=['process'], aliases=['executed check', 'proposed check'], boards=[B1, CV, LC])

C('DRC', F, r'''**Design rule check**: KiCad compares the board against its rules (clearance, track width, annular ring, courtyards, unconnected items, zone fills, thermal relief spokes) and reports violations. **ERC** (electrical rules check) does the same for the schematic; **parity** checks schematic and board agree.''',
how=['Rules come from board setup, netclasses and a custom `.kicad_dru` file ([[Custom design rules]]).', 'Run in the GUI (Inspect > Design Rules Checker) or headless with `kicad-cli pcb drc`.', 'CI runs DRC + ERC + parity on every push in KiCad 10.0.8 ([[Continuous integration]]).'],
why=['It catches geometry errors that the fab would reject or that would short.', 'Different KiCad versions find different things: KiCad 10 found 5 errors KiCad 7 missed ([[B1 FND-019|FND-019]]).', 'But passing DRC only means the rules you wrote are met ([[DRC passes is not the same as good]]).'],
used='Board 1 r35/r36: 0 errors, 0 unconnected, parity 0. Carrier v3: 0 errors, 18 explained warnings. LC1: in CI.',
see=['Custom design rules', 'KiCad 7 versus KiCad 10', 'DRC passes is not the same as good', 'Continuous integration', 'Release package'],
tags=['process', 'drc'], aliases=['ERC', 'design rule check', 'DRC/ERC', 'parity', 'kicad-cli'], boards=[B1, CV, LC])

C('Custom design rules', F, r'''A KiCad `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass clearances, minimum spoke counts, hole-to-edge distances.''',
how=['S-expression rules: `(rule "name" (condition "A.NetClass == \'FIRE\'") (constraint clearance (min 0.2mm)))`.', 'KiCad loads it with the board.', '`tools/kicad_dru_check/dru_check.py` parses it the way KiCad 10 does.'],
why=['Any parse error makes KiCad **silently drop the whole file**: rules you think are enforced are not.', 'Example: `(constraint min_resolved_spokes (min 1))` is invalid in 10.0.8; it must be `min_resolved_spokes 1`.', 'OneDrive copies served stale or locked `.kicad_dru` files, so kicad-cli runs on a copy in %TEMP%.'],
used='All three boards; LC1 netclasses FIRE 0.8 mm / PWR 0.5 mm / default 0.2 mm ([[LC1 DEC-012|DEC-012]]).',
see=['DRC', 'Netclass', 'Clearance'], tags=['process', 'drc'], aliases=['.kicad_dru', 'kicad_dru', 'dru_check.py', 'design rules file'], boards=[B1, CV, LC])

C('Continuous integration', F, r'''GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official KiCad 10.0.8 Docker image (same version as bro's PC), **source_check**, **tools/kicad_release** (DRC + ERC + parity gate and an UNAPPROVED review package) and **tools/jlc_precheck** (report only).''',
how=['Push → runner pulls `kicad/kicad:10.0.8-full` → runs the three tools.', 'Results appear in the Actions log and summary; Gerbers are an artifact.', 'Claude reads the run after each push and records it in `evidence/05_verification/` (e.g. ci_runs.md) as an executed check.'],
why=['bro no longer needs to open KiCad just to run DRC.', 'The same check runs every time, so nothing slips between revisions.', 'Whether CI replaces bro\'s own GUI run at a gate is bro\'s call.'],
used='First Board 1 run on r35: DRC 0, unconnected 0, parity 0, ERC 0, matching bro\'s PC.',
see=['DRC', 'Release package', 'Library source check', 'JLC capabilities', 'JLC DFM'], tags=['process', 'tooling'], aliases=['CI', 'GitHub Actions', 'kicad-check.yml', 'jlc_precheck'], boards=[B1, CV, LC])

C('Release package', F, r'''The output of `tools/kicad_release/release.py`: Gerbers, drill, BOM, position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the release.''',
how=['Runs the DRC/ERC/parity gate first; refuses to package on errors.', 'Refills zones in KiCad 10 so the copper matches what bro would see.', 'Names the zip UNAPPROVED so it can never be mistaken for an approved release.'],
why=['The fab file must be exactly what passed the checks.', 'A KiCad 7 export (container) would have different zone fills than KiCad 10 (bro\'s PC).', 'Board 1 order zip: `vtvl_board1_r35_kicad10_gerbers_UNAPPROVED.zip`, superseded by r36.'],
see=['Gerber files', 'DRC', 'Continuous integration', 'Gate status'], tags=['process', 'fab'], aliases=['release.py', 'kicad_release', 'UNAPPROVED package', 'release candidate'], boards=[B1, CV, LC])

C('Library source check', F, r'''`tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.csv`, or if a DEC row cites no SRC/LR/DS id.''',
how=['Scans the library map for every PDF and its per-board SRC id.', 'Parses design_decisions.md and checks each row cites a source.', 'Fails the build on a miss (warnings for weaker citations).'],
why=['bro\'s complaint: design threads were not using the library docs. At first check, 19 of 21 docs were uncited on Board 1.', 'Making it a CI failure makes using the docs part of the work, not a reminder.', 'It is also why every source note in this vault lists which board cites it and under which SRC id.'],
see=['Continuous integration', 'PCB evidence workflow', 'MOC Sources'], tags=['process', 'tooling'], aliases=['source_check', 'source register', 'source_register.csv', 'library_map.csv'], boards=[B1, CV, LC])

C('Geometry checks script', F, r'''Python scripts that read the `.kicad_pcb` S-expression directly and measure things DRC does not: trace lengths of critical nets, layers and vias used, fill fractions per layer, distances from heat sources to sensors, same-net vs different-net gaps behind DFM flags.''',
how=['Parse the board file (carrier `evidence/tools/sexp.py`, `checks.py`).', 'Compute geometry (segment lengths, polygon areas, point distances).', 'Write a JSON report and compare against the rule (e.g. THR-002 ≤ 25 mm, 1 layer, 0 vias).'],
why=['DRC knows clearances, not "is the load-cell pair short and over solid ground?".', 'They turned audit claims into numbers: 106 mm → 9.5 mm, 76 % → 89 % bottom ground.', 'They explained every JLC DFM danger row on r36 as same-net (`dfm_r36_gap_check.py`).'],
used='Carrier checks.py R1-R6, M1/M2; Board 1 rework/scripts; LC1 gen_pcb.py checks.',
see=['DRC passes is not the same as good', 'JLC DFM', 'Critical analog track'], tags=['tooling'], aliases=['checks.py', 'geometry checks', 'sexp.py', 'dfm_r36_gap_check.py'], boards=[B1, CV, LC])

C('Board generator pipeline', F, r'''LC1's schematic and PCB are **generated** from Python: `lc1/gen/design.py` is the netlist (netlist as code), generators write the `.kicad_sch` and `.kicad_pcb`, `build.sh` runs them, and `check_net.py` compares KiCad's netlist export with design.py ([[LC1 DEC-001|DEC-001]]).''',
how=['Every part, value, footprint, net and voltage rating is a line in design.py.', 'gen_pcb.py places parts (HOT_NETS bulk caps first, aimed at their IC pins) and sets netclasses; routing uses the grid router / autorouter.', 'Rerun build.sh after any change; hand edits are fine only once bro takes the board over (then stop regenerating).'],
why=['One reviewed source for every connection: the netlist cannot drift from the review.', 'Changes (part swaps for stock) become one-line diffs.', 'This vault generator borrows the same idea: notes are generated from the evidence records, so they can be rebuilt every night.'],
used='LC1 (berk-launch-controller lc1/gen).',
see=['Grid router', 'Freerouting', 'Autorouter blind spots', 'LC1'], tags=['tooling'], aliases=['netlist as code', 'design.py', 'build.sh', 'gen_pcb.py', 'check_net.py'], boards=[LC])

C('KiCad 7 versus KiCad 10', F, r'''The cloud container has KiCad 7; bro's PC and CI use KiCad 10.0.8. They differ in DRC checks, zone fill, teardrop tools and file format.''',
how=['KiCad 10 checks thermal spokes on exposed-pad vias and courtyard overlaps more strictly.', 'Zone fill results differ slightly, so Gerbers must come from 10.', 'KiCad 7 cannot run KiCad\'s own teardrop tool on the file, so teardrops were added by script as real teardrop zones ([[B1 DEC-005|DEC-005]]).'],
why=['KiCad 10 found 5 errors KiCad 7 missed on Board 1 ([[B1 FND-019|FND-019]]).', 'That is why CI runs the exact version bro uses.', 'And why release packages are built in 10.'],
see=['DRC', 'Continuous integration', 'Teardrop'], tags=['tooling'], aliases=['KiCad 10', 'KiCad 7', 'KiCad 10.0.8', 'KiCad'], boards=[B1, CV, LC])

C('KiCad hotkeys', F, r'''The PCB editor shortcuts used in the walkthroughs.''',
how=[r'''**Ctrl+Shift+F** find a reference (e.g. U9). **Ctrl+click** a pad highlights its net (again to clear). **+ / −** step through copper layers. **Ctrl+H** high-contrast (only the active layer bright).''',
     r'''**B** refill zones, **Ctrl+B** unfill to see tracks underneath. **X** route, **U** select whole trace, **Delete** remove it. **Inspect > Design Rules Checker** for DRC; in the schematic **Inspect > Electrical Rules Checker**.''',
     r'''Typical review: Ctrl+click the U9 SW net and check it is short and fat; check the output caps sit beside the pins; select In1 + Ctrl+H to confirm no tracks on the ground plane.'''],
why=['bro asked for hotkeys in every instruction.', 'They make each audit claim checkable in seconds.', 'High-contrast layer view is how you see plane cuts.'],
see=['Board 1 layout walkthrough', 'DRC'], tags=['tooling'], aliases=['hotkeys', 'KiCad shortcuts'], boards=[B1, CV, LC])

C('Bring-up procedure', F, r'''The first power-on and test sequence for a new board, step by step, measuring before trusting.''',
how=['Before power: visual inspection, meter for shorts between every rail and GND, check battery and pyro plug polarity with a meter.', 'First power from a current-limited bench supply; measure each rail (3V3_D, 3V3_A, 5V, VSYS) at its test point; check RFM96W sees 3.2-3.3 V before first transmit.', 'Then functional tests: sensors, SYNC (no edges through power-up/reset), pyro into a 1 Ω dummy load, current draw before the 30-min dry run.'],
why=['A wrong part or solder bridge found with a current-limited supply costs a resistor, not a battery fire.', 'Each step is a verification-matrix row (Gate 6).', 'Test points on every block exist for this (carrier TP1-TP10, scope hook + ground).'],
used='Board 1 bring-up list; carrier VER-07..14; combined box/Board 1 test list 1-8.',
see=['Test points', 'Dummy load', 'FNIRSI 2C53T scope', 'Firmware must-dos for Board 1', 'Gate status', 'MLCC cracking'], tags=['process', 'test'], aliases=['bring-up', 'first power-on'], boards=[B1, CV, LC])

C('FNIRSI 2C53T scope', F, r'''bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail.''',
how=['Hook the probe to a test point, ground clip to the nearest GND test point.', 'Set timebase and trigger for the event (e.g. 10 ms SYNC pulse, boost ripple at 600 kHz).', 'Photo → Claude reads amplitude, timing, ringing.'],
why=['Most checks need a waveform, not a DC number.', 'Its bandwidth is limited, so fast ringing may be under-read: note that in pass/fail calls.', 'Test points were sized (2 mm pad, 1 mm hole) for its hook probes.'],
see=['Test points', 'Bring-up procedure'], tags=['test', 'tooling'], aliases=['FNIRSI', 'scope', 'oscilloscope', '2C53T'], boards=[B1, CV, LC])

C('Firmware must-dos for Board 1', F, r'''Hardware decisions on Board 1 that only work if firmware does its part.''',
how=[r'''1. **SYNC low first**: in `startup_early_hook()`, `pinMode(3, OUTPUT); digitalWrite(3, LOW);` before anything else. 2. **SYNC pulse** ~10 ms high at the ignition command. 3. **BQ25622 VREG = 4.35 V** over I2C (0x6B) at every boot.''',
     r'''4. **Pyro fire time** hard maximum 50 ms per channel. 5. **Shed Board 2/3 loads** when the cell drops below 3.5 V (keeps battery current under the 6 A BATFET limit). 6. **BMP581** leave `int_en` off (INT tied to GND), address 0x46.''',
     r'''7. **Magnetometer** axes rotated 90°; calibrate installed with loads running; expect a glitch during fires. 8. **Radio** `SPI1.setMISO(39)`; +10 dBm on test day; callsign ≤ 10 min if running as ham.'''],
why=['Each item closes a hazard or a design assumption that hardware alone cannot.', 'Forgetting VREG under-charges the LiHV (safe, but capacity lost); forgetting load shedding can trip the BATFET mid-flight.', 'They are the interface contract between the board and the VTVL firmware thread.'],
see=['SYNC link Board 1 to box', 'BQ25622', 'Load shedding', 'Pyro channel', 'Barometer', 'Magnetometer', 'LoRa radio link'], tags=['firmware'], aliases=['firmware must-dos', 'firmware requirements'], boards=[B1])

C('Static test box prototype stages', F, r'''The breadboard prototype plan for the static test box, P1-P7, that came before the carrier boards.''',
how=[r'''**P1** SD logging: done. **P2** thrust/load cell: working, ≈ 20,800 counts/kg, ~1 % linear 100 g-2 kg; kettlebell 5/10/20 kg sign-off pending. **P3** temperatures (4× MAX31856, CS 2/3/4/5, bus 13/12/11): done.''',
     r'''**P4** pressure (A0/A1, software zero): working; check vs a reference gauge pending. **P5** Ethernet: blocked on the kit order. **P6/P7**: not started (P7 = full outdoor dry run in the closed case).''',
     r'''Lessons became board rules: solder headers, 5th load-cell wire is shield, warm up 10-15 min before tare, unplug USB before breadboard work, MAX31856 fault codes.'''],
why=['Each sensor was proven on its own before committing to a PCB.', 'Pin maps and values on the carrier come from what worked on the breadboard.', 'Open items here are open items on the carrier (pressure range, TC type, Ethernet).'],
sources=['Static Test Box Prototype Build', 'Static Test Box Main Design', 'Carrier KiCad handoff (kicad-carrier-handoff.md)'],
see=['Static test measurement box', 'Load cell', 'Thermocouple', 'Pressure transducer', 'Ethernet', 'Carrier v1', 'Floating input'],
tags=['process', 'history'], aliases=['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'prototype stages'], boards=[CV])

C('Number ledger', F, r'''The LC paper design's single source of numbers: `analysis/ledger.json`. Every printed number (value, unit, text, source type, equation) comes from it; a release gate fails if the PDF prints a number not in the ledger.''',
how=['`calc.py` computes every derived quantity from `design.yaml` inputs, tagged datasheet / assumed / design / computed.', '`verify_numbers.py` checks the PDF text against the ledger.', 'Monte Carlo results (`mc_timers.py`) and model results feed in the same way.'],
why=['A hand-typed number in a document drifts from the analysis after the first change.', 'Tagging each input as datasheet vs assumed makes the weak points visible (initiator ratings are all "assumed").', 'This vault quotes ledger numbers directly (e.g. 2.18 A, 8.7 mA, 8.3 s).'],
sources=['Berk launch controller paper design'],
see=['Fire current worst case calculation', 'Monte Carlo tolerance analysis', 'Simulated design review', 'LC paper design'], tags=['process', 'analysis'], aliases=['ledger', 'ledger.json', 'calc.py'], boards=[LP])

C('Simulated design review', F, r'''The LC paper design's review rounds 1-3 by a **simulated** reviewer (not feedback from Berk Aerospace Systems), plus verifier reports on parts, sources, circuit, numbers, derivations, formal model and integrity. It produced decisions D35-D72.''',
how=['A reviewer persona reads the PDF and files numbered blockers (B1, B2...).', 'Each blocker is answered by a decision row citing it (e.g. D56 "Reviewer round 2 B1").', 'The next round checks the fixes.'],
why=['A second, adversarial reading finds what the author does not (e.g. D64 counter start state, D65 HOT lamp logic).', 'Labelling it "simulated" keeps it honest: it is not an external approval.', 'The decision trail shows why each odd-looking detail exists.'],
sources=['Berk launch controller paper design'],
see=['LC paper design', 'Number ledger', 'Formal model checking'], tags=['process'], aliases=['simulated reviewer', 'reviewer rounds', 'design review'], boards=[LP])
