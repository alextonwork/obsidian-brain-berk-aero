---
aliases:
  - "B1 DEC-013"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-013 JLC cart for REV-B r37 (2026-11-16; Gerbers unchanged)

**Board:** [[Board 1]]  
**Record:** `DEC-013` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | JLC cart for REV-B r37 (2026-11-16; [[Gerber files\|Gerbers]] unchanged): (1) [[SYNC link Board 1 to box\|J_BOX1]] = C54582897 XY-SM02B-GHS-TB, a JLC-stocked clone of SM02B-GHS-TB (C189893 short); (2) stackup JLC041611-7628 instead of [[JLC04161H-7628 stackup\|JLC04161H-7628]], which JLC no longer offers (amends [[B1 DEC-004 Stackup is JLC04161H-7628 with 1 oz inner copper (bro\|DEC-004]]); (3) R_PYRO1-4 not placed by JLC, hand-soldered, same MPN [[Pyro current limiting resistor\|CRM2512-JW-4R7ELF]] from Mouser; (4) [[Teensy 4.1\|Teensy]]/radio sockets Samtec SSW-124/109/105-01-T-S instead of Sullins PPTC401LFBN-RC (not stocked at DigiKey); (5) [[Pick and place file\|CPL]] rotation fixes from JLC's [[Placement by noise and function\|placement]] viewer (U2, U3, U5, U9, U10, [[TPS2557\|U12]], U13 -90; U6, [[TLV62569\|U11]], U14, Q1, Q11-Q14 +180) and J_USB1 +1 mm inward; U4, U8, D1-D4 checked, no change; (6) battery fuse Littelfuse 029707.5WXNV 7.5 A MINI in a 0FHM0001SXJ in-line holder. |
| Why | Stock and JLC availability. J_BOX1 is the signal-level SYNC input, not safety related. JLC041611-7628 keeps 1 oz inner; GPS 0.36 mm feed calculates to about 48 ohm ([[Prepreg and core\|prepreg]] 0.203 mm as shown in JLC's cart, no public page found) on a short run, no impedance control ordered. SSW insulator height 0.335 in (8.51 mm) per DigiKey listing, meets [[B1 FND-032 Flight log depends only on the Teensy micro-SD socket\|FND-032]]. |
| Sources | [[JLCPCB JLC04161H-7628 stackup data\|SRC-017]] (stackup, old code); JLC cart 2026-11-16 |
| Requirements | [[B1 GPS-001 u-blox MAX-M10S with active patch antenna on u.FL (3-5 V\|GPS-001]], [[B1 PWR-001 Battery 1S LiHV 680 mAh BETAFPV Lava II on BT2.0 pigtail\|PWR-001]] |
| Status | **ACCEPTED (2026-11-16, review thread, delegated by bro).** Conditions: bench check that a genuine GH plug latches in J_BOX1 and all pins contact; keep JLC 'Confirm parts placement: yes' and bro checks pin 1 on every IC and the USB-C position in JLC's confirmation picture before approving production (BRO_ATTENTION). [[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has\|FND-016]] stays open. Not verified by the review thread: Mouser stock, JLC price, clone connector dimensions. Gates unchanged. Paying is bro's. |
