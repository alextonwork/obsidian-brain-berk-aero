---
aliases:
  - "runtime"
tags:
  - power
  - battery
  - analysis
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[LC1]]"
  - "[[LC paper design]]"
  - "[[Board 1]]"
---

# Energy budget

> [!abstract] Definition
> How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing.

## How it works (3 layers of "how?")

- **How?** Start from the datasheet minimum capacity, not typical.

  - **And how does that work?** Apply a usable fraction (LC paper: 80 %) and a cold fraction (70 %).

    - **And how does that work?** Add a mission margin (25 %).

## Why it matters (3 layers of "why?")

- **Why?** A budget on typicals runs out early on a cold morning.

  - **But why?** LC paper: 2S 2.9 Ah min → 20.9 Wh, 16.7 Wh usable, 11.7 Wh cold.

    - **But why?** [[Board 1]] estimate: about 0.3 A, 1.5-2 h on 680 mAh.

## The math
$$E = V_{nom}\,C_{min} = 7.2\,\text{V}\times 2.9\,\text{Ah} = 20.9\ \text{Wh}$$ $$E_{cold} = 20.9\times0.8\times0.7 = 11.7\ \text{Wh}$$

## Related
- [[Power budget]]
- [[Li-ion 2S pack]]
