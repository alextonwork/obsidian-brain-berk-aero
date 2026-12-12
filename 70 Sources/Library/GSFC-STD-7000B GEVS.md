---
aliases:
  - "B1 SRC-016"
  - "LC1 SRC-016"
  - "CV3 SRC-017"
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

# GSFC-STD-7000B GEVS

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-016`, [[LC1]] `SRC-016`, [[Carrier v3]] `SRC-017`

**Open the PDF:** [[General Environmental Verification Standard (GEVS).pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://standards.nasa.gov/standard/GSFC/GSFC-STD-7000

## What it is
NASA Goddard General Environmental Verification Standard: verify every requirement, test function before and after environmental exposure, tailor levels to the mission.

## How we used it
Used as a framework only: bench tests instead of space test levels (B1 DOCS_REVIEW test plan, carrier verification matrix).

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Tailoring the verification plan
> [!quote] Page 19, 1.x. [[General Environmental Verification Standard (GEVS).pdf#page=19|Open the PDF at page 19]]
>
>  These guidelines are intended for use by GSFC projects and contractors and can be tailored to create a project specific verification plan and verification specification as discussed in section 2.1. GSFC projects should select from the options to fulfill the specific payload (spacecraft) requirements in accordance with the launch vehicle to be used, or to cover other mission-specific considerations.

**How this ties to our boards:** GEVS is written for spacecraft, but explicitly expects projects to tailor it. We keep its structure (verify every requirement, test before and after) and drop the space test levels.

**Used in:** [[Executed vs proposed checks]], [[Bring-up procedure]]

### Comprehensive performance test after each stage (2.3.2)
> [!quote] Page 49, 2.3.2. [[General Environmental Verification Standard (GEVS).pdf#page=49|Open the PDF at page 49]]
>
>  2.3.2 Comprehensive Performance Tests
>
>  A comprehensive performance test (CPT) should be conducted on each hardware element after each stage of assembly: component, subsystem and payload.

**How this ties to our boards:** Same idea as our bring-up: test each board after assembly, then again after it is integrated in the case.

**Used in:** [[Bring-up procedure]], [[Static test box prototype stages]]
