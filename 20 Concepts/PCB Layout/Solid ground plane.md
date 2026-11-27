---
aliases:
  - "ground plane"
  - "GND plane"
  - "reference plane"
  - "solid GND plane"
tags:
  - layout
  - grounding
  - emc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# Solid ground plane

> [!abstract] Definition
> A whole copper layer (or nearly whole) connected to ground with no tracks, slots or splits in it, sitting right under the signal layer.

![[board1_in1_gnd_plane.png]]

## On our boards

![[solid_plane_loop_inductance.gif]]
**GIF.** A plane right under the trace keeps the loop small. Rough $L\approx0.2\,\ell\,\ln(2s/w)$ nH/mm; the numbers are illustrative.

![[gndplane_board1_pcb.png]]
**Board 1 PCB.** Magenta = GND on the outer layers; In1 under everything is a solid GND plane (DEC-004 stackup).

![[gndplane_board1_3d.png]]
**Board 1 3D.**

## How it works (3 layers of "how?")

- **How?** Every signal trace and the plane under it form a transmission line; the [[Return current path|return current]] flows in the plane directly beneath the trace.

  - **And how does that work?** At high frequency the return current crowds under the trace because that path has the lowest inductance (smallest [[Loop inductance|loop area]]).

    - **And how does that work?** A continuous plane lets that happen for every signal at once, and every part grounds with one short via.

## Why it matters (3 layers of "why?")

- **Why?** Small loops mean low inductance, low radiation and low pickup — the single biggest noise-control step on a board.

  - **But why?** If the plane is cut, the return current detours around the cut and the loop opens up ([[Plane splits]]).

    - **But why?** That is why [[Board 1]] keeps In1 with no tracks at all, [[LC1]] has two solid inner planes, and [[Carrier v3|carrier v3]] keeps B.Cu 89 % copper with no B.Cu in the analog [[Copper pour|zones]].

## The math
Loop inductance of a trace of length $\ell$ at height $h$ over a plane, width $w$ (rough microstrip estimate): $$L \approx \frac{\mu_0 \ell}{2\pi}\ln\!\left(\frac{8h}{w}\right)$$ Halving $h$ (closer plane) or removing a detour cuts $L$ and the radiated field.

## How we used it
Board 1 In1 (verified by script: no tracks, no splits); carrier v3 B.Cu plane with "hops" only (DEC-01, DEC-02); LC1 In1 and In2 both GND (DEC-013).

## How it fails if done wrong
Routing on the plane layer, splitting it into [[Copper islands|islands]], or leaving long slots → return detours → crosstalk, EMI, ground bounce, ADC noise.

## Alternatives we did not choose
- [[Split AGND and DGND planes]]
- [[Hatched copper pours]]

## Sources
- [[TI SCAA082A High speed layout guidelines]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Hatched copper planes (7.6a)]]

![[TI SCAA082A High speed layout guidelines#Do not split ground planes or route over a gap]]

## Related
- [[Return current path]]
- [[Plane splits]]
- [[Stackup]]
- [[Analog and digital zoning]]
- [[GND stitching vias]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[TI SCAA082A High speed layout guidelines]]
