---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Parts

[[00 Home]] · [[Glossary]]

> [!tip] Every specific IC and module, with its job on our boards.

15 notes.

| Note | What it is |
|---|---|
| [[BETAFPV Lava II 680 mAh LiHV]] | A 1S 680 mAh LiHV (4.35 V full) drone battery on a BT2.0 pigtail. |
| [[BQ25622]] | TI single-cell Li-ion/LiPo switch-mode charger with power path (NVDC), [[I2C]] control, 3.5 A charge, [[BATFET]] with 6 A discharge OCP. |
| [[BQ25886]] | TI standalone 2-cell boost charger from 5 V USB, no I2C, TS/NTC input, STAT output. |
| [[LP2985]] | TI 150 mA low-noise, [[LDO\|low-dropout regulator]], [[Package types\|SOT-23]]-5, fixed output (5.0 V version here). |
| [[RFM96W]] | HopeRF [[LoRa radio link\|433 MHz]] LoRa transceiver module (Semtech SX1276), on an Adafruit-style breakout. |
| [[S-8252]] | ABLIC 2-cell Li-ion protection IC: over-charge, over-discharge and over-current detection, driving two external [[Back-to-back MOSFETs\|back-to-back MOSFETs]]. |
| [[STM32G071RB]] | ST Cortex-M0+ microcontroller, 64 MHz, 128 KB flash, 12-bit ADC (up to 16 channels), LQFP-64. |
| [[TLV62569]] | TI 2 A synchronous [[Buck converter\|buck converter]], 2.5-5.5 V in, 0.6 V reference, SOT-23-6. |
| [[TPS2557]] | TI [[Current limiting\|current-limited]] USB power-distribution [[Load switch\|load switch]], adjustable limit 0.5-5 A via R_ILIM, [[Soft start\|soft start]], fault flag, [[Thermal shutdown\|thermal shutdown]]. |
| [[TPS26636]] | TI 4.5-60 V industrial [[eFuse]] with adjustable current limit, [[Under-voltage lockout\|UVLO]], and latch-off or auto-retry, HTSSOP-20 (PWP). |
| [[TPS61088]] | TI 10 A-switch synchronous [[Boost converter\|boost converter]], 2.7-12 V in, adjustable output, 200 kHz-2.2 MHz, selectable PFM/forced PWM. |
| [[TPS62177]] | TI 28 V, 0.5 A step-down converter with DCS-control and sleep mode, fixed 3.3 V version. |
| [[TPS70933]] | TI 150 mA, 30 V input, ultra-low-Iq LDO, 3.3 V, with enable. |
| [[Teensy 4.1]] | PJRC microcontroller board: NXP i.MX RT1062 Cortex-M7 at 600 MHz, 3.3 V I/O (not 5 V tolerant), microSD, [[Ethernet]] PHY [[Pad size\|pads]] (with kit), USB. |
| [[XAL4020-102]] | Coilcraft 1.0 µH shielded power inductor, [[Inductor saturation\|Isat]] 8.7 A (30 % drop). |
