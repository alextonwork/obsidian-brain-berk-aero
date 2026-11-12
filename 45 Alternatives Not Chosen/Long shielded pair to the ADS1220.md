---
tags:
  - alternative
type: alternative
cssclasses:
  - bk-alternative
boards:
  - "[[Carrier v3]]"
---

# Long shielded pair to the ADS1220

> [!warning] Not chosen
> Keep the [[ADS1220]] module next to the [[Teensy 4.1|Teensy]] and run the [[Load cell|load-cell]] signal to it as a long (shielded or guarded) pair.

## Why we did not choose it
That was [[Carrier v2|carrier v2]]: 106/102 mm on both layers with [[Via|vias]] ([[CV3 FND-01 Load-cell signals LC_SIG+- run 106 102 mm from J8 to the|FND-01]]). Every mm is pickup and thermocouple-EMF opportunity, and a PCB "shield" is never as good as just being short.

## What we chose instead
Move the ADC to the load-cell terminal: AIN1/AIN2 are 5-7 mm from J8, F.Cu only, no vias ([[CV3 DEC-05 ADS1220 1 module moved next to J8 (load-cell terminal)|DEC-05]]). The long run is [[SPI]], which is digital and robust.

## When it would be the right choice
When the sensor must be far from the converter (then use a twisted shielded cable, not a PCB trace).

## Sources
- [[ECSS-Q-ST-70-12C Design rules for PCBs]]

## Related
- [[Critical analog track]]
- [[Load cell]]
- [[ADS1220]]
