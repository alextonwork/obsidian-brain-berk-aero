---
tags:
  - calculation
  - math
type: calculation
cssclasses:
  - bk-calculation
boards:
  - "[[Carrier v3]]"
  - "[[LC1]]"
---

# LDO dissipation calculation

> [!question] What this calculates
> How hot [[Carrier v3|the carrier]]'s [[LP2985]] analog regulator runs.

## Formula
$$P_D = (V_{in} - V_{out})\,I_{out} + V_{in}I_Q,\qquad T_J = T_A + P_D\,\theta_{JA}$$

## Where it comes from
An [[LDO]] is a variable resistor in series with the load: all the current passes through it while it drops $V_{in}-V_{out}$. Heat flows to ambient through the package and board with [[Thermal resistance|thermal resistance]] $\theta_{JA}$ (°C/W).

## Worked example with our numbers
Carrier U1 LP2985-5.0, $V_{in} = 8.4$ V (full 2S), $I_{out} \approx 17$ mA, $\theta_{JA} = 205.4$ °C/W ([[Package types|SOT-23]]-5):
$$P_D = (8.4-5.0)\times0.017 = 0.058\ \text{W}$$
$$\Delta T = 0.058\times205.4 = 11.9\ ^\circ\text{C}$$
At 45 °C ambient: $T_J \approx 57$ °C, far below 125 °C.
For comparison, [[LC1]]'s MAIN 3.3 V at 50 mA from 8.4 V via an LDO would dissipate $(8.4-3.3)\times0.05 = 0.26$ W and waste 61 % of the power, which is why that rail is a buck.

## What it means
- Fine thermally; the LP2985's real constraint is output-capacitor stability ([[CV3 FND-12 found during v3 work) C5 2.2 uF 16 V X7R on the LP2985|FND-12]]).
- Keep it away from the thermocouple row anyway: 12 °C at the LDO spreads into the board ([[Cold-junction compensation]]).

## Sources
- [[TI LP2985 datasheet]]

## Related
- [[LDO]]
- [[LP2985]]
- [[Thermal resistance]]
- [[Junction temperature]]
- [[LDO for the 3.3 V rail]]
