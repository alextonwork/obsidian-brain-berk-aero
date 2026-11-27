---
aliases:
  - "load cells"
  - "thrust sensor"
  - "load-cell"
tags:
  - sensor
  - analog
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Load cell

> [!abstract] Definition
> A metal beam with four **[[Strain gauge|strain gauges]]** bonded to it and wired as a [[Wheatstone bridge]]. Force bends the beam, the gauges stretch or compress, their resistance changes by a tiny fraction, and the bridge turns that into a millivolt-level [[Differential signal|differential]] voltage proportional to force.

## On our boards

![[lcell_carrier_pcb.png]]
**Carrier v3 PCB.** J8 (load cell) gets AVDD_SEL as excitation; J4 picks 3.3 V or +5VA.

![[lcell_carrier_3d.png]]
**Carrier v3 3D.**

![[load_cell_output.gif]]
**GIF.** Output is mV per volt of excitation; full scale is only millivolts, hence gain 128.

## How it works (3 layers of "how?")

- **How?** A strain gauge is a zig-zag foil resistor. Stretching it makes the foil longer and thinner, raising resistance: $\Delta R/R = GF \cdot \varepsilon$, with gauge factor $GF \approx 2$.

  - **And how does that work?** Four gauges are placed so two see tension and two compression, and wired as a bridge. Excitation goes in on red/black; the output comes out on green/white as a difference of a few mV per volt of excitation.

    - **And how does that work?** The [[ADS1220]] reads that difference with [[Programmable gain amplifier|gain 128]], using the same excitation as its reference ([[Ratiometric measurement]]), so the reading depends only on the bridge's resistance ratio, not on the supply voltage.

## Why it matters (3 layers of "why?")

- **Why?** Thrust is the primary measurement of the whole [[Static test measurement box|static test box]].

  - **But why?** The signal is tiny (tens of µV per kg) and sits on a 1.65 V [[Common-mode voltage|common-mode]], so every layout decision on [[Carrier v3|the carrier]] protects it: short single-layer traces, solid ground underneath, analog [[Copper pour|zone]] away from the [[Teensy 4.1|Teensy]] ([[Critical analog track]]).

    - **But why?** The 5th wire is the cable **shield**, grounded at one end: mistaking it for a signal was one of the bench lessons.

## The math
Bridge output for strain $\varepsilon$ with four active arms: $V_{out} = V_{ex}\cdot GF\cdot\varepsilon$. Spec'd as sensitivity $S$ in mV/V at full scale $F_{FS}$:
$$V_{out} = S\,V_{ex}\,\frac{F}{F_{FS}}$$
Measured on the bench: about **20,800 counts/kg** at 3.3 V excitation, gain 128, ~1 % linear from 100 g to 2 kg. See [[Load cell counts per kg derivation]].

## How we used it
- Carrier: J8 terminal, ADS1220 #1 AIN1/AIN2, traces 5-7 mm on F.Cu with no [[Via|vias]] ([[CV3 DEC-05 ADS1220 1 module moved next to J8 (load-cell terminal)|DEC-05]]); v2 had about 100 mm on both layers ([[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the|FND-01]]).
- J4 selects 3V3 or [[Analog and digital supply split|+5VA]] as excitation and reference.
- Still to do: kettlebell test at 5/10/20 kg; linearity above 2 kg not verified.

## How it fails if done wrong
- Long traces or traces over a [[Plane splits|split plane]] pick up noise and thermocouple EMFs.
- Taring before warm-up: zero drifts for 10-15 minutes as the gauges and electronics warm.
- Loose jumpers: contact resistance changes look like force.

## Alternatives we did not choose
- [[Long shielded pair to the ADS1220]]

## Sources
- [[TI ADS1220 datasheet]]
- [[Carrier KiCad handoff (kicad-carrier-handoff.md)]]
- [[Static Test Box Main Design]]

## From the library
The exact text this note relies on, quoted from the PDF (click the page link to open it there).

![[ECSS-Q-ST-70-12C Design rules for PCBs#Highly critical signals (13.13.2.3)]]

![[NASA-HDBK-4001A Electrical grounding architecture#Signal returns isolated from shields (5.2.3)]]

## Figures
![[plot_load_cell.png]]

## Related
- [[Wheatstone bridge]]
- [[Ratiometric measurement]]
- [[ADS1220]]
- [[Programmable gain amplifier]]
- [[Tare and calibration]]
- [[Strain gauge]]
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]
- [[NASA-HDBK-4001A Electrical grounding architecture]]
