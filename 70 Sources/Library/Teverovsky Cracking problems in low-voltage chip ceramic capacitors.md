---
aliases:
  - "B1 SRC-024"
  - "LC1 SRC-024"
  - "CV3 SRC-019"
tags:
  - source
  - library
type: source
cssclasses:
  - bk-source
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
  - "[[Carrier v3]]"
  - "[[Board 2 perception board]]"
  - "[[Board 3 gimbal board]]"
  - "[[Board 3 rev B servo board]]"
  - "[[Board 2 rev B perception board]]"
---

# Teverovsky Cracking problems in low-voltage chip ceramic capacitors

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-024`, [[LC1]] `SRC-024`, [[Carrier v3]] `SRC-019`

**Open the PDF:** [[Cracking Problems in Low-Voltage Chip Ceramic Capacitors.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://nepp.nasa.gov/

## What it is
NASA NEPP report: chip [[MLCC|MLCCs]] crack from [[Board flex|board flex]] and from the heat shock of manual soldering; large chips crack more easily. Sec. 8.1 gives hand-soldering and cooling rules.

## How we used it
No MLCC 1210 or larger on Board 1 (except none); assembly rules FND-022; carrier keeps hand-soldered caps leaded (LR-41); LC1 FND-023 checks edge distances.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Larger chips crack more (1210 rule of thumb)
> [!quote] Page 31, sec. 3. [[Cracking Problems in Low-Voltage Chip Ceramic Capacitors.pdf#page=31|Open the PDF at page 31]]
>
>  o Orientation of the component on the board.
>
>  o Type of attachment, e.g. mounting with Ag-epoxy or soft terminations in the parts absorbs stress and reduces cracking.
>
>  o The height and thickness of the solder fillet, and presence of solder under the chip.
>
>  o The type of solder. According to some research [66] less cracking was observed when Pb-free alloys are used because high-temperature soldering process creates a higher compressive stresses in MLCCs after cooling. However, Adam [69] reported that because Pb-free solders are quite rigid, cracks are generally more likely during bending of the boards when Pb-free solders are used.
>
>  o Ceramic material (X7R capacitors are weaker compared to COG capacitors).
>
>  o The size of the chip (larger chips experience greater stress and have greater susceptibility to cracking). All researches indicate the effect of the chip size on results of flex cracking, so some application engineers utilize a rule of thumb that prohibits using MLCCs with a size of 1210 or larger.

**How this ties to our boards:** Board flex bends the chip; a longer chip sees more strain. LC1 FND-023 checks the [[Package types|1206]]/1210 caps against board edges and [[Mounting holes|mounting holes]]; C28 is C0G, which is stronger than X7R (same list, item 5).

**Used in:** [[MLCC cracking]], [[C0G dielectric]], [[X7R and X5R dielectrics]], [[LC1 FND-023 MLCC flexthermal cracking risk for large chips near edges]]

### Hand-soldering rules for MLCCs (8.1)
> [!quote] Page 63, 8.1. [[Cracking Problems in Low-Voltage Chip Ceramic Capacitors.pdf#page=63|Open the PDF at page 63]]
>
>  1. Direct contact by a soldering iron tip often causes thermal cracks, so the tip should be applied to the contact pad only. Use a soldering tip no greater than 0.120" [3.0 mm] in diameter, and transmit the heat through the soldering material to prevent contact with MLCC. The power of the soldering iron should be limited to 30 W (some manufacturers allow up to 60 W), and the duration of the process should not exceed 5 sec (preferably, a few seconds).
>
>  2. If lands are different, solder the smaller land first, and remove the tip quickly when the fillet is formed. The fillet should have a concave profile and be at least 25% of the chip height. Excess solder might cause mechanical stresses on components, increase the probability of flex cracking and thereby diminishing reliability. All thermal shock studies supported a moderate amount of solder, with excessive solder leading to a greater susceptibility to fault.

**How this ties to our boards:** These are the assembly rules attached to Board 1 (FND-022) and LC1: iron on the pad not the chip, short dwell, let it cool on its own, preheat. On the carrier the hand-soldered caps stay leaded (LR-41).

**Used in:** [[Hand soldering]], [[MLCC cracking]], [[CV3 LR-41 Manual soldering heat shock and board flex crack chip MLCCs]], [[B1 FND-022 Assembly can crack MLCCs (board flex, thermal shock) and]]
