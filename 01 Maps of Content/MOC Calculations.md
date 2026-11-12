---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Calculations

[[00 Home]] · [[Glossary]]

> [!tip] Every worked calculation with formula, derivation and our real numbers.

13 notes.

| Note | What it is |
|---|---|
| [[Battery current vs BATFET limit]] | Whether the 5 V loads on [[Board 1]] can pull more current from the cell than the [[BQ25622]] [[BATFET]] allows (6 A over-current trip). |
| [[Boost converter current calculation]] | How much current the [[TPS61088]] draws from the cell, and how high the inductor current peaks, at the worst-case input voltage. |
| [[Continuity fault current calculation]] | The current that flows through the [[igniter]] during a [[Continuity sense\|continuity test]], and in the worst single fault, compared with [[All-fire and no-fire current\|no-fire]] and the strictest maker's test limit. |
| [[Fire current worst case calculation]] | The lowest fire current the [[LC1\|launch controller]] can deliver while still allowed to fire: cold battery, at the abort threshold, highest loop that still reads PRESE |
| [[Fire window calculation]] | How long the hardware [[Fire window one-shot\|fire window]] stays open after USED sets, including tolerances and leakage. |
| [[GPS microstrip calculation]] | What [[Track width\|trace width]] gives [[Microstrip impedance\|50 Ω]] for Board 1's [[GPS antenna feed\|GPS feed]] on the [[JLC04161H-7628 stackup]]. |
| [[IPC-2221 trace width calculation]] | How much current a trace can carry for a given temperature rise. |
| [[LDO dissipation calculation]] | How hot [[Carrier v3\|the carrier]]'s [[LP2985]] analog regulator runs. |
| [[Load cell counts per kg derivation]] | What the bench slope of about 20,800 counts/kg means electrically, and what full scale it implies. |
| [[NTC divider calculation]] | What voltage the charger's [[NTC temperature window\|TS pin]] sees across temperature, so the charge window lands where intended. |
| [[TPS2557 current limit calculation]] | What R_ILIM sets the [[TPS2557]] port current limits on Board 1, and how wide the min-max band is. |
| [[Trace resistance calculation]] | The resistance and [[IR drop\|voltage drop]] of a copper trace or neck. |
| [[eFuse limit dissipation calculation]] | How much power the [[TPS26636\|high-side eFuse]] burns while it is current-limiting into a low-resistance loop or a short, and whether it survives. |
