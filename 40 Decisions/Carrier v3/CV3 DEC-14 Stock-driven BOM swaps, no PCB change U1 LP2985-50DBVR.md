---
aliases:
  - "CV3 DEC-14"
tags:
  - decision
  - cv3
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Carrier v3]]"
---

# CV3 DEC-14 Stock-driven BOM swaps, no PCB change U1 LP2985-50DBVR

**Board:** [[Carrier v3]]  
**Record:** `DEC-14` in [02_design/design_decisions.md](https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Stock-driven [[BOM]] swaps, no PCB change: U1 [[LP2985]]-50DBVR -> LP2985A-50DBVR (same [[Package types\|SOT-23]]-5 pinout, tighter grade; original 0 at DigiKey until 2026-12-14); D2 stays [[Schottky diode\|BAT54S]],215 but is bought from LCSC (C47546, 248k in stock) because DigiKey has 0 until 2027-11-22 and BAT54S-7-F also 0; U2 Sharp PC817X3NSZ9F -> Lite-On LTV-817-C (same 817 DIP-4 pinout, same rank C [[Optocoupler\|CTR]] 200-400%); C8 47 nF test alternate KEMET C330C473J5G5TA -> C320C473J1G5TA (same 47 nF [[C0G dielectric\|C0G]] 5.08 mm radial, 100 V instead of 50 V; the 50 V C320C473J5G5TA was also non-stock to 2027-06-07) |
| Why (source) | DigiKey BOM Manager 2026-11-15 (bro screenshots): PC817X3NSZ9F non-stock until 2027-04-05, C330C473J5G5TA non-stock until 2027-05-17. bro rule 2026-11-12: prefer parts in stock now |
| Alternatives considered | Wait for 2027 restock; Everlight EL817(C) (also rank C, DIP-4) |
| Status | PROPOSED 2026-11-15 (workflow thread). DigiKey re-upload 2026-11-15: LTV-817-C in stock, C320C473J1G5TA 955 in stock |
