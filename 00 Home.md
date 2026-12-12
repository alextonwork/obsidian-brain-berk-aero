---
tags:
  - moc
  - home
type: moc
cssclasses:
  - bk-moc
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
  B3 -- superseded by --> B3B[Board 3 rev B servo board]
  B2 -- rev B --> B2B[Board 2 rev B perception board]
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
| Per board | [[MOC Board 1]] · [[MOC Board 2 perception board]] · [[MOC Board 2 rev B perception board]] · [[MOC Board 3 gimbal board]] · [[MOC Carrier v3]] · [[MOC LC1]] · [[MOC LC paper design]] |

## How to read a concept note
1. **Definition** callout.
2. **How it works**: three nested "how?" layers, each answering the one above.
3. **Why it matters**: three nested "why?" layers.
4. **The math**, **How we used it** (with record links like FND-001), **How it fails if done wrong**.
5. **Alternatives we did not choose**: each is its own note in *45 Alternatives Not Chosen*.
6. **Sources**: library and datasheet notes, which link out to the PDF in *70 Sources/Library PDFs* and the web.

## Graph colours
Every note type has one colour, used in the graph, the folder list, the note title bar and the tag pills.

| Colour | Note type | Folder |
|---|---|---|
| <span style="color:#e8e8e8;font-size:1.4em">&#9632;</span> `#e8e8e8` | Maps of content | 01 |
| <span style="color:#ffd400;font-size:1.4em">&#9632;</span> `#ffd400` | Boards and systems | 10 |
| <span style="color:#00d0ff;font-size:1.4em">&#9632;</span> `#00d0ff` | Concepts | 20 |
| <span style="color:#a3e635;font-size:1.4em">&#9632;</span> `#a3e635` | Process and tools | 25 |
| <span style="color:#ff9a1f;font-size:1.4em">&#9632;</span> `#ff9a1f` | Parts | 30 |
| <span style="color:#ff4fd8;font-size:1.4em">&#9632;</span> `#ff4fd8` | Calculations | 35 |
| <span style="color:#2ecc71;font-size:1.4em">&#9632;</span> `#2ecc71` | Decisions and deviations | 40 |
| <span style="color:#ff3b3b;font-size:1.4em">&#9632;</span> `#ff3b3b` | Alternatives not chosen | 45 |
| <span style="color:#e74c3c;font-size:1.4em">&#9632;</span> `#e74c3c` | Findings and failures | 50 |
| <span style="color:#1abc9c;font-size:1.4em">&#9632;</span> `#1abc9c` | Changes | 55 |
| <span style="color:#3498db;font-size:1.4em">&#9632;</span> `#3498db` | Requirements | 60 |
| <span style="color:#5dade2;font-size:1.4em">&#9632;</span> `#5dade2` | Verification | 62 |
| <span style="color:#95a5a6;font-size:1.4em">&#9632;</span> `#95a5a6` | Unknowns | 65 |
| <span style="color:#b07cd8;font-size:1.4em">&#9632;</span> `#b07cd8` | Sources and rules | 70 |

If colours are missing: Settings (`Ctrl+,`) > Appearance > CSS snippets > turn on **berk-aero-colors**. Graph colours live in Graph view > Groups.

## Status
Generated 2026-11-12 from the three repos. Records keep their repo status (PROPOSED, OPEN, APPROVED by bro). Nothing here approves anything: gates and approvals are bro's call.

| Kind | Notes |
|---|---|
| concept | 232 |
| decision | 203 |
| requirement | 172 |
| source | 166 |
| finding | 153 |
| verification | 101 |
| unknown | 57 |
| rule | 32 |
| part | 32 |
| moc | 28 |
| alternative | 20 |
| calculation | 13 |
| change | 11 |
| board | 10 |
| deviation | 4 |
| system | 3 |

## Diagram
![[Berk Aero hardware map.excalidraw]]

## Your own notes and the plugins
- [[Start here]]: your folder *90 My notes*, never overwritten by the nightly rebuild. New notes there get the Templater "My note" template.
- Templates: Bench test log, Decision draft, Datasheet reading notes (Templater, `Alt+E`).
- Diagrams (Excalidraw, every box clickable): [[Berk Aero hardware map.excalidraw|hardware map]], [[Board 1 power tree.excalidraw|Board 1 power tree]], [[LC1 fire path.excalidraw|LC1 fire path]].
- Search everything including the PDFs: Omnisearch (`Ctrl+Shift+O` after you bind it). Related notes: Smart Connections side pane.
