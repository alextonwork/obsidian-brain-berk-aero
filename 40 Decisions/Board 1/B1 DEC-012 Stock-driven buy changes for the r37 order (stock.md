---
aliases:
  - "B1 DEC-012"
tags:
  - decision
  - b1
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 1]]"
---

# B1 DEC-012 Stock-driven buy changes for the r37 order (stock

**Board:** [[Board 1]]  
**Record:** `DEC-012` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Decision | Stock-driven buy changes for the r37 order (stock re-checked 2026-11-15; no board change): (1) L2 cjiang FNR4018S2R2MT (C167804, 2.2 uH, [[Inductor saturation\|Isat]] 3.2 A, 59 mOhm, 4x4 mm) instead of SRN4018-2R2M; (2) C22/C23 CL21A226MAQNNNE 22 uF **25 V** 0805 instead of the 10 V CL21A226MPQNNNE; (3) 100 nF Yageo CC0603KRX7R9BB104 (50 V [[X7R and X5R dielectrics\|X7R]] [[Package types\|0603]]) instead of Samsung CL10B104KB8NNNC; (4) U3 ADXL375BCCZ (C579466) instead of the -RL7 reel listing; (5) BQ25622RYKR moves from LCSC to a Mouser backorder (out of stock at LCSC, DigiKey, Mouser and the TI store; Mouser expects stock 2026-11-16, DigiKey 2026-11-17), and [[Pyro current limiting resistor\|CRM2512-JW-4R7ELF]] moves from Newark to Mouser so both go in one cart. Supersedes the [[BQ25622]] store line of [[B1 DEC-011 L_BOOST1 and L1 buy Coilcraft XGL4020-102MEC instead of\|DEC-011]]. |
| Why | The original parts are out of stock. L2 footprint is the cjiang FNR4020S 4x4 mm [[Footprint\|land pattern]] ([[Pad size\|pads]] 1.1 x 3.7 mm at +/-1.5 mm), the same maker family as FNR4018S; L2 value field is '2.2uH 2A+' and the new part is 2.6 A rated, 3.2 A Isat. The 25 V cap keeps more capacitance under [[MLCC DC bias derating\|DC bias]]. BQ25620 is NOT a substitute: Table 5-1 shows it has D+/D- USB detection where BQ25622 has ILIM and TS_BIAS, and Board 1 uses CHG_ILIM and CHG_TS_BIAS. |
| Sources | [[TI BQ25622 datasheet\|SRC-002]] (Table 5-1 Device Comparison); [[NASA-STD-8739.10 EEE parts assurance\|SRC-014]] 5.3.1 (derating) |
| Requirements | [[B1 PWR-002 Charger terminates at 4.35 V for the LiHV cell\|PWR-002]], [[B1 PWR-003 5V_SYS supplies 3.13 A peak 1.58 A typical (estimated\|PWR-003]], [[B1 SENS-001 Sensors BMI088 IMU, ADXL375 high-g accel (SPI), BMP581\|SENS-001]] |
| Status | **ACCEPTED (2026-11-15, review thread, delegated by bro).** Basis: L2 fits its own FNR4020S land pattern; ripple about 0.34 A p-p at 5 V in / 3.3 V out / 1.5 MHz, so the peak at the 2 A IC rating is about 2.2 A, below the 3.2 A Isat; C22/C23 and 100 nF are the same footprint, equal or better; [[IMU\|ADXL375]] is a packing code only; BQ25622 and CRM2512 are store changes only, and CRM2512 must stay that exact MPN ([[B1 FND-016 Pyrorecovery is a hazardous function; failure behavior has\|FND-016]]). Not verified by the review thread: [[TLV62569]] current-limit value (an output short could push L2 past Isat briefly, as with the SRN4018). No gate change. Buying is bro's call. |
