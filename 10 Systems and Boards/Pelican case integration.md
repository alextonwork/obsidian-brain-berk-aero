---
aliases:
  - "one Pelican case"
  - "case integration"
  - "Pelican case"
tags:
  - system
  - integration
type: system
cssclasses:
  - bk-system
---

# Pelican case integration

> [!abstract] What it is
> Both [[Board 1]] and the static-test-box carrier live in **one Pelican case** on test day. Interior measured about 425 × 327 mm (16¾ × 12⅞ in); Board 1 is 74 × 140 mm, carrier 150 × 100 mm, so both fit with room.

## Rules that come from sharing a case
1. **Grounds never tie.** The only link is [[SYNC link Board 1 to box|SYNC]] through an optocoupler ([[Galvanic isolation]]).
2. **Board 1 left of [[Carrier v3|the carrier]], rotated 180°**, so J_BOX1 faces carrier J19 and the GH lead is 80-100 mm.
3. **No USB to either [[Teensy 4.1|Teensy]] on test day.** Two USB cables to one laptop would tie the grounds through the laptop ([[Ground loop]]). Box talks over [[Ethernet]] (transformer-isolated), Board 1 over radio.
4. **Radio antenna on an RP-SMA bulkhead**, about +10 dBm, so [[LoRa radio link|433 MHz]] does not rectify into the [[ADS1220]] front end.
5. **Pyro leads twisted, in their own gland**, away from [[Load cell|load-cell]] and thermocouple cables.
6. About 25 mm height above Board 1 on M3 standoffs.

## Combined bench tests before the first live fire
1. No SYNC edges while Board 1 is unpowered, booting, reset.
2. One fire-command dry run gives exactly one sync in [[Static test measurement box|the box]] CSV.
3. No continuity between box GND and Board 1 GND or pyro negative.
4. Radio transmitting continuously: zero shift below about ±1 g.
5. Pyro dry fire into a [[Dummy load|dummy load]]: no spike on load cell or [[Thermocouple|thermocouples]].
6. 30 min closed case in the sun: no resets, files complete.
7. SYNC at J_SIG above 2.3 V when high with the box connected.
8. Board 1 bench current check.

Template to cut the tray: `/mnt/project-files/vtvl-avionics/case_layout_template.pdf` (print at 100 %, check the 100 mm bar).

## Related
- [[SYNC link Board 1 to box]]
- [[Board 1]]
- [[Carrier v3]]
