---
aliases:
  - "SYNC"
  - "SYNC pulse"
  - "SYNC link"
  - "J_BOX1"
  - "SYNC_BOX"
  - "SYNC_MCU"
tags:
  - interface
  - integration
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
---

# SYNC link Board 1 to box

> [!abstract] Definition
> The one-wire time-alignment link from [[Board 1]] ([[VTVL avionics system|VTVL]] flight computer) to the [[Static test measurement box|static test box]]. At the ignition command Board 1 sends a ~10 ms high pulse; the box's [[Teensy 4.1|Teensy]] timestamps the edge with `micros()` and writes a `sync` flag into its CSV, so thrust and flight-computer logs can be lined up.

## On our boards

![[sync_board1_pcb.png]]
**Board 1 PCB.** SYNC_MCU through R56 (1 kΩ) to J_BOX1; R55 (100 kΩ) keeps it low at reset.

![[sync_board1_sch.png]]
**Board 1 schematic.**

![[sync_board1_3d.png]]
**Board 1 3D.**

![[sync_pulse_timeline.gif]]
**GIF.** One edge timestamps ignition in the box log without joining the grounds (opto U2 on the carrier).

## How it works (3 layers of "how?")

- **How?** Board 1: SYNC_MCU is Teensy pin 3, 100 kΩ [[Pull-up resistor|pull-down]]. One branch goes through 100 Ω to the J_SIG SYNC bus ([[Board 2 perception board|Boards 2/3]]); a second branch goes through **1 kΩ** to **J_BOX1** (JST-GH 2-pin: 1 = SYNC_BOX, 2 = GND).

  - **And how does that work?** Box: a short twisted JST-GH lead goes to an opto perfboard; the PC817 transistor pulls Teensy pin 7 (carrier J1 pad 9) low against a 10 kΩ pull-up, so the box sees a falling edge ([[Optocoupler]]).

    - **And how does that work?** Firmware on the box accepts only 5-20 ms pulses and only while recording, but logs every edge. Two Teensy crystals drift about 20 ppm (≈10 ms in 10 min, typical), so the fire-event pulse aligns the burn much better than free-running clocks.

## Why it matters (3 layers of "why?")

- **Why?** Thrust (box) and attitude/pressure (Board 1) are logged by different clocks; without a common event you can only line them up by eye.

  - **But why?** The pulse must cross between a pyro system and a microvolt measurement system, so it goes through an opto ([[Galvanic isolation]]).

    - **But why?** It is not safety-critical: if the wire fails, logs can still be aligned from thrust onset. So the design favours simplicity over redundancy.

## The math
Clock drift over a session: $\Delta t = \text{ppm} \times 10^{-6} \times T = 20\times10^{-6} \times 600\ \text{s} = 12$ ms.
Opto margin: see [[Optocoupler]] (≈3× at CTR 50 %, ≥8× with rank B).

## How we used it
- Integration rounds 1-4 (2026-11-04): series resistor 470 Ω → bus clamp discovered → split into 100 Ω bus branch + 1 kΩ box branch.
- LOGGER_RDY (box → Board 1) was dropped: Board 1 had no free pin. The laptop enforces "box recording" with a checklist line.
- Bench tests: no sync edges through power-up/reset; exactly one sync per dry fire; SYNC at J_SIG still > 2.3 V high with the box connected.

## How it fails if done wrong
- Opto LED directly on the shared bus → bus clamped at 1.2 V → Boards 2/3 miss SYNC.
- No pull-down → SYNC floats during boot → false sync rows.
- Shared GND instead of opto → [[Ground loop]] into the [[Load cell|load cell]].

## Sources
- [[Box and Board 1 integration review]]
- [[Sharp PC817 datasheet]]
- [[JST GH series catalogue]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[NASA-HDBK-4001A Electrical grounding architecture#Interface isolation of at least 1 MOhm (5.3)]]

## Figures
![[plot_opto_ctr.png]]
![[plot_clock_drift.png]]

## Related
- [[Optocoupler]]
- [[Galvanic isolation]]
- [[Pelican case integration]]
- [[Board 1]]
- [[Carrier v3]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
