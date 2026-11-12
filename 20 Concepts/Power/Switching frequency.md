---
aliases:
  - "fsw"
  - "R_FREQ"
tags:
  - power
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
---

# Switching frequency

> [!abstract] Definition
> How many times per second a converter switches. Set on the [[TPS61088]] by R_FREQ (270k → about 600 kHz).

## How it works (3 layers of "how?")

- **How?** An internal oscillator charges a cap with a current set by R_FREQ.

  - **And how does that work?** Higher frequency → smaller inductor and caps but more switching loss.

    - **And how does that work?** Lower → bigger parts, less loss.

## Why it matters (3 layers of "why?")

- **Why?** It sets ripple, efficiency and where the noise sits in the spectrum.

  - **But why?** 600 kHz with a 1 µH inductor keeps ripple about 1.9 A on [[Board 1]].

    - **But why?** Keeping it away from sensitive bands (e.g. the ADC sample rate harmonics) avoids [[Anti-alias filter|aliasing]].

## The math
$$\Delta i_L = \frac{V_{in}D}{Lf}$$

## Related
- [[Boost converter]]
- [[Forced PWM mode]]
- [[Inductor saturation]]
