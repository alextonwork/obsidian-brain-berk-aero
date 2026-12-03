---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Fabrication and assembly

[[00 Home]] · [[Glossary]]

> [!tip] Files to the fab, finishes, assembly and reliability mechanisms.

26 notes.

| Note | What it is |
|---|---|
| [[Board flex]] | Bending of a PCB under a load that springs back when the load is removed. Also called board flexure. The capacitor damage it causes is a flex crack (MLCC cracki |
| [[BOM]] | The **bill of materials**: every part, its quantity, [[Reference designator\|reference designators]], value, footprint and an orderable part number. |
| [[Black pad]] | An ENIG defect: during immersion gold, the nickel is over-corroded, leaving a dark, phosphorus-rich layer that solder wets poorly. Joints look fine but fracture |
| [[Breakaway tabs]] | Small bridges of board that hold a PCB in its panel, usually perforated with a row of small holes (mouse bites) so they snap off cleanly. Used when the board is |
| [[Conductive anodic filament]] | **CAF**: copper filaments that grow inside the laminate along glass fibres between two conductors at different voltages (usually closely spaced [[Via\|vias]]), eventuall |
| [[Depanelization]] | Separating individual boards from the production panel after assembly: snapping V-score lines, breaking breakaway tabs, or cutting with a router, saw or laser. |
| [[Drill file]] | The Excellon file listing every hole: position, diameter and whether it is plated ([[NPTH and PTH\|PTH]]) or not (NPTH). |
| [[ENIG]] | Electroless nickel / immersion gold surface finish: about 3-6 µm Ni under 0.05-0.1 µm Au. Flat, solderable, good shelf life. |
| [[Electrochemical migration]] | **ECM**: metal ions dissolving at one conductor and depositing as dendrites toward another across a board *surface*, in the presence of moisture, bias and ionic |
| [[FR-4]] | The standard PCB laminate: woven fibreglass cloth in flame-retardant epoxy resin. $\varepsilon_r \approx 4.2$-4.6, glass transition 130-180 °C. |
| [[Gerber files]] | The industry file format (RS-274X / X2) that describes each PCB layer as 2D artwork: copper, [[Solder mask\|solder mask]], silkscreen, paste and [[Board outline\|outline]]. The fab plots them dire |
| [[HASL]] | Hot-air solder levelling: the board is dipped in molten (lead-free) solder and excess blown off with hot air knives. |
| [[Hand soldering]] | Soldering parts one at a time with an iron. [[Carrier v3\|The carrier]] boards are designed for it: through-hole wherever possible, only three SMD parts ([[LP2985]] [[Package types\|SOT-23]]-5, BAT54 |
| [[IPC classes]] | IPC-A-600/610 product classes: **Class 1** general electronics, **Class 2** dedicated service (most commercial), **Class 3** high-reliability (life support, aer |
| [[JLC DFM]] | JLC's web-based design-for-manufacture checker (JLCDFM): upload Gerbers, get a report of "danger" and "warning" items against their process. |
| [[JLC capabilities]] | JLCPCB's published manufacturing limits for standard orders: minimum track/space, drill, [[Annular ring\|annular ring]], via-to-via, copper-to-edge, silkscreen size and slot widt |
| [[Metal whiskers]] | Hair-like metal crystals (tin, zinc, cadmium) that grow spontaneously from plated surfaces under internal stress and can short adjacent conductors. |
| [[Parts order]] | The non-PCB purchase list for integrating and building: [[Optocoupler\|opto]] parts, connectors, caps, SD cards, [[Pyro current limiting resistor\|pyro limiter]] resistors. Prepared around $128 (2026-11-10 review) |
| [[Pick and place file]] | The CPL ([[Placement by noise and function\|component placement]] list): X, Y, rotation and side for every SMD part, used by the assembly machine. |
| [[Reflow soldering]] | Melting pre-applied solder paste on all [[Pad size\|pads]] at once by heating the whole board through a temperature profile (preheat, soak, reflow peak, cool). |
| [[Solder joint fatigue]] | Cracking of solder joints from repeated strain: thermal cycling (different expansion of part and board) or vibration (board flex). |
| [[Solder paste stencil]] | A laser-cut steel sheet with openings matching the SMD pads. Paste is squeegeed through it so every pad gets the right amount before parts are placed and reflow |
| [[Staking]] | Bonding heavy or tall parts and wires to the board with RTV or epoxy so vibration loads go through the adhesive, not the solder joints. |
| [[Surface finish]] | The coating on exposed copper pads that protects them until soldering. Options here: **HASL** (lead-free hot-air solder level, JLC default) and **ENIG** (electr |
| [[V-score]] | A V-shaped groove cut partway through the top and bottom of a PCB panel along a straight line, so the boards can be snapped apart after assembly. Also called a  |
| [[Warpage]] | A board that stays bowed or twisted with no load on it. IPC calls it bow and twist. Different from Board flex, which springs back when the load goes away. |
