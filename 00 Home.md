---
tags:
  - moc
  - home
type: moc
---

# 00 Home

> [!abstract] What this vault is
> A map of everything in the PCBs we designed together: **Board 1** (VTVL flight computer), the **static test box** carrier boards v1/v2/v3, the **LC1** launch controller PCB and the **LC paper design** it comes from. Every term, part, rule, calculation, decision, failure and rejected option is its own note, linked to the others. Concept notes go three layers deep on *how* and *why*, show the math with our real numbers, say how it fails if done wrong, and link the alternatives we did not choose.

```mermaid
graph LR
  BOX[Static test measurement box] --> CV1[Carrier v1] --> CV2[Carrier v2] --> CV3[Carrier v3]
  VTVL[VTVL avionics system] --> B1[Board 1]
  VTVL --> B2[Board 2 perception board]
  VTVL --> B3[Board 3 gimbal board]
  LCP[LC paper design] --> LC1[LC1]
  B1 -- SYNC opto --> CV3
  LC1 -- UDP over Ethernet --> BOX
  B1 --- CASE[Pelican case integration]
  CV3 --- CASE
```

## Start here
- Boards: [[Static test measurement box]] · [[Carrier v3]] · [[VTVL avionics system]] · [[Board 1]] · [[LC paper design]] · [[LC1]] · [[Pelican case integration]]
- How we work: [[PCB evidence workflow]] · [[Gate status]] · [[Continuous integration]]
- Every term: [[Glossary]]

## Maps of content
| Topic | Map |
|---|---|
| Power | [[MOC Power]] |
| PCB layout and stackup | [[MOC PCB layout]] |
| Signals, buses, [[Galvanic isolation\|isolation]] | [[MOC Signals and isolation]] |
| Sensors and measurement | [[MOC Sensors and measurement]] |
| Pyro and launch safety | [[MOC Pyro and launch safety]] |
| Fabrication and assembly | [[MOC Fabrication and assembly]] |
| Components | [[MOC Components]] |
| Parts (ICs and modules) | [[MOC Parts]] |
| Worked calculations | [[MOC Calculations]] |
| Alternatives not chosen | [[MOC Alternatives not chosen]] |
| Process and tools | [[MOC Process and tools]] |
| Sources | [[MOC Sources]] |
| Requirements | [[MOC Requirements]] |
| Findings and failures | [[MOC Findings and failures]] |
| Decisions | [[MOC Decisions]] |
| Changes | [[MOC Changes]] |
| Verification | [[MOC Verification]] |
| Unknowns | [[MOC Unknowns]] |
| Library rules (carrier LR) | [[MOC Extracted library rules]] |
| Per board | [[MOC Board 1]] · [[MOC Carrier v3]] · [[MOC LC1]] · [[MOC LC paper design]] |

## How to read a concept note
1. **Definition** callout.
2. **How it works**: three nested "how?" layers, each answering the one above.
3. **Why it matters**: three nested "why?" layers.
4. **The math**, **How we used it** (with record links like FND-001), **How it fails if done wrong**.
5. **Alternatives we did not choose**: each is its own note in *45 Alternatives Not Chosen*.
6. **Sources**: library and datasheet notes, which link out to the PDF in *70 Sources/Library PDFs* and the web.

## Graph colours
Groups are set by tag in the graph view: boards, concepts, parts, calculations, alternatives, findings, decisions, requirements, sources and maps each have their own colour.

## Status
Generated 2026-11-12 from the three repos. Records keep their repo status (PROPOSED, OPEN, APPROVED by bro). Nothing here approves anything: gates and approvals are bro's call.

| Kind | Notes |
|---|---|
| concept | 223 |
| requirement | 122 |
| decision | 116 |
| source | 79 |
| finding | 70 |
| verification | 37 |
| rule | 32 |
| unknown | 28 |
| moc | 24 |
| alternative | 20 |
| part | 20 |
| calculation | 13 |
| change | 10 |
| board | 8 |
| deviation | 4 |
| system | 3 |
