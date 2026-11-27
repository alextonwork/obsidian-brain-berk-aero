---
aliases:
  - "delta-sigma"
  - "sigma-delta"
tags:
  - adc
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Carrier v3]]"
---

# Delta-sigma ADC

> [!abstract] Definition
> An ADC that samples very fast with a 1-bit (or few-bit) quantiser in a feedback loop and gets resolution by digital filtering and decimation.

## On our boards

![[dsig2_carrier_pcb.png]]
**Carrier v3 PCB.** ADS1220 #2 sockets J9/J10; #1 sits at J6/J7 by the load cell.

![[dsig2_carrier_3d.png]]
**Carrier v3 3D.**

![[delta_sigma_bitstream.gif]]
**GIF.** Oversample fast with a crude quantizer, then a digital filter averages: noise is pushed out of the band.

## How it works (3 layers of "how?")

- **How?** The modulator integrates the error between input and its 1-bit output and feeds it back.

  - **And how does that work?** Quantisation noise is pushed to high frequency ("noise shaping").

    - **And how does that work?** A digital low-pass (sinc) filter removes that noise and decimates to the output rate.

## Why it matters (3 layers of "why?")

- **Why?** It reaches 24 bits cheaply.

  - **But why?** Its filter has notches that can reject 50/60 Hz.

    - **But why?** It is slow compared with SAR ADCs, so [[Static test measurement box|the box]] runs thrust at 1 kSPS, plenty for a motor burn.

## Related
- [[ADS1220]]
- [[Anti-alias filter]]
