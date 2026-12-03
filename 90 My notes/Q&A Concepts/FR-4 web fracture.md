---
aliases:
  - "web fracture"
  - "FR4 web fracture"
  - "resin web fracture"
  - "drill web crack"
tags:
  - concept
  - qa
  - fab
  - reliability
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# FR-4 web fracture

> [!abstract] Definition
> A crack in the thin strip of [[FR-4]] (the "web") between two drilled holes, or in the thin web a [[V-score]] leaves, where the resin splits or comes away from the glass.

## On our boards

![[drill_web_board1.png]]
**Board 1, from the PCB file.** Every drilled hole coloured by its nearest-neighbour web (edge-to-edge). The tightest pair, 0.25 mm between two 0.3 mm vias, is circled.

![[drill_web_lc1.png]]
**LC1, from the PCB file.** Same map; tightest web 0.28 mm.

![[fr4_web_fracture.gif]]
**GIF.** Heat makes the resin grow in thickness faster than the copper via barrels; the thin web between two close holes takes the strain and cracks. Wider spacing gives the web more material.

## How it works (3 layers of "how?")

- **How?** The web between two close holes is a thin column of glass and resin, so any stress there is concentrated.

  - **And how does that work?** Four common causes: snapping V-scores or tabs by hand ([[Depanelization]]); reflow heat making the resin swell in thickness faster than the copper via barrels ([[Z-axis expansion]]); dull drills or fast feed rates; and uneven [[In-circuit test|ICT]] fixtures, poor support during placement, or over-torqued [[Standoff screws|mounting screws]].

    - **And how does that work?** The crack usually runs along the glass weave, where the glass-to-resin bond is weakest.

## Why it matters (3 layers of "why?")

- **Why?** The crack is a hollow path along the glass fibers. Under voltage and humidity, copper can grow along it ([[Conductive anodic filament|CAF]]) and short two vias or planes.

  - **But why?** It can also cut inner-layer traces or crack nearby via barrels, giving intermittent opens, and trapped moisture can blow layers apart during soldering ([[Delamination]]).

    - **But why?** Prevention: more drill-to-drill spacing (about 0.25-0.5 mm edge to edge, more for thicker boards), router or laser depaneling, High-Tg FR-4 for several lead-free reflows ([[Glass transition temperature]]), and IPC-A-600 / IPC-6012 inspection to tell harmless [[Crazing and measling|measling]] from rejectable crazing.

## The math
Thickness growth of the resin versus the copper barrel, below $T_g$: $$\Delta z = (\alpha_{z,resin} - \alpha_{Cu})\, h\, \Delta T$$ With $\alpha_z \approx 70$ ppm/°C, $\alpha_{Cu} \approx 17$ ppm/°C, $h = 1.6$ mm and $\Delta T = 235$ °C (25 → 260 °C): $\Delta z \approx 53\times10^{-6} \times 1.6 \times 235 \approx 0.020$ mm. Above $T_g$ the resin expands several times faster, so the real mismatch is bigger.

## How we used it
Computed from the PCB files (all vias and plated holes):
- [[Board 1]] closest drill-to-drill web is **0.25 mm** edge to edge, between two 0.3 mm vias near (53.0, 19.9) mm. That is right at the low end of the guideline.
- [[LC1]] closest is **0.28 mm**, a 0.3 mm and a 0.4 mm via near (154.9, 86.1) mm.
- Neither is a fab-rule violation, but both are worth widening if a respin touches those areas.

## How it fails if done wrong
A cracked web can pass every bench test, then short (CAF) or open (barrel crack) after thermal cycling or humidity: a [[Latent failure|latent failure]].

## Sources
- https://jlcpcb.com/blog/fr4-pcb-guide-material-specs-usage-tips
- https://www.protoexpress.com/blog/why-fr4-material-in-pcb-fabrication/
- https://www.aivon.com/blog/pcb-manufacturing/fr4-pcb-resin-void-causes-and-manufacturing-prevention/
- https://forums.raspberrypi.com/viewtopic.php?t=353452
- https://www.youtube.com/watch?v=M8XuY3RsIKI&t=275

## Related
- [[FR-4]]
- [[Crazing and measling]]
- [[Z-axis expansion]]
- [[Conductive anodic filament]]
- [[Delamination]]
- [[Depanelization]]
- [[V-score]]
- [[Glass transition temperature]]
