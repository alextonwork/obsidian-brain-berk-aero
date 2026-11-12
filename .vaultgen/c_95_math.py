from core import N
F = '35 Calculations'
B1, CV, LC, LP = 'Board 1', 'Carrier v3', 'LC1', 'LC paper design'

def M(title, question, formula, derivation, worked, meaning, boards, see=(), sources=(), img=None, aliases=()):
    b = [f'> [!question] What this calculates\n> {question.strip()}',
         '## Formula\n' + formula.strip(),
         '## Where it comes from\n' + derivation.strip(),
         '## Worked example with our numbers\n' + worked.strip()]
    if img:
        b.append(f'![[{img}]]')
    b.append('## What it means\n' + meaning.strip())
    if sources:
        b.append('## Sources\n' + '\n'.join(f'- [[{s}]]' for s in sources))
    N(title, F, '\n\n'.join(b), tags=['calculation', 'math'], kind='calculation', boards=boards, links=see, aliases=aliases)

M('Boost converter current calculation',
  'How much current the TPS61088 draws from the cell, and how high the inductor current peaks, at the worst-case input voltage.',
  r'''$$D = 1 - \frac{V_{in}}{V_{out}},\qquad I_{in,avg} = \frac{V_{out}\,I_{out}}{\eta\,V_{in}},\qquad \Delta i_L = \frac{V_{in}\,D}{L\,f_{sw}},\qquad I_{pk} = I_{in,avg} + \frac{\Delta i_L}{2}$$''',
  r'''**Volt-second balance:** in steady state the inductor's average voltage over a cycle is zero. On-time: $+V_{in}$ for $DT$. Off-time: $V_{in}-V_{out}$ for $(1-D)T$. So $V_{in}D = (V_{out}-V_{in})(1-D)$, giving $V_{out}/V_{in} = 1/(1-D)$.
**Power balance:** $P_{in} = P_{out}/\eta$, so $I_{in} = V_{out}I_{out}/(\eta V_{in})$; in a boost the inductor carries the input current.
**Ripple:** during the on-time $V_L = V_{in} = L\,\Delta i/(DT)$.''',
  r'''$V_{in} = 3.3$ V (cell near empty), $V_{out} = 5.0$ V, $I_{out} = 3.1$ A, $\eta = 0.90$, $L = 1\,\mu$H, $f_{sw} = 600$ kHz.
$$D = 1 - 3.3/5.0 = 0.34$$
$$I_{in} = \frac{5.0\times3.1}{0.90\times3.3} = 5.22\ \text{A}$$
$$\Delta i_L = \frac{3.3\times0.34}{10^{-6}\times6\times10^{5}} = 1.87\ \text{A}\quad\Rightarrow\quad I_{pk} = 5.22 + 0.94 = 6.16\ \text{A}$$
The audit used 6.7 A with extra margin (lower efficiency at the extreme).''',
  r'''- The inductor must not saturate below the peak: XAL4020-102 Isat 8.7 A > 6.7 A. ✔
- The cell supplies over 5 A, so the BQ25622's BATFET (6 A OCP) is close: see [[Battery current vs BATFET limit]].
- 5 A pulses at 600 kHz are why the [[Hot loop]] layout matters.''',
  [B1], see=['Boost converter', 'TPS61088', 'Inductor saturation', 'Battery current vs BATFET limit'], sources=['TI TPS61088 datasheet', 'TI SLVA773 Five steps to a good boost layout'])

M('Battery current vs BATFET limit',
  'Whether the 5 V loads on Board 1 can pull more current from the cell than the BQ25622 BATFET allows (6 A over-current trip).',
  r'''$$I_{bat} = \frac{V_{out}\,I_{5V}}{\eta\,V_{bat}}\quad\text{must stay}\ < 6\ \text{A}$$ Solving for the lowest safe cell voltage: $V_{bat,min} = \dfrac{V_{out} I_{5V}}{\eta \times 6\ \text{A}}$''',
  r'''Same power balance as the boost: everything on 5V_SYS comes through the boost, and the boost's input is the battery current through the BATFET. Lower cell voltage → more current for the same power.''',
  r'''**Original design ([[B1 FND-004|FND-004]]):** each port limit 2.16-2.68 A; both ports at limit ≈ 5.4 A on 5 V:
$$I_{bat} = \frac{5\times5.4}{0.9\times3.3} \approx 9.1\ \text{A} \gg 6\ \text{A}$$
**Budgeted peak** (PWR-003: 3.13 A on 5V_SYS, estimate): $I_{bat} = \frac{5\times3.13}{0.9\times3.3} = 5.27$ A, under 6 A.
**After the fix** (R21 53.6k → max 2.28 A, R23 68.1k → max 1.82 A): both ports in limit at once is 4.1 A, giving $V_{bat,min} = \frac{5\times4.1}{0.9\times6} = 3.8$ V (Claude's check). So a double port fault below 3.8 V could still trip the BATFET; this is why [[B1 DEC-003|DEC-003]] also needs the firmware load shed below 3.5 V, and why it rests on UNK-002 (real Board 2/3 currents).''',
  r'''- The port limits bound a *fault*; the budget bounds *normal* use.
- Tripping the BATFET mid-flight browns out the flight computer: the reason for [[Load shedding]].
- Measure Boards 2/3 currents (UNK-002) before trusting the margin.''',
  [B1], see=['BATFET', 'Load switch', 'Load shedding', 'TPS2557 current limit calculation', 'BQ25622'], sources=['TI BQ25622 datasheet'])

M('TPS2557 current limit calculation',
  'What R_ILIM sets the TPS2557 port current limits on Board 1, and how wide the min-max band is.',
  r'''Datasheet eq. 1 gives min and max bands versus $R_{ILIM}$. Across the three values used here the band midpoints fit $I_{LIM} \approx \dfrac{109\ \text{k}\Omega\cdot\text{A}}{R_{ILIM}}$ (fit by Claude from the repo's numbers, not the datasheet equation).''',
  r'''The device mirrors a fraction of the switch current into the ILIM pin; the current limit trips when the mirrored current develops a fixed voltage across $R_{ILIM}$. So the limit is inversely proportional to $R_{ILIM}$, with process spread giving a ±10-12 % band.''',
  r'''| $R_{ILIM}$ | Band (datasheet eq. 1) | Midpoint | $R\times I_{mid}$ |
|---|---|---|---|
| 45.3 kΩ (original) | 2.16-2.68 A | 2.42 A | 109.6 |
| 53.6 kΩ (R21, port 1) | 1.80-2.28 A | 2.04 A | 109.3 |
| 68.1 kΩ (R23, port 2) | 1.39-1.82 A | 1.61 A | 109.3 |''',
  r'''- Each limit sits just above its board's estimated peak (B2 1.58 A, B3 1.19 A), so it acts only as short protection.
- The band, not the nominal, matters when adding up worst cases.''',
  [B1], see=['Load switch', 'TPS2557', 'Battery current vs BATFET limit'])

M('LDO dissipation calculation',
  'How hot the carrier\'s LP2985 analog regulator runs.',
  r'''$$P_D = (V_{in} - V_{out})\,I_{out} + V_{in}I_Q,\qquad T_J = T_A + P_D\,\theta_{JA}$$''',
  r'''An LDO is a variable resistor in series with the load: all the current passes through it while it drops $V_{in}-V_{out}$. Heat flows to ambient through the package and board with thermal resistance $\theta_{JA}$ (°C/W).''',
  r'''Carrier U1 LP2985-5.0, $V_{in} = 8.4$ V (full 2S), $I_{out} \approx 17$ mA, $\theta_{JA} = 205.4$ °C/W (SOT-23-5):
$$P_D = (8.4-5.0)\times0.017 = 0.058\ \text{W}$$
$$\Delta T = 0.058\times205.4 = 11.9\ ^\circ\text{C}$$
At 45 °C ambient: $T_J \approx 57$ °C, far below 125 °C.
For comparison, LC1's MAIN 3.3 V at 50 mA from 8.4 V via an LDO would dissipate $(8.4-3.3)\times0.05 = 0.26$ W and waste 61 % of the power, which is why that rail is a buck.''',
  r'''- Fine thermally; the LP2985's real constraint is output-capacitor stability ([[CV3 FND-12|FND-12]]).
- Keep it away from the thermocouple row anyway: 12 °C at the LDO spreads into the board ([[Cold-junction compensation]]).''',
  [CV, LC], see=['LDO', 'LP2985', 'Thermal resistance', 'Junction temperature', 'LDO for the 3.3 V rail'], sources=['TI LP2985 datasheet'])

M('GPS microstrip calculation',
  'What trace width gives 50 Ω for Board 1\'s GPS feed on the JLC04161H-7628 stackup.',
  r'''Hammerstad-Jensen microstrip (with $u = w_{eff}/h$):
$$Z_0 = \frac{60}{\sqrt{\varepsilon_{eff}}}\ln\!\left(\frac{f(u)}{u} + \sqrt{1+\frac{4}{u^2}}\right),\quad f(u) = 6 + (2\pi-6)e^{-(30.666/u)^{0.7528}}$$
$$\varepsilon_{eff} = \frac{\varepsilon_r+1}{2} + \frac{\varepsilon_r-1}{2}\left(1+\frac{10}{u}\right)^{-ab}$$
plus a thickness correction that widens $w$ slightly for copper thickness $t$.''',
  r'''A microstrip is a conductor above a ground plane with dielectric below and air above. Its impedance $Z_0 = \sqrt{L'/C'}$ depends on the ratio of width to height (more width = more capacitance = lower $Z_0$) and on the effective permittivity, which lies between air and FR-4 because some field is in air. Hammerstad and Jensen fitted closed-form expressions to field solutions, accurate to about 1 %.''',
  r'''$h = 0.2104$ mm (7628 prepreg to In1), $\varepsilon_r = 4.4$, $t = 35\,\mu$m (1 oz):
| Width | $\varepsilon_{eff}$ | $Z_0$ (thin) | $Z_0$ (with $t$) |
|---|---|---|---|
| 0.20 mm (original) | 3.16 | 72.8 Ω | **68.0 Ω** |
| 0.36 mm (r36) | 3.32 | 53.5 Ω | **51.0 Ω** |
Solder mask lowers it another 1-2 Ω. Wavelength on the board at 1.575 GHz: $\lambda = c/(f\sqrt{\varepsilon_{eff}}) = 3\times10^8/(1.575\times10^9\times1.82) \approx 105$ mm; the 6.1 mm feed is $\lambda/17$.
Mismatch of the old trace: $\Gamma = (68-50)/(68+50) = 0.15$, return loss $-20\log 0.15 = 16$ dB.''',
  r'''- 0.36 mm is right **only** for JLC04161H-7628: pick that stackup at order (UNK-003).
- At $\lambda/17$ even the old 68 Ω would have been a small loss; the fix is cheap insurance.''',
  [B1], see=['Microstrip impedance', 'GPS antenna feed', 'JLC04161H-7628 stackup', 'Reflection', 'Dielectric constant'], sources=['JLCPCB JLC04161H-7628 stackup data'], img='plot_microstrip_z0.png')

M('IPC-2221 trace width calculation',
  'How much current a trace can carry for a given temperature rise.',
  r'''$$I = k\,\Delta T^{0.44}\,A^{0.725}$$ with $A$ in mil² (width × thickness), $\Delta T$ in °C, $k = 0.048$ (outer layers) or $0.024$ (inner layers).''',
  r'''An empirical fit (IPC-2221, from older IPC charts) to measured temperature rise of traces in still air. Heat generated $I^2R$ grows as current squared; heat lost grows with surface area and temperature rise; the exponents come from fitting that balance.''',
  r'''LC1 FIRE netclass: 0.8 mm × 35 µm = 31.5 mil × 1.38 mil = 43.4 mil². At $\Delta T = 10$ °C:
$$I_{outer} = 0.048\times10^{0.44}\times43.4^{0.725} = 2.03\ \text{A},\qquad I_{inner} = 1.02\ \text{A}$$
That is the *continuous* rating. The fire current (≤ 5.3 A) flows for at most 1.8 s, so heating is limited by the copper's heat capacity, not the steady state: $\Delta T \approx \frac{I^2 R\,t}{m c}$ ([[Trace current capacity]]).
Board 1 GPS-width 0.36 mm outer: 1.14 A at 10 °C rise (irrelevant, it carries µA).''',
  r'''- IPC-2221 is conservative for short pulses and for traces over planes.
- Continuous power paths (5V_SYS, VSYS) are poured, not traced, because a 3 A trace would need ~1.5 mm at 10 °C.''',
  [LC, B1], see=['Trace current capacity', 'Track width', 'Copper weight', 'Power pours', 'Trace resistance calculation'])

M('Trace resistance calculation',
  'The resistance and voltage drop of a copper trace or neck.',
  r'''$$R = \frac{\rho\,L}{w\,t}\,[1 + \alpha(T-20)],\quad \rho_{Cu} = 1.72\times10^{-8}\ \Omega\,\text{m},\ \alpha = 0.00393/^\circ\text{C}$$ Sheet resistance of 1 oz copper: $R_\square = \rho/t \approx 0.49$ mΩ per square.''',
  r'''Ohm's law for a uniform bar: resistance grows with length and shrinks with cross-section. Counting "squares" ($L/w$) times $R_\square$ is the quick way.''',
  r'''Board 1 BAT neck ([[B1 FND-028|FND-028]]): $w = 0.2$ mm, $L = 1.3$ mm, $t = 35\,\mu$m → 6.5 squares:
$$R = 6.5\times0.49\ \text{m}\Omega \approx 3.2\ \text{m}\Omega,\quad P = I^2R = 5^2\times0.0032 = 80\ \text{mW}$$
A 107 mm, 0.5 mm wide trace (like the original 5V_SYS run, [[B1 FND-002|FND-002]]): 214 squares → 105 mΩ; at 3 A that drops 0.31 V and wastes 0.95 W.''',
  r'''- Short necks are harmless; long thin runs on power nets are not ([[IR drop]]).
- Copper is 39 % more resistive at 120 °C than at 20 °C.''',
  [B1], see=['IR drop', 'Neck-down', 'Track width', 'Power pours'])

M('Fire current worst case calculation',
  'The lowest fire current the launch controller can deliver while still allowed to fire: cold battery, at the abort threshold, highest loop that still reads PRESENT.',
  r'''$$I_{fire,worst} = \frac{V_{abort}}{R_{band,hi} + R_{meas} + R_{bat,cold} + R_{path,max}}$$''',
  r'''Ohm's law around the fire loop with every series resistance at its worst. The battery is modelled as an EMF with internal resistance; firmware aborts below 6.8 V, so the EMF can be no lower than that while firing is allowed. The loop resistance can be at most the PRESENT band edge plus the measurement error.''',
  r'''Ledger values: $V_{abort} = 6.8$ V, $R_{band,hi} = 2.6$ Ω, $R_{meas} = 0.068$ Ω, $R_{bat,cold} = 0.30$ Ω (assumed), $R_{path,max} = 0.152$ Ω (fuse 7.7 + switch 10 + key 20 + ABORT 20 + FET 20 + shunt 10 + PCB 20 + eFuse 45 mΩ).
$$I = \frac{6.8}{2.6+0.068+0.30+0.152} = \frac{6.8}{3.12} = 2.18\ \text{A}$$
Margin over all-fire 2.0 A: $2.18/2.0 = 1.09$, i.e. **9 %**. At NOT READY (7.0 V) with the assumed real loop: 2.37 A (19 %).''',
  r'''- This is why the PRESENT band's upper edge was lowered from 3.0 to 2.6 Ω.
- It rests on assumed initiator and cold-battery numbers: confirm with the real e-match.
- With a typical loop the eFuse limits at 4.3-5.3 A instead.''',
  [LP, LC], see=['All-fire and no-fire current', 'igniter', 'Continuity sense', 'Battery sag', 'Number ledger', '3S pack for the launch controller'], sources=['Berk launch controller paper design'])

M('eFuse limit dissipation calculation',
  'How much power the high-side eFuse burns while it is current-limiting into a low-resistance loop or a short, and whether it survives.',
  r'''$$P_{lim} = (V_{in} - I_{lim}R_{ext})\,I_{lim},\qquad E = P_{lim}\,t_{win},\qquad R_{onset} = \frac{V_{full}}{I_{lim,min}} - R_{bat,min} - R_{path}$$''',
  r'''In current limit the eFuse becomes a constant-current source: whatever voltage the load doesn't take, the eFuse drops. Power = voltage across it × current. It limits only when the external loop is below the onset resistance; above it the current is set by the loop.''',
  r'''$V_{full} = 8.4$ V, $I_{lim,min} = 4.26$ A, $R_{bat,min} = 0.04$ Ω, $R_{path} = 0.136$ Ω:
$$R_{onset} = 8.4/4.26 - 0.04 - 0.136 = 1.80\ \Omega$$
Lowest PRESENT loop (0.6 Ω minus error): the eFuse drops about 4.8 V → **25 W**; into a dead short **39 W**. Over the longest window (1.8 s): 46 J and 70 J. With $R_{th} = 41.7$ °C/W the die heads for thermal shutdown (154 °C) and latches off, which is the intended end state for a loop that stays shorted. During a real ignition (1.3 ms at 20 W) the eFuse absorbs only 26 mJ.''',
  r'''- Limiting is brief in normal use: the bridgewire burns in milliseconds.
- A 3S pack raises the low-loop corner to 47 W ([[3S pack for the launch controller]]).
- A 15 A eFuse would never limit, moving the stress to everything else ([[15 A eFuse that never limits]]).''',
  [LP, LC], see=['eFuse', 'TPS26636', 'Thermal shutdown', 'Junction temperature'], sources=['TI TPS2663x eFuse datasheet', 'Berk launch controller paper design'])

M('Fire window calculation',
  'How long the hardware fire window stays open after USED sets, including tolerances and leakage.',
  r'''$$t_{win} = R_W C_W \ln\frac{V_{ARM}}{V_{ARM} - V_{ref}} = R_W C_W \ln 2\quad (V_{ref} = V_{ARM}/2)$$ With leakage $I_L$ to ground and comparator offset $V_{os}$: $t = R_W C_W \ln\dfrac{V_{ARM} - I_L R_W}{V_{ARM} - I_L R_W - (V_{ARM}/2 + V_{os})}$''',
  r'''First-order RC charging: $V_C(t) = V_\infty(1 - e^{-t/\tau})$. Leakage acts like a resistor to ground, lowering the final voltage $V_\infty$ to $V_{ARM} - I_L R_W$ (Thevenin), which delays the crossing. Because the reference is a fraction of the same rail, $V_{ARM}$ cancels when there is no leakage.''',
  r'''**Paper:** $R_W = 2.15$ MΩ, $C_W = 1.0\,\mu$F: $t = 2.15\times1.0\times0.693 = 1.49$ s; design allowance 1.2-1.8 s; Monte Carlo 1.36-1.62 s.
**LC1** ([[LC1 DEC-018|DEC-018]]): $R_W = 9.76$ MΩ, $C_W = 220$ nF C0G: $\tau = 2.147$ s, $t = 1.49$ s. With 15 nA leakage the Thevenin drop is $15\,\text{nA}\times9.76\,\text{M}\Omega = 0.146$ V; with 1 % divider and 5 mV offset the worst case is 1.37-1.73 s.''',
  r'''- Always longer than the 1.0 s firmware pulse, always shorter than the 2.0 s POWER_UP re-check (D35).
- Higher resistance makes leakage matter, so the discharge diode and comparator were chosen for nA/pA.''',
  [LP, LC], see=['Fire window one-shot', 'Window comparator', 'C0G dielectric', 'Monte Carlo tolerance analysis', '1 µF film timing capacitor'], sources=['TI TLV7031 datasheet', 'Diodes BAS116 datasheet', 'KEMET C0G MLCC catalog'])

M('Continuity fault current calculation',
  'The current that flows through the igniter during a continuity test, and in the worst single fault, compared with no-fire and the strictest maker\'s test limit.',
  r'''Normal: $I_{test} = \dfrac{V_s - V_f}{R_S + R_R + R_{loop}}$. High-side short (eFuse shorted): $I = \dfrac{V_{ovd}}{R_R \parallel R_{INA} \parallel R_{div}}$''',
  r'''Series circuit: ARM 3.3 V → R_S → Schottky → igniter → R_R → GND. In the worst fault the battery reaches FIRE+ directly, and the only things limiting current through the igniter are what FIRE− connects to ground through: R_R, the INA333 input resistor and the ADC divider.''',
  r'''Normal: $I = (3.3 - 0.2)/(1000 + 1000 + 1.3) = 1.55$ mA; worst-case tolerances 1.60 mA. Igniter dissipation $\approx 2$-5 µW.
High-side short at the 8.55 V over-charge ceiling: $R_R\parallel100\,\text{k}\parallel133\,\text{k} = 983\ \Omega$:
$$I = 8.55/983 = 8.7\ \text{mA}$$
| Case | Current | vs no-fire 100 mA | vs strict test 10 mA |
|---|---|---|---|
| Normal test (max) | 1.60 mA | 1.6 % | 16 % |
| HS short (worst) | 8.7 mA | 9 % | 87 % |
| LS / R_S / R_R short | 3.2 mA | 3 % | 32 % |
With 680 Ω resistors (before D15) the worst fault was about 12 mA, above the 10 mA limit.''',
  r'''- No single fault can push the igniter near its no-fire current.
- The 1.0 kΩ choice is the reason; it costs a smaller sense signal (195 mV after gain 100).''',
  [LP, LC], see=['Continuity sense', 'All-fire and no-fire current', 'Instrumentation amplifier'], sources=['Berk launch controller paper design', 'TI INA333 datasheet'])

M('NTC divider calculation',
  'What voltage the charger\'s TS pin sees across temperature, so the charge window lands where intended.',
  r'''$$R_{NTC}(T) = R_{25}\,e^{B\left(\frac1T - \frac1{298.15}\right)},\qquad \frac{V_{TS}}{V_{REGN}} = \frac{R_{bot}\parallel R_{NTC}}{R_{top} + R_{bot}\parallel R_{NTC}}$$''',
  r'''The NTC's resistance falls exponentially with temperature (B-parameter model). A top resistor from REGN and a bottom resistor in parallel with the NTC form a divider whose ratio falls as temperature rises. The charger compares the ratio with fixed percentage thresholds (cold, cool, warm, hot) given in its datasheet TS section.''',
  r'''| T | Board 1 BQ25622 (4.12k / 17.4k, 10k β3950) | LC1 BQ25886 (9.09k / 174k, 10k B3435) |
|---|---|---|
| 0 °C | $R_{NTC}$ 33.6k → 73.6 % | 28.7k → 73.1 % |
| 25 °C | 10k → 60.7 % | 10k → 51.0 % |
| 45 °C | 4.35k → 45.8 % | 4.85k → 34.2 % |
| 60 °C | 2.49k → 34.6 % | 2.98k → 24.4 % |
Board 1's divider puts its window at about 0-60 °C; LC1's at about 0-45 °C ([[LC1 DEC-011|DEC-011]], re-solved: an earlier 5.36k/30.9k gave 0-57 °C).''',
  r'''- The same chip thresholds give different windows depending on two resistors, so the divider *is* the temperature spec.
- Li-ion must not be charged below 0 °C (lithium plating).''',
  [B1, LC], see=['NTC temperature window', 'Voltage divider', 'BQ25622', 'BQ25886', 'Battery charging CC-CV'], sources=['TI BQ25622 datasheet', 'TI BQ25886 datasheet'])

M('Load cell counts per kg derivation',
  'What the bench slope of about 20,800 counts/kg means electrically, and what full scale it implies.',
  r'''ADS1220 output code for a differential input with gain $G$ and reference $V_{ref}$: $\text{code} = 2^{23}\,\dfrac{G\,V_{diff}}{V_{ref}}$. Ratiometric bridge: $V_{diff}/V_{ex} = S\,F/F_{FS}$ with $V_{ref} = V_{ex}$.''',
  r'''The ADC's full-scale differential range is $\pm V_{ref}/G$ over $\pm 2^{23}$ codes (24-bit two's complement). With the reference equal to the excitation, the code depends only on the bridge ratio.''',
  r'''Gain 128, $V_{ref} = V_{ex} = 3.3$ V, slope 20,800 counts/kg:
$$\frac{V_{diff}}{V_{ex}}\Big|_{1\,\text{kg}} = \frac{20\,800}{2^{23}\times128} = 1.94\times10^{-5} = 19.4\ \mu\text{V/V per kg}$$
$$V_{diff}\big|_{1\,\text{kg}} = 19.4\,\mu\text{V/V}\times3.3\ \text{V} = 64\ \mu\text{V}$$
If the cell is a 2 mV/V type, full scale is $2\times10^{-3}/1.94\times10^{-5} \approx 103$ kg (an inference: check the label). In newtons: $20\,800/9.807 = 2\,121$ counts/N. The ADC saturates at $2^{23}/20\,800 \approx 403$ kg-equivalent, far beyond the cell.''',
  r'''- One count is about 0.05 g: resolution is set by noise, not bits.
- Linearity above 2 kg still needs the kettlebell test.''',
  [CV], see=['Load cell', 'Tare and calibration', 'ADS1220', 'Ratiometric measurement', 'Programmable gain amplifier'], sources=['TI ADS1220 datasheet'])
