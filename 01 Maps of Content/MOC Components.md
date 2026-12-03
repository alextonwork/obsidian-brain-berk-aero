---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Components

[[00 Home]] · [[Glossary]]

> [!tip] Capacitors, dielectrics, derating, diodes, MOSFETs, fuses, packages.

16 notes.

| Note | What it is |
|---|---|
| [[C0G dielectric]] | Class 1 ceramic (also NP0): capacitance changes less than ±30 ppm/°C, has no DC-bias loss and no ageing. Low [[Dielectric constant\|permittivity]], so small values only. |
| [[Ceramic compression vs tension]] | Ceramics like the BaTiO₃ inside an MLCC are brittle: they hold up well when squeezed (compression) but break easily when pulled apart (tension). Rule of thumb:  |
| [[Derating]] | Using a part below its maximum rating (voltage, current, power, temperature) by a defined factor, so it lives longer and survives variation. NASA-STD-8739.10 re |
| [[Ferrite bead]] | A ferrite sleeve or chip that acts as a frequency-dependent resistor: near zero at DC, hundreds of ohms (mostly resistive) at tens to hundreds of MHz. Used to k |
| [[Flex crack]] | A crack in a ceramic chip capacitor caused by the board bending (Board flex), as opposed to a thermal-shock crack from soldering. It starts at the edge of a ter |
| [[Fuse]] | A deliberately weak conductor that melts open above its rated current for long enough. [[LC1]] F1 is an 8 A Littelfuse NANO2 451/453 in the fire supply. |
| [[Loop inductance]] | The inductance of a closed current path, proportional to the area it encloses. It sets the voltage spike $L\,di/dt$ when current changes fast, and how much the  |
| [[MLCC]] | **Multilayer ceramic capacitor**: dozens to hundreds of thin ceramic dielectric layers interleaved with metal electrodes, sintered into a block. The default dec |
| [[MLCC DC bias derating]] | Class 2 MLCCs (X5R/X7R) lose capacitance as DC voltage is applied, often 50-80 % at rated voltage in small packages, because the ferroelectric dielectric's perm |
| [[MLCC cracking]] | Cracks in a ceramic capacitor body from board flex (flex cracks, at the terminations) or thermal shock (from soldering). A cracked MLCC may work at first, then  |
| [[MLCC placement for board flex]] | Layout rules that keep ceramic capacitors, especially big ones, out of the places where the board bends most, so they don't get flex cracks. |
| [[MLCC terminations]] | The metal end caps on each end of a chip capacitor. They connect the internal plates and are the part that gets soldered to the pads. |
| [[MOSFET]] | A voltage-controlled transistor: gate voltage above threshold forms a channel between drain and source with resistance $R_{DS(on)}$. N-channel low-side switches |
| [[Package types]] | The physical part bodies used on the boards and what they mean for assembly: through-hole (THT), SOT-23, SOD-123, 0603/0805/1206/1210/2512 chips, SOIC, TSSOP/HT |
| [[Schottky diode]] | A metal-semiconductor diode: low forward drop (0.2-0.5 V) and very fast switching, but higher reverse leakage than a PN diode. |
| [[X7R and X5R dielectrics]] | Class 2 ceramics. X7R: −55 to +125 °C, ±15 %. X5R: −55 to +85 °C, ±15 %. High permittivity, but lose capacitance with DC bias and age logarithmically. |
