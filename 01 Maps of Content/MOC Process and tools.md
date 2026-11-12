---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Process and tools

[[00 Home]] · [[Glossary]]

> [!tip] The evidence workflow, CI, DRC, generators, bring-up and test tools.

18 notes.

| Note | What it is |
|---|---|
| [[Board generator pipeline]] | [[LC1]]'s schematic and PCB are **generated** from Python: `lc1/gen/design.py` is the netlist (netlist as code), generators write the `.kicad_sch` and `.kicad_pcb`, |
| [[Bring-up procedure]] | The first power-on and test sequence for a new board, step by step, measuring before trusting. |
| [[Continuous integration]] | GitHub Actions workflow `.github/workflows/kicad-check.yml`, live on all three repos: on every push it runs, in the official KiCad 10.0.8 Docker image (same ver |
| [[Custom design rules]] | A KiCad `.kicad_dru` file with extra rules beyond the board-setup defaults, for example per-netclass [[Clearance\|clearances]], minimum spoke counts, hole-to-edge distances. |
| [[DRC]] | **Design rule check**: KiCad compares the board against its rules (clearance, [[Track width\|track width]], [[Annular ring\|annular ring]], [[Courtyard\|courtyards]], unconnected items, [[Copper pour\|zone]] fills, thermal reli |
| [[Executed vs proposed checks]] | A check is **executed** only when it was actually run, with a result and a report file; otherwise it is **proposed**. The two are kept in separate places in `ev |
| [[FNIRSI 2C53T scope]] | bro's handheld 2-channel oscilloscope / multimeter. bro sends photos of the screen; Claude reads them and replies pass/fail. |
| [[Firmware must-dos for Board 1]] | Hardware decisions on [[Board 1]] that only work if firmware does its part. |
| [[Gate status]] | The per-board table of Gates 1-7 with state and blocker. [[Carrier v3]] (2026-11-08): no gate closed; Gate 4 routed with DRC 0/0; Gate 5 draft outputs only. Board 1 |
| [[Geometry checks script]] | Python scripts that read the `.kicad_pcb` S-expression directly and measure things DRC does not: trace lengths of critical nets, layers and [[Via\|vias]] used, fill frac |
| [[KiCad 7 versus KiCad 10]] | The cloud container has KiCad 7; bro's PC and CI use KiCad 10.0.8. They differ in DRC checks, zone fill, teardrop tools and file format. |
| [[KiCad hotkeys]] | The PCB editor shortcuts used in the walkthroughs. |
| [[Library source check]] | `tools/source_check` (in CI) fails if a PDF in the library folders ("nasa pcb docs", "more pcb design docs") is not in `source_register.csv` and `library_map.cs |
| [[Number ledger]] | The [[LC paper design]]'s single source of numbers: `analysis/ledger.json`. Every printed number (value, unit, text, source type, equation) comes from it; a release |
| [[PCB evidence workflow]] | bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decisi |
| [[Release package]] | The output of `tools/kicad_release/release.py`: [[Gerber files\|Gerbers]], drill, [[BOM]], position file and reports, zipped and named `*_UNAPPROVED.zip` until bro approves the relea |
| [[Simulated design review]] | The LC paper design's review rounds 1-3 by a **simulated** reviewer (not feedback from Berk Aerospace Systems), plus verifier reports on parts, sources, circuit |
| [[Static test box prototype stages]] | The breadboard prototype plan for the [[Static test measurement box\|static test box]], P1-P7, that came before the carrier boards. |
