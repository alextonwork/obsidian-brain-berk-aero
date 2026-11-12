---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[Carrier v3]]"
---

# Load cell counts per kg derivation

> [!question] What this calculates
> What the bench slope of about 20,800 counts/kg means electrically, and what full scale it implies.

## Formula
[[ADS1220]] output code for a [[Differential signal|differential]] input with gain $G$ and reference $V_{ref}$: $\text{code} = 2^{23}\,\dfrac{G\,V_{diff}}{V_{ref}}$. [[Ratiometric measurement|Ratiometric]] bridge: $V_{diff}/V_{ex} = S\,F/F_{FS}$ with $V_{ref} = V_{ex}$.

## Where it comes from
The ADC's full-scale differential range is $\pm V_{ref}/G$ over $\pm 2^{23}$ codes (24-bit two's complement). With the reference equal to the excitation, the code depends only on the bridge ratio.

## Worked example with our numbers
[[Programmable gain amplifier|Gain 128]], $V_{ref} = V_{ex} = 3.3$ V, slope 20,800 counts/kg:
$$\frac{V_{diff}}{V_{ex}}\Big|_{1\,\text{kg}} = \frac{20\,800}{2^{23}\times128} = 1.94\times10^{-5} = 19.4\ \mu\text{V/V per kg}$$
$$V_{diff}\big|_{1\,\text{kg}} = 19.4\,\mu\text{V/V}\times3.3\ \text{V} = 64\ \mu\text{V}$$
If the cell is a 2 mV/V type, full scale is $2\times10^{-3}/1.94\times10^{-5} \approx 103$ kg (an inference: check the label). In newtons: $20\,800/9.807 = 2\,121$ counts/N. The ADC saturates at $2^{23}/20\,800 \approx 403$ kg-equivalent, far beyond the cell.

## What it means
- One count is about 0.05 g: resolution is set by noise, not bits.
- Linearity above 2 kg still needs the kettlebell test.

## Sources
- [[TI ADS1220 datasheet]]

## Figures
![[plot_load_cell.png]]

## Related
- [[Load cell]]
- [[Tare and calibration]]
- [[ADS1220]]
- [[Ratiometric measurement]]
- [[Programmable gain amplifier]]
