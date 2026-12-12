---
aliases:
  - "B1 SRC-023"
  - "LC1 SRC-023"
  - "CV3 SRC-023"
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

# Sood PCB quality metrics that drive reliability

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-023`, [[LC1]] `SRC-023`, [[Carrier v3]] `SRC-023`

**Open the PDF:** [[PCB Quality Metrics that Drive Reliability.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)

## What it is
NASA GSFC slides (2020) on [[IPC classes|IPC-6012]] Class 3 nonconformance data, CAF versus glass style, finishes.

## How we used it
[[ENIG]] vs [[HASL]] ([[B1 FND-021 Surface finish not chosen; JLC default is lead-free HASL|B1 FND-021]]), CAF on 7628 glass (FND-023).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### CAF and 7628 glass
> [!quote] Page 6, slide 6. [[PCB Quality Metrics that Drive Reliability.pdf#page=6|Open the PDF at page 6]]
>
>  7628 Style
>
>  Fiber/resin interphase delamination occurs due poor glass treatment.

**How this ties to our boards:** Coarse 7628 glass leaves bigger resin gaps where copper can creep between holes (conductive anodic filament). Board 1 uses the JLC 7628 stackup, so FND-023 reviews hole-to-hole [[Clearance|spacing]] on high-voltage nets.

**Used in:** [[Conductive anodic filament]], [[JLC04161H-7628 stackup]], [[FR-4]], [[B1 FND-023 CAF risk on 7628 glass between closely spaced vias at]]
