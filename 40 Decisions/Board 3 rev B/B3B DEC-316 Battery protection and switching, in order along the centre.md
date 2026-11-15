---
aliases:
  - "B3B DEC-316"
tags:
  - decision
  - b3b
type: decision
cssclasses:
  - bk-decision
boards:
  - "[[Board 3 rev B servo board]]"
---

# B3B DEC-316 Battery protection and switching, in order along the centre

**Board:** [[Board 3 rev B servo board]]  
**Record:** `DEC-316` in [02_design/design_decisions.md](https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/02_design/design_decisions.md)

| Field | Value |
|---|---|
| Date | 2026-11-14 |
| Decision | Battery protection and switching, in order along the centre line: F1 10 A time-lag [[Package types\|1206]] fuse (150 A interrupt at 32 V) → Q2 AO4407A reverse-battery P-FET (gate to GND through 10k, body diode conducts until the channel turns on) → D2 SMBJ10A [[TVS diode\|TVS]] and 100 µF + 10 µF on VBAT → Q3 AO4407A high-side switch (100k gate [[Pull-up resistor\|pull-up]] to source, 10 nF [[Soft start\|soft-start]], 10k from gate to Q4 drain; Q4 2N7002 driven by DRV_EN) → R6 5 mΩ 4 W 2512 shunt (Isabellenhuette VMS-R005-1.0-U) with INA180A2 (gain 50) on ISERVO_ADC. VBAT is also divided 100k/39k to VBAT_ADC |
| Why | Reverse polarity blocks at Q2 (VGS = +VBAT turns it off). SMBJ10A VC 17 V stays under the buck's 18 V abs max; VRWM 10 V is above a full [[LiHV cell\|LiHV pack]]. Q3 gate sits at about −0.9 × VBAT (−6 V empty), inside ±25 V. 10 nF + 100k slows turn-on to limit the inrush into ~300 µF of rail capacitance. Shunt + INA180 lets firmware see stalls (13.2 A full scale) |
| Sources | [[B3B SRC-316 AO4407A 30 V P-channel MOSFET (SOIC-8)\|SRC-316]] (AO4407A VDS −30 V, ID −12 A, VGS ±25 V, Vth ≤ 3 V); [[B3B SRC-320 Battery input parts Amass XT30UPB-M vertical PCB plug; OTW\|SRC-320]] (SMBJ10A, fuse); [[B3B SRC-318 INA180 current-sense amplifier, gain 50 VV\|SRC-318]] (INA180 CM −0.2–26 V); [[B3B SRC-315 TPS56624x 3-V to 16-V input, 6-A synchronous buck converter\|SRC-315]] sec. 6.1 (18 V abs max) |
| Status | ACCEPTED (2026-11-14, review thread, delegated by bro) |
