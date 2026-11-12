---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Board 1]]"
---

# TCAN1042V CAN transceiver

> [!warning] Not chosen
> TI TCAN1042V, a common CAN FD transceiver, for [[Board 1]].

## Why we did not choose it
Board 1 uses the TJA1051T/3 because the CAN Pal bench modules use the same chip, so bench tests transfer directly ([[B1 DEC-002 CAN transceiver is TJA1051T3 instead of TCAN1042V|DEC-002]]).

## What we chose instead
[[CAN bus|TJA1051T/3]].

## When it would be the right choice
If CAN FD or a different supply arrangement were needed.

## Related
- [[CAN bus]]
