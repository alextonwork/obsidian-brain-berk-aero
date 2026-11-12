---
tags:
  - moc
type: moc
cssclasses:
  - bk-moc
---

# MOC Power

[[00 Home]] · [[Glossary]]

> [!tip] Converters, chargers, batteries, protection, thermal and copper for current.

46 notes.

| Note | What it is |
|---|---|
| [[Analog and digital supply split]] | Feeding sensitive analog parts from a filtered branch of a rail ([[Board 1]] 3V3_A via a ferrite) or from a separate low-noise regulator (carrier +5VA via [[LP2985]]),  |
| [[BATFET]] | The internal [[MOSFET]] in a power-path charger that connects the battery to the system rail. Its over-current protection (OCP) shuts it off if battery discharge cu |
| [[Back-to-back MOSFETs]] | Two N-channel MOSFETs in series with their drains (or sources) joined, so their body diodes point opposite ways and the pair can block current in **both** direc |
| [[Battery charging CC-CV]] | The standard lithium charge profile: constant current (CC) until the cell reaches its termination voltage, then constant voltage (CV) while the current tapers,  |
| [[Battery protection IC]] | A small IC on a lithium pack that watches each cell and the pack current, and opens two back-to-back MOSFETs on over-charge, over-discharge or over-current. |
| [[Battery sag]] | The drop in battery terminal voltage under load because of the cell's internal resistance: $V = V_{oc} - I R_{int}$, worse when cold. |
| [[Boost converter]] | A switching regulator that makes an output voltage **higher** than its input by storing energy in an inductor while a low-side switch is on, then releasing it i |
| [[Buck converter]] | A switching regulator that makes a **lower** output voltage: a high-side switch chops the input, and an LC filter averages the chopped waveform to $V_{out} = D\ |
| [[Bulk capacitance]] | Larger capacitors (µF to mF) on a rail that hold up the voltage during slower load steps and supply the low-frequency part of a converter's ripple current. |
| [[Compensation network]] | The resistor-capacitor network on a converter's COMP pin that shapes the control loop's gain and phase so it responds fast but does not oscillate. |
| [[Copper weight]] | PCB copper thickness given as ounces per square foot: 1 oz ≈ 35 µm, 0.5 oz ≈ 17.5 µm. |
| [[Current limiting]] | Deliberately capping the current a source can deliver, so a fault (short, stall, low-resistance load) cannot draw destructive current. |
| [[Decoupling capacitor]] | A capacitor placed right at an IC's supply pin that supplies the fast current pulses the IC draws, so they do not have to travel from the regulator through the  |
| [[Dropout voltage]] | The minimum input-to-output difference at which an LDO still regulates. Below it the pass element is fully on and the output just follows the input minus $I |
| [[Energy budget]] | How long a battery runs the system: usable energy divided by average power, with margins for cold and ageing. |
| [[Feedback divider]] | Two resistors that scale a regulator's output down to its internal reference voltage; their ratio sets the output voltage. |
| [[Forced PWM mode]] | A converter mode that keeps switching at a fixed frequency even at light load (versus "PFM/auto" modes that skip pulses to save power). |
| [[Hold-up capacitor]] | A large capacitor meant to keep a system alive briefly through a supply drop (e.g. while writing a file before shutdown). |
| [[Hot loop]] | The current loop in a switching converter where current changes abruptly every cycle (high di/dt). Its area sets how much the converter radiates and how big its |
| [[IR drop]] | Voltage lost along a conductor because of its resistance: $V = IR$, with $P = I^2R$ turned into heat. |
| [[Inductor saturation]] | When the current through an inductor gets so high that its [[Prepreg and core\|core]] cannot store more magnetic flux, its inductance collapses and current rises very steeply. |
| [[Inrush current]] | The current spike when a discharged capacitor is suddenly connected to a supply: $i = C\,dv/dt$, limited only by source and wiring resistance. |
| [[Junction temperature]] | The temperature of the silicon die inside a package. It is what limits a part, and it is higher than the board temperature by $P\,\theta$. |
| [[LDO]] | A **low-dropout linear regulator**: a pass transistor in series with the load, controlled by an error amplifier, that drops the extra voltage as heat. "Low drop |
| [[Li-ion 2S pack]] | Two lithium-ion cells in series (2S), 6.0-8.4 V, nominal 7.2-7.4 V. [[LC1]] uses a 2S1P 18650 pack (assumed 2.9 Ah minimum). |
| [[LiHV cell]] | A "lithium high-voltage" lithium-polymer cell that charges to **4.35 V** instead of the standard 4.2 V, for about 5-10 % more energy. |
| [[Load shedding]] | Turning off non-essential loads when the battery runs low, to keep the essential ones (and the battery current) within limits. |
| [[Load switch]] | A small IC that switches a power rail on and off under logic control and limits the current through it, so a downstream short does not drag the source down. |
| [[NTC temperature window]] | A thermistor (negative temperature coefficient) on the battery, read by the charger's TS pin through a [[Voltage divider\|resistor divider]], so charging only happens between a cold |
| [[PMID capacitor loop]] | In the [[BQ25622]], PMID is the node between the input blocking FET and the high-side switch. The PMID capacitor and the IC's GND pin form the charger's highest-di/ |
| [[Power budget]] | A table of every load's typical and peak current on each rail, used to size regulators, switches, traces and batteries. |
| [[Power path charger]] | A battery charger IC that sits **between** the input (USB), the system rail and the battery, so the system can run from USB while the battery charges, or from t |
| [[Power pours]] | Wide copper areas ([[Copper pour\|zones]]) used for power nets instead of traces, to carry amps with little drop and heat. |
| [[Right-half-plane zero]] | A feature of boost (and buck-boost) converter dynamics: when the duty cycle increases to raise the output, the output first **drops** (because the switch is on  |
| [[Schottky OR diode]] | A [[Schottky diode]] in series with an alternative supply so that it can feed a rail without being back-fed (a "diode-OR"). |
| [[Soft start]] | A converter or switch feature that ramps its output up slowly at turn-on. |
| [[Switch node]] | The node between a converter's switch(es) and its inductor (SW). It swings between ground and the input/output voltage at the switching frequency with very fast |
| [[Switching frequency]] | How many times per second a converter switches. Set on the [[TPS61088]] by R_FREQ (270k → about 600 kHz). |
| [[Teensy VIN VUSB pad]] | On the [[Teensy 4.1]], VIN and VUSB are joined by a small cuttable pad. Unless it is cut, whatever is on VIN is also on the USB 5 V line. |
| [[Thermal resistance]] | How many degrees a part heats per watt dissipated along a path (°C/W). Lower is better. |
| [[Thermal shutdown]] | A built-in temperature sensor that turns an IC off near its junction limit (TPS2663x: about 154 °C). |
| [[Thermal vias]] | An array of plated holes under a part's exposed pad that conducts heat into inner and bottom copper. |
| [[Trace current capacity]] | How much current a PCB trace can carry for a given temperature rise, from IPC-2221 (older) or IPC-2152 (newer, more accurate) charts. |
| [[Under-voltage lockout]] | A circuit that keeps a device off until its supply is above a threshold, and turns it off if the supply falls below. |
| [[Vias per amp]] | A rule of thumb (TI SLVA773): use about one standard via per amp when a high current changes layers. |
| [[eFuse]] | An "electronic fuse": an integrated high-side MOSFET with a precise, fast **active current limit**, under-voltage lockout, enable/shutdown pin and thermal shutd |
