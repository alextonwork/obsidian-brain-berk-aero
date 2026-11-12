---
aliases:
  - "LC1 DEC-017"
tags:
  - decision
  - lc1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[LC1]]"
---

# LC1 DEC-017 U8 TLV3201AIDBVR replaced by TLV7031DBVR (SOT-23-5, same

**Board:** [[LC1]]  
**Record:** `DEC-017` in [02_design/design_decisions.md](https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-12 |
| Decision | U8 TLV3201AIDBVR replaced by TLV7031DBVR ([[Package types\|SOT-23]]-5, same DBV pinout). Same nets, no layout change |
| Why | bro: prioritize parts in stock that arrive before the end of the month. [[Window comparator\|TLV3201]] has 0 Mouser stock until 2027-02 ([[LC1 FND-018 TLV3201AIDBVR shows no authorized distributor stock on\|FND-018]]). TLV7031 is push-pull with pA input bias, so the window RC timing is unchanged; slower propagation (µs) does not matter for a 1.2 to 1.8 s window |
| Sources | [[TI TLV7031 datasheet\|SRC-121]] (pinout, output type, input bias); [[TI TLV3201 datasheet\|SRC-110]] (TLV3201 pinout for comparison); [[Berk launch controller paper design\|SRC-101]] [[LCP D71 Keep the 8.3 s hardware floor below the 13.0 s firmware\|D71]] |
| Status | PROPOSED |
