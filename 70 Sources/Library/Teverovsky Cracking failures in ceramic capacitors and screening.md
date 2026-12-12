---
aliases:
  - "B1 SRC-025"
  - "LC1 SRC-025"
  - "CV3 SRC-020"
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

# Teverovsky Cracking failures in ceramic capacitors and screening

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-025`, [[LC1]] `SRC-025`, [[Carrier v3]] `SRC-020`

**Open the PDF:** [[Cracking Failures in Ceramic Capacitors and the Existing Screening and Qualification Procedures.pdf]] (you usually do not need to: the passages we used are quoted under *Key passages from the PDF* below)  
**Web:** https://nepp.nasa.gov/

## What it is
NASA NEPP paper on MLCC cracking mechanisms and why existing screens miss them.

## How we used it
Background for the [[MLCC]] rules. Screening itself is out of scope.

## Key passages from the PDF
The parts of this document we actually used, quoted word for word, with the page to jump to. You should not need to open the PDF for these.

### Conclusion
> [!quote] Page 18, slide 18. [[Cracking Failures in Ceramic Capacitors and the Existing Screening and Qualification Procedures.pdf#page=18|Open the PDF at page 18]]
>
>  Conclusion  Cracking remains the major cause of MLCCs’ failures in space instruments.  Cracking is due to a combination of built-in internal stresses, manufacturing defects and external, soldering-related stresses.  The most popular, CDR-style MLCCs are not screened by CSAM and do not have requirements for mounting during qualification.  Existing specifications are focused mostly on quality of as build capacitors and do not address properly effects of soldering.  S&Q of commercial MLCCs to MIL-like SCDs does not assure the same quality of the parts.

**How this ties to our boards:** Background only: screening is not something we do. It confirms the [[Hand soldering|hand-soldering]] rules above matter.

**Used in:** [[MLCC cracking]]
