---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
  - "[[Board 1]]"
---

# Untented vias per ECSS

> [!warning] Not chosen
> Leave [[Via|vias]] uncovered by [[Solder mask|solder mask]], as ECSS-Q-ST-70-12C prefers for space (no trapped contaminants under mask).

## Why we did not choose it
For [[Hand soldering|hand assembly]], exposed vias next to [[Pad size|pads]] invite solder bridges, and the board will not see vacuum. [[Carrier v3|The carrier]] records tenting as a deviation rather than complying ([[CV3 DEV-01 ECSS 70-12C vias not tented unless agreed deviation|DEV-01]]).

## What we chose instead
[[Tented via]]s by default.

## When it would be the right choice
Flight hardware for vacuum, where outgassing and trapped flux matter.

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Solder mask web and tented vias (7.8.2.2)]]

## Related
- [[Tented via]]
- [[Solder mask]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
