---
aliases:
  - "LC1 FND-018"
tags:
  - finding
  - lc1
type: finding
cssclasses:
  - bk-finding
boards:
  - "[[LC1]]"
---

# LC1 FND-018 TLV3201AIDBVR shows no authorized distributor stock on

**Board:** [[LC1]]  
**Record:** `FND-018` in [04_reviews/findings_and_waivers.csv](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/04_reviews/findings_and_waivers.csv)

| Field | Value |
|---|---|
| Kind | sourcing |
| Finding | TLV3201AIDBVR shows no authorized distributor stock on Octopart (2026-11-12) |
| Source | bom/sourcing_2026-11-12.md; [[TI TLV3201 datasheet\|SRC-110]] |
| Requirements | [[LC1 LC1-004 Fire window is a once-per-arming one-shot, 1.2 to 1.8 s\|LC1-004]] |
| Current implementation | U8 TLV3201AIDBVR ([[Package types\|SOT-23]]-5) |
| Action to close | Perplexity 2026-11-12: TLV3201AIDBVR is ACTIVE but Mouser has 0 stock, next date 2027-02-18; LCSC lists it (C105188). Drop-in alternative TLV7031DBVR has the same DBV pinout (OUT 1, V- 2, IN+ 3, IN- 4, V+ 5, [[TI TLV7031 datasheet\|SRC-121]]), push-pull, pA input bias, in stock (Mouser 4,841, LCSC 86,935). Implemented 2026-11-12 per bro (prioritize in-stock parts): U8 is now TLV7031DBVR, see [[LC1 DEC-017 U8 TLV3201AIDBVR replaced by TLV7031DBVR (SOT-23-5, same\|DEC-017]] |
| Status | CLOSED (review thread, delegated by bro, 2026-11-12) |
