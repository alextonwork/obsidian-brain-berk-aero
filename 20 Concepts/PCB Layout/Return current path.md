---
aliases:
  - "return path"
  - "return current"
  - "return paths"
tags:
  - layout
  - grounding
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Return current path

> [!abstract] Definition
> The path the current takes back to its source. Every signal and power current flows in a loop; the "ground" half of the loop is the return path.

## On our boards

![[retpath_board1_pcb.png]]
**Board 1 PCB.** GPS_RF_IN (green) over solid In1 GND: its 1.575 GHz return flows in the plane directly below.

![[retpath_board1_3d.png]]
**Board 1 3D.**

![[return_path_frequency.gif]]
**GIF.** Above a few kHz the return current follows the path of least inductance, right under the signal.

## How it works (3 layers of "how?")

- **How?** At DC, return current spreads out and takes the lowest-resistance path.

  - **And how does that work?** Above roughly a few kHz it takes the lowest-inductance path: directly under the outgoing trace.

    - **And how does that work?** So the shape of the ground copper under a trace decides where the return flows.

## Why it matters (3 layers of "why?")

- **Why?** The [[Loop inductance|loop area]] between outgoing and return current sets inductance, radiation and pickup.

  - **But why?** Return currents of noisy circuits flowing under quiet ones cause shared-impedance noise.

    - **But why?** Placement therefore keeps the pyro return under the [[Pyro channel|pyro block]] and far from the sensors ([[Placement by noise and function]]).

## Sources
- [[TI SCAA082A High speed layout guidelines]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[TI SCAA082A High speed layout guidelines#Do not split ground planes or route over a gap]]

## Related
- [[Solid ground plane]]
- [[Plane splits]]
- [[Ground loop]]
- [[Common impedance coupling]]
- [[TI SCAA082A High speed layout guidelines]]
