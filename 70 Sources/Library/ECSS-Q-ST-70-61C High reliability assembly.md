---
aliases:
  - "B1 SRC-015"
  - "LC1 SRC-015"
  - "CV3 SRC-011"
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
---

# ECSS-Q-ST-70-61C High reliability assembly

**Kind:** library document (shared reference library)  
**IDs:** [[Board 1]] `SRC-015`, [[LC1]] `SRC-015`, [[Carrier v3]] `SRC-011`

**Open the PDF:** [[High Reliability Assembly for Surface Mount and Through-Hole Connections.pdf]]  
**Web:** https://ecss.nl/standard/ecss-q-st-70-61c-high-reliability-assembly-for-surface-mount-and-through-hole-connections-8-april-2022/

## What it is
ESA standard for soldering and assembling SMT and THT parts for space hardware. Says parts heavier than 5 g shall be staked; requires inspectable joints and stress relief. It does not cover lead-free solder.

## How we used it
[[Staking]] the socketed [[Teensy 4.1|Teensy]] and heavy parts ([[B1 FND-015 Teensy and radio in friction sockets will walk out under|B1 FND-015]], carrier DEC-12, LR-15). Noted that JLC lead-free assembly falls outside this standard.
