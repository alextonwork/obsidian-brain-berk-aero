---
aliases:
  - "evidence workflow"
  - "pcb-evidence-workflow"
  - "Gates 1-7"
  - "gated process"
tags:
  - process
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# PCB evidence workflow

> [!abstract] Definition
> bro's gated process for all PCB work (adopted 2026-11-08, `/mnt/project-files/pcb_evidence_workflow.md`): every requirement, assumption, source, finding, decision, change and verification gets a stable ID in a CSV/MD record, and the board moves through **Gates 1-7**. Claude is designer, reviewer and evidence clerk; **only bro closes a gate or approves a requirement, waiver or deviation.**

## How it works (3 layers of "how?")

- **How?** Records per board in `evidence/`: requirements.csv, assumptions_and_unknowns.csv (UNK), [[Library source check|source_register.csv]] (SRC), findings_and_waivers.csv (FND), design_decisions.md (DEC), CHANGES.md (CHG), verification_matrix.csv (VER) and [[Gate status|GATE_STATUS.md]].

  - **And how does that work?** Gates: 1 Requirements baseline, 2 Architecture, 3 Schematic, 4 Layout, 5 Fabrication release, 6 [[Bring-up procedure|Bring-up]], 7 Acceptance. Each lists what it needs, its state and who it waits on.

    - **And how does that work?** Rules: mark UNKNOWN/TBD instead of guessing; keep **executed** checks separate from **proposed** ones; cite a library SRC id (page/section) in every DEC/CHG/FND; commit and push after every change.

## Why it matters (3 layers of "why?")

- **Why?** An AI-assisted design can sound confident while being wrong; IDs and evidence make every claim checkable.

  - **But why?** Separating proposed from executed checks stops "we planned to test it" being read as "it was tested".

    - **But why?** Approval authority stays with the human who will build and fly the hardware. This whole vault is generated from those records: every record note links back to its CSV row.

## How we used it
[[Board 1]] (avionics-board), [[Carrier v3|carrier v3]] (static-test-rig), [[LC1]] (berk-launch-controller).

## Sources
- [[GSFC-STD-8001 QA requirements for PCBs]]
- [[NASA-STD-8739.10 EEE parts assurance]]
- [[bro research note on AI-assisted carrier workflow]]

## Related
- [[Gate status]]
- [[Continuous integration]]
- [[Release package]]
- [[Library source check]]
- [[Executed vs proposed checks]]
