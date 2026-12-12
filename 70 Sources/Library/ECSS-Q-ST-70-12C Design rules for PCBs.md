---
aliases:
  - "B1 SRC-006"
  - "LC1 SRC-006"
  - "CV3 SRC-010"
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

# ECSS-Q-ST-70-12C Design rules for PCBs

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-006`, [[LC1]] `SRC-006`, [[Carrier v3]] `SRC-010`

**Open the PDF:** [[Space product assurance Design rules for printed circuit boards.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://ecss.nl/standard/ecss-q-st-70-12c-rev-1-design-rules-for-printed-circuit-boards-30-april-2025/

## What it is
The European space standard for PCB design rules (Rev. 1, 30 Apr 2025): edge distances, pad and via sizes, solder mask, teardrops, [[MLCC]] size limits, analog/digital zoning, critical tracks, [[Test points|test points]], board marking.

## How we used it
Board 1: teardrops (DEC-005), no [[Via in pad|via in pad]] (CHG-002), board ID and revision on silk (FND-029), no tracks under components on outer layers (req 1200394, FND-025). Carrier: geometry rules LR-01..16 and zoning rules LR-20..24, tailored for ground use (DEV-01, DEV-02, DEV-04). LC1: background for vias and teardrops.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Edge and hole distances (Table 14-1)
> [!quote] Page 145, Table 14-1. [[Space product assurance Design rules for printed circuit boards.pdf#page=145|Open the PDF at page 145]]
>
> ```
>                 Dimension between track and PCB
>       A1                                                     0,7 mm
>                              edge
>                      Dimension between track and
>       A2                                                     1,0 mm                2,0 mm
>                           mechanical part
>                 Dimension between track and non-
>       A3                                                     0,4 mm
>                       plated through hole
>                  Dimension between via pad and
>       A4                                                     1,0 mm
>                   hole for mechanical function
>                      Dimension between track and
>       A5                                                     0,5 mm
>                                screw
>                      Dimension between conductive
>       A6                                                    0,25 mm
>                       surface pattern and PCB edge
>                 Dimension between edge of screw
>       A7                                                     1,0 mm                1,5 mm
>                       hole and PCB edge
> ```

**How this ties to our boards:** These are the numbers behind the carrier rules LR-01 to LR-04: tracks at least 0.7 mm from the board edge, via pads 1.0 mm from mounting holes, screw holes 1.0 mm from the edge. `tools/checks.py` on the carrier measures every one of them. Board 1 and LC1 use [[JLC capabilities|JLC limits]] plus these as a sanity check.

**Used in:** [[Edge clearance]], [[Mounting holes]], [[CV3 LR-01 Track to PCB edge ge 0.7 mm]], [[CV3 LR-02 Conductive surface pattern to PCB edge ge 0.25 mm]], [[CV3 LR-03 Via pad to mechanical hole ge 1.0 mm; track to screw ge 0.5]], [[CV3 LR-04 Screw hole edge to PCB edge ge 1.0 mm (1.5 mm recommended)]]

### Pad size for component holes (7.5.3d)
> [!quote] Page 52, 7.5.3 d. [[Space product assurance Design rules for printed circuit boards.pdf#page=52|Open the PDF at page 52]]
>
>  For component holes on solder side the minimum diameter of external pads should be the diameter of as-manufactured hole plus ≥ 0,8 mm.

**How this ties to our boards:** A plated hole drifts when it is drilled. A ring of at least 0.8 mm extra diameter keeps copper all the way round the hole after that drift (annular ring). The carrier v2 sockets had +0.7 mm, which is why LR-05 was flagged.

**Used in:** [[Annular ring]], [[Pad size]], [[CV3 LR-05 Component hole pad on solder side should be hole + ge 0.8 mm]]

### Pad size for vias (7.5.3f)
> [!quote] Page 52, 7.5.3 f. [[Space product assurance Design rules for printed circuit boards.pdf#page=52|Open the PDF at page 52]]
>
>  For via holes and component holes on component side the diameter of external pads should be the diameter of as-manufactured hole plus ≥ 0,6 mm.

**How this ties to our boards:** Same idea for vias: +0.6 mm. The v2 carrier vias were 0.3 mm drill on 0.6 mm pad (+0.3 mm), so they fail this rule (LR-06). JLC builds +0.3 mm fine; the ECSS number is a space-grade margin.

**Used in:** [[Via]], [[Annular ring]], [[CV3 LR-06 Via pad should be hole + ge 0.6 mm]]

### No slivers under 0.1 mm (7.7a)
> [!quote] Page 58, 7.7 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=58|Open the PDF at page 58]]
>
>  7.7 Design considerations for the prevention of sliver and peelable
>
>  a. All areas of the conductive patterns as well as areas of insulating dielectric shall have a dimension of ≥ 0,1 mm in X and Y direction after etch compensation, except for the case of fine pitch track width and spacing as specified in the clause 7.4.5 and 11.5.5.
>
>  NOTE This is done to prevent sliver or peelable see Figure 7-6.

**How this ties to our boards:** A thin strip of copper or of bare [[FR-4|laminate]] can peel or break off during etching and short something. That is why zones have a minimum width setting and why the carrier rule LR-07 exists.

**Used in:** [[Slivers]], [[Copper pour]], [[CV3 LR-07 Copper and dielectric features ge 0.1 mm]]

### Solder mask web and tented vias (7.8.2.2)
> [!quote] Page 60, 7.8.2.2 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=60|Open the PDF at page 60]]
>
>  7.8.2.2 Use of solder mask
>
>  a. In case solder mask is used, the following conditions shall be met:
>
>  1. solder mask is applied on bare copper and before surface finish,
>
>  2. the minimum width of solder mask between openings is ≥ 100 µm,
>
>  3. open via holes and PTH are non-tented with a clearance diameter of ≥ 150 µm larger than the drilled hole size,
>
>  NOTE 1 A tented via is an open through-going via hole or PTH that is covered (i.e.

**How this ties to our boards:** Item 2 is the 100 um mask web between openings (LR-08). Item 3 says vias stay open, not tented, because in space a covered via can trap flux and outgas. We tent vias on purpose on hand-built ground boards (fewer solder shorts), which is deviation DEV-01 and the alternative note on untented vias.

**Used in:** [[Tented via]], [[Solder mask dam]], [[Solder mask]], [[Untented vias per ECSS]], [[CV3 LR-08 Solder mask web ge 100 um; mask to board edge or NPTH ge]], [[CV3 LR-09 No tented vias (space)]], [[CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation]]

### Hatched copper planes (7.6a)
> [!quote] Page 57, 7.6 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=57|Open the PDF at page 57]]
>
>  7.6 Copper planes in rigid PCB
>
>  a. Copper planes should have additional openings in a grid format.
>
>  NOTE 1 For example, planes larger than 10 cm2 can be designed using a grid.

**How this ties to our boards:** The grid lets moisture escape from the laminate in vacuum. On the ground there is no vacuum, and a hatched plane has higher impedance, so we kept solid pours (DEV-02).

**Used in:** [[Hatched copper pours]], [[Solid ground plane]], [[CV3 LR-10 Large planes should be hatched for venting]], [[CV3 DEV-02 ECSS 70-12C large pours hatched deviation]]

### Teardrops on pads
> [!quote] Page 49, 7.4 e. [[Space product assurance Design rules for printed circuit boards.pdf#page=49|Open the PDF at page 49]]
>
>  Pads of AAD footprint should be designed with teardrop reinforcement
>
>  NOTE Pads in Figure 7-1 are not designed with teardrop reinforcement.

**How this ties to our boards:** Teardrops widen the joint between a track and its pad so a small drill drift or flexing does not crack it. Board 1 got teardrops in rev r33 (DEC-005).

**Used in:** [[Teardrop]], [[B1 DEC-005 Teardrops are generated by a script as KiCad teardrop]]

### No tracks under components on outer layers (req 1200394)
> [!quote] Page 46, 7.4 e, req 1200394. [[Space product assurance Design rules for printed circuit boards.pdf#page=46|Open the PDF at page 46]]
>
>  In case tracks are routed on external layers they should not be routed under components.

**How this ties to our boards:** A track under a part cannot be inspected or reworked, and it can short to the part body. This is one of the reasons for the keep-outs under the [[IMU|BMI088]] and [[Barometer|BMP581]] on Board 1.

**Used in:** [[Keepout rule area]], [[MEMS package stress]], [[B1 FND-025 BMI088 (U2) had a via at the package centre, a MISO track]], [[B1 FND-026 BMP581 (U4) had a GND track, pour and solder mask under the]]

### Board marking with part number and revision (6.4a)
> [!quote] Page 35, 6.4 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=35|Open the PDF at page 35]]
>
>  6.4 Traceability and marking
>
>  a. The PCB shall be marked with part number and revision number from the PCB definition dossier as given by the supplier.

**How this ties to our boards:** Every board must say what it is and which revision. Board 1 had no ID on the silkscreen until FND-029; LC1 and carrier v3 carry name and revision on silk.

**Used in:** [[Silkscreen]], [[B1 FND-029 Board had no board-level silkscreen text no battery or pyro]]

### Highly critical signals (13.13.2.3)
> [!quote] Page 141, 13.13.2.3 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=141|Open the PDF at page 141]]
>
>  13.13.2.3 Highly critical signals
>
>  a. Signals with high speed or high bandwidth or low amplitude or high resolution shall be identified as “highly critical”.
>
>  NOTE The performance degradation of such signals can affect the functionality of the equipment.

**How this ties to our boards:** The load-cell signal is a few millivolts full scale and the ADC resolves microvolts, so it is "low amplitude, high resolution": highly critical. That is why LC_SIG+/- got the shortest top-layer route on carrier v3 (~10 mm, was ~100 mm in v2).

**Used in:** [[Critical analog track]], [[Load cell]], [[CV3 LR-20 Low-amplitude, high-resolution analog signals are highly]], [[CV3 LR-21 Critical tracks should be on one layer, with vias minimised]]

### Zone management (13.12.2a)
> [!quote] Page 137, 13.12.2 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=137|Open the PDF at page 137]]
>
>  13.12.2 Zone management and routing
>
>  a. The layout of a PCB should be partitioned by using zone management where different logical blocks are physically separated from each other.
>
>  NOTE Different blocks to be separated in a board layout can be low speed (or static) links, analog links, power lines, high speed serial digital links, RF signals.

**How this ties to our boards:** Group the board into blocks (analog, digital, power, RF) and keep them apart. Carrier v3 has the [[ADS1220]] and load-cell inputs in one corner and the [[Teensy 4.1|Teensy]] and [[SPI]] on the other side; Board 1 keeps the boost and pyro away from the sensors.

**Used in:** [[Analog and digital zoning]], [[Placement by noise and function]], [[CV3 LR-22 Separate analog and digital zones; digital signals should]], [[CV3 LR-23 Use ground planes; route clock signals over unbroken]]

### Mixed analog and digital boards (13.14)
> [!quote] Page 142, 13.14 a-b. [[Space product assurance Design rules for printed circuit boards.pdf#page=142|Open the PDF at page 142]]
>
>  13.14 Mixed analog-digital PCB
>
>  a. Analog and digital circuitry on the same PCB should be separated from each other by zone management and shielding.
>
>  b. Planes of analog and digital circuitries should be separated.

**How this ties to our boards:** ECSS says planes should be separated, but 13.14c/d also allow one plane if splitting hurts. We chose one unbroken ground with zoning by placement, because a split under a crossing signal makes a big return loop (see the TI SCAA082A passage). That choice is carrier DEC-03 and the alternative note on split planes.

**Used in:** [[Split AGND and DGND planes]], [[Plane splits]], [[Analog and digital zoning]], [[CV3 LR-24 Analog and digital planes may be combined if splitting]]

### Track width into a through-hole pad (14.3.5a)
> [!quote] Page 152, 14.3.5 a. [[Space product assurance Design rules for printed circuit boards.pdf#page=152|Open the PDF at page 152]]
>
>  14.3.5 Fan out of PTH
>
>  a. The track width connecting to soldering pad of PTH should be maximum half of the diameter of the pad.

**How this ties to our boards:** A track wider than half the pad pulls heat away during hand soldering and gives a cold joint. Power tracks into terminal blocks on the carrier are checked against it (LR-12).

**Used in:** [[Thermal relief]], [[Hand soldering]], [[CV3 LR-12 Track width into a PTH pad should be le half the pad]]
