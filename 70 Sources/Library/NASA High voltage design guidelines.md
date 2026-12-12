---
aliases:
  - "B1 SRC-026"
  - "LC1 SRC-026"
  - "CV3 SRC-028"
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

# NASA High voltage design guidelines

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-026`, [[LC1]] `SRC-026`, [[Carrier v3]] `SRC-028`

**Open the PDF:** [[High Voltage Design Guidelines A Timely Update.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)

## What it is
Corona, partial discharge and Paschen breakdown in high-voltage space hardware.

## How we used it
Not applicable: highest voltage is about 13 V (Board 1 pyro), 8.4 V (carrier, LC1).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### What this document covers
> [!quote] Page 1, Abstract. [[High Voltage Design Guidelines A Timely Update.pdf#page=1|Open the PDF at page 1]]
>
>  Emphasis is on corona and Paschen breakdown as well as plasma effects for Low Earth Orbiting systems.

**How this ties to our boards:** Corona and Paschen breakdown start at hundreds of volts. Our highest voltage is about 13 V (Board 1 pyro), so none of this applies. It is registered so the source check knows we looked.
