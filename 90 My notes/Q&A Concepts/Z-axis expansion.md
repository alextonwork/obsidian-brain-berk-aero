---
aliases:
  - "Z-axis CTE"
  - "CTE"
  - "coefficient of thermal expansion"
  - "thermal expansion"
tags:
  - concept
  - qa
  - fab
  - material
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Z-axis expansion

> [!abstract] Definition
> How much a PCB grows in thickness per degree. The glass cloth holds the in-plane (X/Y) expansion to about 14-17 ppm/°C, close to copper's ~17, but nothing reinforces the thickness, so the resin expands about 60-80 ppm/°C there below $T_g$, and much more above.

## On our boards

![[drill_web_board1.png]]
**Board 1, from the PCB file.** 749 drilled holes; every via barrel is stretched by Z expansion in each reflow. Tightest pair circled.

![[z_axis_expansion.gif]]
**GIF.** Heating the board: the resin grows in thickness faster than the copper via barrel, which gets stretched.

## How it works (3 layers of "how?")

- **How?** Plated through-holes and vias are copper tubes running through the thickness, like rivets.

  - **And how does that work?** When the board heats, the resin around them grows in thickness faster than the copper can.

    - **And how does that work?** The copper barrel is stretched, and the resin between close holes is squeezed and sheared.

## Why it matters (3 layers of "why?")

- **Why?** Repeated stretching cracks via barrels, usually at the middle or at the inner-layer joints, giving intermittent opens.

  - **But why?** Close holes concentrate the strain in the web between them ([[FR-4 web fracture]]).

    - **But why?** Ways to reduce it: High-Tg laminate ([[Glass transition temperature]]), a thinner board, larger vias with thicker plating, and avoiding unnecessary reflows.

## The math
$$\varepsilon_{barrel} \approx (\alpha_{z} - \alpha_{Cu})\,\Delta T$$ e.g. $(70 - 17)\times10^{-6} \times 235 \approx 1.2\,\%$ mismatch below $T_g$, more above it. Copper yields at around 0.2-0.3 %, so every reflow plastically works the barrel a little.

## How we used it
Both [[Board 1]] and [[LC1]] are 1.6 mm FR-4 with 0.3 mm vias; see [[FR-4 web fracture]] for the closest hole pairs.

## Sources
- https://jlcpcb.com/blog/fr4-pcb-guide-material-specs-usage-tips
- https://www.youtube.com/watch?v=M8XuY3RsIKI&t=275

## Related
- [[Glass transition temperature]]
- [[FR-4 web fracture]]
- [[FR-4]]
- [[Via]]
- [[Thermal profile]]
