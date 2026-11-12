---
aliases:
  - "GW12T-10BY"
  - "stepper motor"
tags:
  - part
type: part
cssclasses:
  - bk-part
boards:
  - "[[Board 3 gimbal board]]"
---

# GW12T-10BY stepper

> [!info] Part
> Small 5 V geared stepper motor with a self-locking worm gear, 39 Ohm coils, about 128 mA.

## What it does on our boards
- [[Board 3 gimbal board|Board 3]]: four of them move the vanes, on PicoBlade 4p connectors J4-J7 (1 B2, 2 B1, 3 A1, 4 A2) ([[B3 DEC-311 Motor connectors Molex PicoBlade 53261-0471 (1.25 mm, right|DEC-311]]).

## Why this part
The worm gear holds the vane when the driver is off, so a disabled driver is a safe state.

## What to watch
- Meter a lead before use: about 39 Ohm across pins 1-2 and 3-4, open between pairs (UNK-302).
- If it skips steps at 5 V, fit the 8 V boost (remove R1 first).

## Related
- [[TMC2300]]
