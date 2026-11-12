---
aliases:
  - "Sharp memory LCD"
  - "display"
  - "Adafruit 4694"
tags:
  - ui
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
---

# Memory LCD

> [!abstract] Definition
> A Sharp memory-in-pixel LCD: each pixel holds its state in a tiny SRAM cell, so the display is reflective, needs no backlight and draws microwatts while static.

## How it works (3 layers of "how?")

- **How?** Firmware writes lines over [[SPI]].

  - **And how does that work?** Pixels stay set without refresh; a periodic VCOM toggle prevents DC damage to the liquid crystal.

    - **And how does that work?** It reads like paper in sunlight; lamps cover low light.

## Why it matters (3 layers of "why?")

- **Why?** Launch controllers are used outdoors in sun where backlit LCDs wash out.

  - **But why?** Very low power on a [[Li-ion 2S pack|2S pack]].

    - **But why?** As a cabled module (Adafruit 4694) it adds no fine-pitch FPC to the PCB.

## How we used it
[[LC1]] J13 DISPLAY, Adafruit 4694 2.7 in, [[LC1 DEC-006 Display (Adafruit 4694 Sharp 2.7 in) and Ethernet (WIZ850io|DEC-006]].

## Sources
- [[Adafruit 4694 Sharp memory display]]

## Related
- [[LC1]]
- [[Quadrature encoder]]
