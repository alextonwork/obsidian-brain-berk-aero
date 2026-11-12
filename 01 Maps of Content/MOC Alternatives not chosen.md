---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Alternatives not chosen

[[00 Home]] · [[Glossary]]

> [!tip] Every option we considered and rejected, with why and when it would be right.

19 notes.

| Note | What it is |
|---|---|
| [[1 uF film timing capacitor]] | The [[LC paper design\|paper design]]'s fire-window capacitor: 1 µF film, ±20 %, with R_W 2.15 MΩ. |
| [[15 A eFuse that never limits]] | Use an [[eFuse]] whose [[Current limiting\|current limit]] (about 15 A) sits far above any fire current, so it acts only as a switch and a short-circuit cut-off. |
| [[2S battery for Board 1]] | Run the [[VTVL avionics system\|VTVL]] [[Board 1\|flight computer]] from a [[Li-ion 2S pack\|2S pack]] and buck down to 5 V and 3.3 V instead of boosting from 1S. |
| [[3S pack for the launch controller]] | Use a three-cell (11.1 V nominal, 12.6 V full) Li-ion pack instead of 2S. |
| [[4-layer carrier board]] | Make [[Carrier v3\|carrier v3]] a 4-layer board with internal ground and power planes. |
| [[ADP7118 low-noise LDO]] | An ultra-low-noise, high-PSRR [[LDO]] class (e.g. ADI ADP7118) for the carrier's analog 5 V rail. |
| [[Coplanar waveguide for GPS]] | Route the [[GPS antenna feed\|GPS feed]] as [[Coplanar waveguide\|grounded coplanar waveguide]] (signal with ground [[Copper pour\|pour]] on both sides) instead of plain microstrip. |
| [[HASL surface finish for Board 1]] | Order Board 1 with JLC's default [[HASL\|lead-free HASL]]. |
| [[LDO for the 3.3 V rail]] | Make Board 1's or [[LC1]]'s 3.3 V with an LDO instead of a buck. |
| [[Linear regulator for 5 V from 1S]] | Make 5 V from the single cell with a linear regulator. |
| [[Long shielded pair to the ADS1220]] | Keep the [[ADS1220]] module next to the [[Teensy 4.1\|Teensy]] and run the [[Load cell\|load-cell]] signal to it as a long (shielded or guarded) pair. |
| [[Move load switches to the bottom edge]] | Rework option (b) in the Board 1 audit: put the [[TPS2557]] [[Load switch\|load switches]] and J_PWR ports at the bottom edge next to the boost, so the 5 V run is short. |
| [[Relay and MCU launch controller]] | The common hobby design: a microcontroller runs the countdown and closes a relay (or one [[MOSFET]]) that connects the battery to the [[igniter]]. |
| [[Single 2.2 ohm pyro limiter]] | One 2.2 Ω [[Package types\|2512]] resistor per [[Pyro channel\|pyro channel]], as the original Board 1 spec said ("2.2 Ω 3 W pulse 2512"). |
| [[Split AGND and DGND planes]] | Cut the [[Solid ground plane\|ground plane]] into an analog part and a digital part, joined at one point (often under the ADC). |
| [[TCAN1042V CAN transceiver]] | TI TCAN1042V, a common CAN FD transceiver, for Board 1. |
| [[TPS259470L eFuse]] | The paper design's original [[TPS26636\|high-side eFuse]] (TI TPS25947 family, R_ILM 698 Ω, about 4.8 A). |
| [[Thermal relief everywhere]] | Use thermal-relief spokes on every pad connected to a pour, SMD included. |
| [[Untented vias per ECSS]] | Leave [[Via\|vias]] uncovered by [[Solder mask\|solder mask]], as ECSS-Q-ST-70-12C prefers for space (no trapped contaminants under mask). |
