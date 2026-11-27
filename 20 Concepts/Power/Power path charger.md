---
aliases:
  - "battery charger"
  - "charger"
  - "charger IC"
tags:
  - power
  - battery
  - concept
type: concept
cssclasses:
  - bk-concept
boards:
  - "[[Board 1]]"
  - "[[LC1]]"
---

# Power path charger

> [!abstract] Definition
> A battery charger IC that sits **between** the input (USB), the system rail and the battery, so the system can run from USB while the battery charges, or from the battery when USB is unplugged, with an internal switch (the [[BATFET]]) controlling battery current.

## On our boards

![[ppath_board1_pcb.png]]
**Board 1 PCB.** VBUS_USB (magenta) in, VSYS (green) out from U8 (BQ25622).

![[ppath_board1_sch.png]]
**Board 1 schematic.**

![[ppath_board1_3d.png]]
**Board 1 3D.**

![[power_path_bq25622.gif]]
**GIF.** The system runs from USB while charging, and from the battery when USB is absent.

## How it works (3 layers of "how?")

- **How?** A switching stage converts USB 5 V down to the system/charge voltage (BQ25622 is a buck-boost family charger; on [[Board 1]] it bucks from 5 V).

  - **And how does that work?** The BATFET connects SYS to BAT; when charging it limits current into the cell, when discharging it lets the cell carry the load.

    - **And how does that work?** A digital [[Launch controller state machine|state machine]] walks the charge through pre-charge, constant current (CC) and constant voltage (CV) phases, ending at the VREG termination voltage set over [[I2C]].

## Why it matters (3 layers of "why?")

- **Why?** One chip gives charging, power-path switching and protection in a 0.4 mm-pitch package.

  - **But why?** Its default VREG is 4.2 V but the [[BETAFPV Lava II 680 mAh LiHV|Lava II]] is a LiHV cell that needs 4.35 V, so firmware must write VREG over I2C at every boot ([[LiHV cell]]).

    - **But why?** Its BATFET has a 6 A over-current limit, which became a system constraint on how much the [[Load switch|load switches]] may draw ([[B1 FND-004 Port current limits 2.16-2.68 A each could pull about 9 A|B1 FND-004]]).

## How we used it
Board 1 U8 [[BQ25622]]: ILIM 1.65k for a 1.5 A input limit; TS divider 4.12k/17.4k for a β3950 [[NTC temperature window|NTC]] (0-60 °C window); 1 µH inductor; I2C address 0x6B. The layout went through REV-B and CHG-004 to put the [[PMID capacitor loop|PMID]] caps' ground on the IC layer ([[B1 FND-012 Charger PMID cap GND reaches pin 15 through In1 (2 layer|B1 FND-012]]).
![[board1_charger_before.png]]
![[board1_charger_after.png]]

## How it fails if done wrong
Wrong VREG → under-charged LiHV (lost capacity) or over-charged Li-ion (fire risk); PMID loop through layers → EMI and spikes; load beyond BATFET OCP → hiccup and brownout.

## Sources
- [[TI BQ25622 datasheet]]
- [[TI BQ25620 BQ25622 EVM user guide]]

## Related
- [[BATFET]]
- [[Battery charging CC-CV]]
- [[NTC temperature window]]
- [[PMID capacitor loop]]
- [[BQ25886]]
