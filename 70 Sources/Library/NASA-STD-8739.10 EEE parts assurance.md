---
aliases:
  - "B1 SRC-014"
  - "LC1 SRC-014"
  - "CV3 SRC-016"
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

# NASA-STD-8739.10 EEE parts assurance

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-014`, [[LC1]] `SRC-014`, [[Carrier v3]] `SRC-016`

**Open the PDF:** [[ELECTRICAL, ELECTRONIC, AND ELECTROMECHANICAL (EEE).pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://standards.nasa.gov/standard/NASA/NASA-STD-873910

## What it is
NASA parts assurance standard. Sec. 5.3.1: derating requirements shall be specified for every part type, and a derating analysis shall be done. It does not give the numbers itself.

## How we used it
Drove capacitor voltage ratings on all three boards (B1 CHG-003, carrier derating.md, [[LC1 DEC-022 Capacitor voltage derating every ceramic runs at 50 % of|LC1 DEC-022]]).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Derating must be specified and analysed (5.3.1)
> [!quote] Page 20, 5.3.1. [[ELECTRICAL, ELECTRONIC, AND ELECTROMECHANICAL (EEE).pdf#page=20|Open the PDF at page 20]]
>
>  5.3.1 Derating
>
>  5.3.1.1 Derating is the reduction of electrical, mechanical and thermal stresses applied to a part during normal operation with respect to the part’s design limits in order to decrease the degradation rate and prolong the part’s expected life.
>
>  5.3.1.2 Project documentation shall specify derating requirements for all EEE part types in the design of the hardware.

**How this ties to our boards:** The standard says derating must exist and be analysed, but gives no numbers. The numbers come from EEE-INST-002 (ceramic caps 0.60 of rated voltage), used on Board 1 (CHG-003). The carrier proposes a stricter 50 % (LR-40, waiting on bro).

**Used in:** [[Derating]], [[MLCC DC bias derating]], [[CV3 LR-40 Derating shall be specified for each part type and analysed]], [[B1 CHG-003 Capacitor voltage ratings]]
