from core import N
F = '30 Parts'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

def P(title, what, role, why, watch, boards, sources=(), see=(), aliases=(), numbers=''):
    b = [f'> [!info] Part\n> {what.strip()}',
         '## What it does on our boards\n' + role.strip(),
         '## Why this part\n' + why.strip()]
    if numbers:
        b.append('## Key numbers\n' + numbers.strip())
    b.append('## What to watch\n' + watch.strip())
    if sources:
        b.append('## Sources\n' + '\n'.join(f'- [[{s}]]' for s in sources))
    N(title, F, '\n\n'.join(b), tags=['part'], aliases=aliases, kind='part', boards=boards, links=see)

P('BQ25622', 'TI single-cell Li-ion/LiPo switch-mode charger with power path (NVDC), I2C control, 3.5 A charge, BATFET with 6 A discharge OCP.',
  '- Board 1 **U8**: USB 5 V in, charges the 1S LiHV cell, makes VSYS for the boost.\n- ILIM 1.65k (1.5 A input limit), TS divider 4.12k/17.4k (β3950 NTC, 0-60 °C), I2C 0x6B.',
  'One chip does charging, power-path and protection, with an EVM and layout guide (TI SLUUCK2A). Its I2C lets firmware set the LiHV 4.35 V termination.',
  '- **Defaults to 4.2 V**: firmware must write VREG = 4.35 V at every boot ([[B1 PWR-002|PWR-002]]).\n- BATFET OCP 6 A caps total load ([[B1 FND-004|FND-004]], [[Battery current vs BATFET limit]]).\n- PMID cap loop must close on one layer ([[B1 FND-012|FND-012]]); BAT pin neck ([[B1 FND-028|FND-028]]).',
  [B1], ['TI BQ25622 datasheet', 'TI BQ25620 BQ25622 EVM user guide'], ['Power path charger', 'BATFET', 'PMID capacitor loop', 'LiHV cell', 'I2C'], ['U8'],
  numbers=r'$I_{IN,lim} = 1.5$ A; $V_{REG} = 4.35$ V (set); BATFET OCP 6 A for ~50 ms.')

P('TPS61088', 'TI 10 A-switch synchronous boost converter, 2.7-12 V in, adjustable output, 200 kHz-2.2 MHz, selectable PFM/forced PWM.',
  '- Board 1 **U9**: VSYS (3.3-4.35 V) → 5.0 V / 3.1 A for the Teensy, Boards 2/3 ports and CAN.\n- MODE = GND (forced PWM), 600 kHz, R_ILIM 56.2k, 1 µH XAL4020-102, 3× 22 µF 16 V out, 47 nF soft start (11 ms).',
  'It is one of very few boosts that deliver 3 A at 5 V from a single cell, with an integrated switch and a published layout example.',
  '- Output caps must sit right at VOUT/PGND ([[B1 FND-001|FND-001]], [[Hot loop]]).\n- FB divider must be at the FB pin ([[B1 FND-014|FND-014]]).\n- Inductor Isat 8.7 A vs 6.7 A worst peak; the 9.4-10.5 A limit only matters in a short.',
  [B1], ['TI TPS61088 datasheet', 'TI SLVA773 Five steps to a good boost layout'], ['Boost converter', 'Boost converter current calculation', 'Forced PWM mode', 'Soft start', 'Inductor saturation'], ['U9', 'boost IC'],
  numbers=r'$D = 0.34$ at 3.3 V in; $I_{in} \approx 5.2$ A avg, 6.2-6.7 A peak.')

P('TLV62569', 'TI 2 A synchronous buck converter, 2.5-5.5 V in, 0.6 V reference, SOT-23-6.',
  '- Board 1 **U11**: 3V3_D for GPS, radio and digital; ferrite to 3V3_A for sensors. Feedback gives 3.32 V.',
  'Small, cheap, enough current for sensors+radio+GPS (well under 1 A), runs from the 3.3-4.35 V cell.',
  '- Near dropout at low cell voltage (3.3 V in for 3.3 V out): the RFM96W on 3V3_D runs its own regulator in dropout; check 3.2-3.3 V at the module.\n- Input cap C21 2.6-2.8 mm from VIN on the same F.Cu ground.',
  [B1], [], ['Buck converter', 'Dropout voltage', 'Analog and digital supply split'], ['U11'],
  numbers=r'$V_{out} = 0.6(1+R_{top}/R_{bot}) = 3.32$ V.')

P('TPS2557', 'TI current-limited USB power-distribution load switch, adjustable limit 0.5-5 A via R_ILIM, soft start, fault flag, thermal shutdown.',
  '- Board 1 **U12/U13**: switch the 5 V ports J_PWR1/2 to Boards 2/3, EN active high with 100k pull-down (ports default off).',
  'Adjustable limit lets each port be set just above its board\'s peak, so a short on Board 2/3 cannot brown out Board 1.',
  '- Original R_ILIM 45.3k gave 2.16-2.68 A each, enough to pull ~9 A from the cell ([[B1 FND-004|FND-004]]); fixed with 53.6k and 68.1k ([[B1 DEC-003|DEC-003]]).\n- Needs 100 nF at IN ([[B1 FND-008|FND-008]]).\n- Exposed-pad vias needed proper thermal reliefs (KiCad 10 DRC, [[B1 FND-019|FND-019]]).',
  [B1], [], ['Load switch', 'TPS2557 current limit calculation', 'BATFET', 'Load shedding'], ['U12', 'U13', 'load switches'],
  numbers='R21 53.6k → 1.80-2.28 A; R23 68.1k → 1.39-1.82 A.')

P('Teensy 4.1', 'PJRC microcontroller board: NXP i.MX RT1062 Cortex-M7 at 600 MHz, 3.3 V I/O (not 5 V tolerant), microSD, Ethernet PHY pads (with kit), USB.',
  '- **Static test box / carrier**: the logger. Socketed on the carrier (J1). Pins: load cell 0/1/9/26/27, TC CS 2/3/4/5, SPI 13/12/11, pressure A0/A1 (14/15), SYNC_IN pin 7.\n- **Board 1**: flight computer MCU; SYNC_MCU on pin 3; RFM96W on SPI1 (`SPI1.setMISO(39)`).',
  'Fast, cheap, Arduino-compatible, with SD and Ethernet on one board, which matches the box\'s logging + live UDP requirement.',
  '- Inputs are 3.3 V only: every analog input is divided below 3.3 V (SYS-005).\n- VIN = VUSB unless the pad is cut ([[Teensy VIN VUSB pad]]).\n- Friction sockets walk out under vibration ([[B1 FND-015|FND-015]]).\n- Two Teensys on one laptop by USB tie grounds ([[Ground loop]]).',
  [B1, CV], ['PJRC Teensy 4.1 pinout cards'], ['Teensy VIN VUSB pad', 'SPI', 'SYNC link Board 1 to box', 'Ethernet', 'Static test box prototype stages'], ['Teensy', 'Teensy 4.1 MCU', 'Teensys'])

P('LP2985', 'TI 150 mA low-noise, low-dropout regulator, SOT-23-5, fixed output (5.0 V version here).',
  '- Carrier v3 **U1** LP2985-5.0: +5VA analog rail from the 2S VBAT for load-cell excitation (when J4 selects +5VA) and the pressure transducer option.',
  'Low noise for the bridge excitation, tiny, and the load is only about 17 mA so dissipation is negligible.',
  '- Needs a minimum output capacitance with the right ESR for stability; the datasheet differs between die versions, so C5 must be **4.7 µF** to cover both ([[CV3 FND-12|FND-12]]). Bro still has to decide C5.',
  [CV], ['TI LP2985 datasheet'], ['LDO', 'LDO dissipation calculation', 'Ratiometric measurement'], ['U1', 'LP2985-5.0'],
  numbers=r'$P_D = (8.4-5.0)\times17$ mA $= 58$ mW; $\Delta T \approx 12$ °C.')

P('BQ25886', 'TI standalone 2-cell boost charger from 5 V USB, no I2C, TS/NTC input, STAT output.',
  '- LC1 **U2**: charges the 2S 18650 pack from USB-C 5 V (no PD). STAT drives the CHG lamp. TS network 9.09k/174k with a 10k B3435 NTC maps to about 0-45 °C ([[LC1 DEC-011|DEC-011]]).',
  'No firmware involvement in charging ("hardware owns energy"); USB-C 5 V is the most available charger in the field.',
  '- Boost hot loop: SYS and PMID caps placed first and close ([[LC1 DEC-021|DEC-021]]).\n- Inductor rating vs ≥ 4 A need ([[LC1 FND-006|FND-006]]).\n- VBUS present disables the ARM LDO ([[Charger interlock]]).',
  [LC, LP], ['TI BQ25886 datasheet'], ['Battery charging CC-CV', 'NTC temperature window', 'NTC divider calculation', 'Charger interlock', 'Li-ion 2S pack'], ['U2', 'boost charger', '2S charger'])

P('S-8252', 'ABLIC 2-cell Li-ion protection IC: over-charge, over-discharge and over-current detection, driving two external back-to-back MOSFETs.',
  '- LC1 pack protection with **CSD17577Q3A** back-to-back FETs ([[LC1 DEC-004|DEC-004]]). Over-discharge at 3.0 V/cell = 6.0 V.',
  'The pack is "protected" in the spec; this does it on the board with a known part and datasheet application circuit.',
  '- Over-current trip ≈ 15.6-15.8 A (≈ 3× the fire current): it must not trip during a fire (pack_trip_margin 197 %).\n- Overcharge ceiling 8.55 V is the worst case used for fault currents.',
  [LC], ['ABLIC S-8252 datasheet'], ['Battery protection IC', 'Back-to-back MOSFETs', 'Li-ion 2S pack'], ['pack protection IC'])

P('TPS62177', 'TI 28 V, 0.5 A step-down converter with DCS-control and sleep mode, fixed 3.3 V version.',
  '- LC1 **U3**: MAIN 3.3 V from the 2S pack for the MCU, LCD, INA333, dividers, lamps, buzzer and watchdog.',
  'Wide input range covers 6-8.4 V and the dip during a fire; low quiescent current saves the pack.',
  '- Input cap at VIN/GND ([[LC1 DEC-013|DEC-013]]); output cap moved 10.9 → 3.1 mm ([[LC1 DEC-021|DEC-021]]).\n- During a fire VIN sags to about 5.15 V (vs 4.75 V min): 0.40 V margin.',
  [LC, LP], ['TI TPS62177 buck datasheet'], ['Buck converter', 'Battery sag'], ['U3', 'MAIN buck'])

P('TPS70933', 'TI 150 mA, 30 V input, ultra-low-Iq LDO, 3.3 V, with enable.',
  '- LC1 **U4**: the ARM rail, fed from VINT (after key and ABORT) through a 100 Ω 1 W clamp resistor; EN low when VBUS present. BZT52C3V6 zener on the output.',
  'Its 30 V input tolerates the pack directly; low current and an enable pin make it the natural "ARM exists only when..." switch.',
  '- If it fails shorted to its input, the 100 Ω + 3.6 V zener holds the ARM rail below the logic ratings (50 mA clamp, 0.18 W zener, 2.8× margin); ARM above 3.6 V is a critical fault (D44).\n- Headroom in fire: 0.96 V.',
  [LC, LP], ['TI TPS709 LDO datasheet'], ['LDO', 'Charger interlock', 'Key switch and ABORT'], ['U4', 'ARM LDO', 'TPS709'])

P('TPS26636', 'TI 4.5-60 V industrial eFuse with adjustable current limit, UVLO, and latch-off or auto-retry, HTSSOP-20 (PWP).',
  '- LC1 **U5**: the high-side fire switch. ILIM 3.74 kΩ → about 4.81 A (±7 %). MODE open = latch-off. UVLO 360k/100k ≈ 5.5 V. SHDN driven by HS_EN with 10k pull-down.',
  'Replaced the paper design\'s TPS259470L because that part\'s dual exposed-pad land pattern could not be verified; TPS26636 has a KiCad symbol and footprint and the same active current limit ([[LC1 DEC-002|DEC-002]]).',
  '- RON 30-53 mΩ costs about 2 % of fire-current margin ([[LC1 FND-005|FND-005]]).\n- Fine-pitch fire pins need pad-width stubs to a 0.6 mm bar ([[LC1 DEC-015|DEC-015]]).\n- Power while limiting into a low loop: 25 W; into a short 39 W, for at most the window.',
  [LC], ['TI TPS2663x eFuse datasheet'], ['eFuse', 'eFuse limit dissipation calculation', 'Hardware sequencer', 'TPS259470L eFuse'], ['U5', 'high-side eFuse'])

P('BETAFPV Lava II 680 mAh LiHV', 'A 1S 680 mAh LiHV (4.35 V full) drone battery on a BT2.0 pigtail.',
  '- Board 1 main battery: about 0.3 A draw, roughly 1.5-2 h runtime (estimate).',
  'Light, high-discharge, already in the VTVL kit.',
  '- Charge to 4.35 V only with VREG set ([[LiHV cell]]).\n- Check plug polarity with a meter before first connect.\n- No charging in the case on test day; LiPos go in fire bags.',
  [B1], [], ['LiHV cell', 'BQ25622', 'Energy budget'], ['Lava II', '680 mAh LiHV', 'Board 1 battery'],
  numbers=r'$E = 0.68\,\text{Ah}\times3.8\,\text{V} \approx 2.6$ Wh.')

P('STM32G071RB', 'ST Cortex-M0+ microcontroller, 64 MHz, 128 KB flash, 12-bit ADC (up to 16 channels), LQFP-64.',
  '- LC1 MCU ([[LC1 DEC-005|DEC-005]]): 11 ADC taps (each 1k + 100 nF), readbacks of COUNT_OK, USED, NOT_EXPIRED, WDOG_OK, HS_EN, LS_GATE and eFuse FLT through 1k. SWD on J9.',
  'Enough ADC channels and GPIO for every readback the paper design asks for, with an IWDG and RTC backup registers (lockout timer, watchdog-test flag).',
  '- It is the "information" side: it cannot fire alone ([[Dead bus fire path]]).\n- Startup must drive FIRE_REQ and FIRE_CMD low first.',
  [LC], ['ST STM32G071RB datasheet'], ['Launch controller state machine', 'Window watchdog', 'Hardware sequencer'], ['STM32', 'STM32G071', 'LC1 MCU'])

P('XAL4020-102', 'Coilcraft 1.0 µH shielded power inductor, Isat 8.7 A (30 % drop).',
  '- Board 1 boost inductor L_BOOST1 for the TPS61088.',
  'Low DCR and soft saturation in a 4 mm package.',
  '- 8.7 A Isat > 6.7 A worst-case peak, but below the IC\'s 9.4-10.5 A limit, so in an output short it saturates ([[Inductor saturation]]).\n- Stake it: heavy part.\n- Out of stock at Coilcraft Direct (2026-11-12): the r37 order buys Coilcraft XGL4020-102MEC instead, same footprint, 1 uH, lower DCR ([[B1 DEC-011 L_BOOST1 and L1 buy Coilcraft XGL4020-102MEC instead of|DEC-011]]).',
  [B1], [], ['Inductor saturation', 'Boost converter', 'Staking'], ['L_BOOST1', 'boost inductor'])

P('RFM96W', 'HopeRF 433 MHz LoRa transceiver module (Semtech SX1276), on an Adafruit-style breakout.',
  '- Board 1 telemetry radio on SPI1 ([[LoRa radio link]]).',
  'Long range at low power; fits ham-band operation.',
  '- Row spacing 25.4 mm (fixed from 26.67 mm).\n- VIN from 3V3_D, so its regulator is in dropout.\n- Antenna outside the case; check the box zero does not move while it transmits.',
  [B1], [], ['LoRa radio link', 'SPI'], [])


# nightly 2026-11-13: commentary on new Board 1 records (airframe input, r37 buy substitutions)
from records import EXTRA as _EX
_EX[('B1','DEC-010')] = "Board 1 r37 is a bench and static-test board: at 74 mm wide it cannot go in the 2 in prototype tube. The airframe consequences (RF through aluminium, tube width) are in FND-038 (numbered FND-032 until 2026-11-14); the tube-sized outline stays open under SYS-003."
_EX[('B1','FND-038')] = "An aluminium tube is a Faraday cage for 1575 MHz GPS and the 433 MHz LoRa link, so both antennas must sit outside the metal or behind an RF window. Both are already off-board connectors ([[GPS antenna feed]], [[LoRa radio link]]), so this is a mechanical/harness item, not a PCB change."
_EX[('B1','DEC-011')] = "A stock-driven buy substitution, not a design change: XGL4020-102MEC has the same 4 x 4 mm footprint and 1 uH value as [[XAL4020-102]], with lower DCR. Re-check the saturation margin against the boost peak current ([[Inductor saturation]]) when the parts arrive."

# nightly 2026-11-15: Board 1 library cross-check records (FND-032..037, PR #11 branch claude/board1-dec010)
_EX[('B1','FND-032')] = "Vibration can unseat or stall a micro-SD card mid-flight, so the robust pattern is to log to soldered memory in flight and copy to SD after landing (firmware item B1-FW-09). The optional W25Q128JV only fits under the Teensy with standard 8.5 mm headers, not low-profile sockets."
_EX[('B1','FND-035')] = "Board 1 r37 has no reverse-polarity protection or fuse on the battery net, so the protection is procedural: bench supply first, meter every pigtail, and an in-line 7.5 A fuse before any cell. The next revision must add both on the board."
_EX[('B1','FND-037')] = "This only confirms the pyro circuit already follows the usual two-stage arm/fire pattern ([[Pyro channel]]); it does not replace the human pyro review, which stays open (FND-016)."
