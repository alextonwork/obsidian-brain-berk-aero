"""Generate plots and animations for the vault into vaultgen/assets."""
import os, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import animation

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'figure.dpi': 110, 'font.size': 10, 'axes.grid': True, 'grid.alpha': 0.3})
BLUE, ORANGE, RED, GREEN, GREY = '#2a6fdb', '#e8871e', '#d64545', '#2e9e5b', '#888888'

def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name)); plt.close(fig)

# ---- microstrip ----
def z0(w, h=0.2104, er=4.4, t=0.035):
    u = w / h; t1 = t / h
    du1 = t1 / math.pi * math.log(1 + 4 * math.e / (t1 * (1 / math.tanh(math.sqrt(6.517 * u))) ** 2))
    u = u + 0.5 * (1 + 1 / math.cosh(math.sqrt(er - 1))) * du1
    a = 1 + 1/49*math.log((u**4+(u/52)**2)/(u**4+0.432)) + 1/18.7*math.log(1+(u/18.1)**3)
    b = 0.564*((er-0.9)/(er+3))**0.053
    ee = (er+1)/2 + (er-1)/2*(1+10/u)**(-a*b)
    f = 6 + (2*math.pi-6)*math.exp(-(30.666/u)**0.7528)
    return 60*math.log(f/u+math.sqrt(1+(2/u)**2))/math.sqrt(ee)
w = np.linspace(0.1, 0.8, 200)
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.plot(w, [z0(x) for x in w], color=BLUE, lw=2)
ax.axhline(50, color=GREY, ls='--')
for x, c, lab in [(0.2, RED, 'original 0.20 mm: 68 Ω'), (0.36, GREEN, 'r36 0.36 mm: 51 Ω')]:
    ax.plot(x, z0(x), 'o', color=c, ms=8); ax.annotate(lab, (x, z0(x)), xytext=(10, 8), textcoords='offset points', color=c)
ax.set(xlabel='Trace width (mm)', ylabel='Z₀ (Ω)', title='Board 1 GPS microstrip on JLC04161H-7628 (h = 0.2104 mm, εr 4.4, 1 oz)')
save(fig, 'plot_microstrip_z0.png')

# ---- fire window RC ----
t = np.linspace(0, 3, 400)
fig, ax = plt.subplots(figsize=(6.4, 4))
for R, C, lab, col in [(2.15e6, 1e-6, 'paper: 2.15 MΩ × 1 µF', BLUE), (9.76e6, 220e-9, 'LC1: 9.76 MΩ × 220 nF', ORANGE)]:
    ax.plot(t, 1 - np.exp(-t / (R * C)), color=col, lw=2, label=lab)
ax.axhline(0.5, color=GREY, ls='--'); ax.text(0.05, 0.52, 'V_ref = ARM/2', color=GREY)
ax.axvspan(1.2, 1.8, color=GREEN, alpha=0.12, label='design allowance 1.2-1.8 s')
ax.axvline(1.0, color=RED, ls=':', label='firmware pulse ends 1.0 s'); ax.axvline(2.0, color=GREY, ls=':', label='POWER_UP re-check 2.0 s')
ax.set(xlabel='Time after USED sets (s)', ylabel='V_C / V_ARM', title='Fire window one-shot: NOT_EXPIRED falls at RC·ln 2 ≈ 1.49 s')
ax.legend(fontsize=8, loc='lower right'); save(fig, 'plot_fire_window_rc.png')

# ---- fire current vs loop resistance ----
R = np.linspace(0.3, 3.2, 300)
def ifire(R, V, rb, rp, ilim):
    i = V / (R + rb + rp); return np.minimum(i, ilim)
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.plot(R, ifire(R, 8.4, 0.04, 0.136, 4.26), color=BLUE, lw=2, label='full 8.4 V, warm pack (eFuse limit 4.26 A min)')
ax.plot(R, ifire(R, 6.8, 0.30, 0.152, 4.26), color=ORANGE, lw=2, label='6.8 V abort threshold, cold pack')
ax.axhline(2.0, color=RED, ls='--', label='all-fire 2.0 A (assumed)')
ax.axvspan(0.6, 2.6, color=GREEN, alpha=0.1, label='PRESENT band 0.6-2.6 Ω')
ax.plot(2.668, 6.8/3.12, 'o', color=ORANGE); ax.annotate('worst case 2.18 A', (2.668, 2.18), xytext=(-40, -25), textcoords='offset points', color=ORANGE)
ax.set(xlabel='Igniter loop resistance (Ω)', ylabel='Fire current (A)', title='LC fire current vs loop resistance')
ax.legend(fontsize=8); save(fig, 'plot_fire_current_vs_loop.png')

# ---- battery current vs cell voltage ----
V = np.linspace(3.2, 4.35, 200)
fig, ax = plt.subplots(figsize=(6.4, 4))
for I5, lab, col in [(3.13, 'budget peak 3.13 A on 5 V', BLUE), (4.1, 'both ports in limit after fix (4.1 A)', ORANGE), (5.4, 'original port limits (5.4 A)', RED)]:
    ax.plot(V, 5 * I5 / (0.9 * V), lw=2, color=col, label=lab)
ax.axhline(6, color='k', ls='--', label='BQ25622 BATFET OCP 6 A'); ax.axvline(3.5, color=GREY, ls=':', label='load-shed threshold 3.5 V')
ax.set(xlabel='Cell voltage (V)', ylabel='Battery current (A)', title='Board 1: battery current through the BATFET (η = 0.9)')
ax.legend(fontsize=8); save(fig, 'plot_battery_current_batfet.png')

# ---- NTC dividers ----
T = np.linspace(-10, 70, 300)
def ntc(T, R25, B): return R25 * np.exp(B * (1 / (T + 273.15) - 1 / 298.15))
fig, ax = plt.subplots(figsize=(6.4, 4))
for rt, rb, R25, B, lab, col in [(4.12e3, 17.4e3, 10e3, 3950, 'Board 1 BQ25622 4.12k/17.4k, β3950', BLUE), (9.09e3, 174e3, 10e3, 3435, 'LC1 BQ25886 9.09k/174k, B3435', ORANGE)]:
    rl = 1 / (1 / rb + 1 / ntc(T, R25, B)); ax.plot(T, 100 * rl / (rt + rl), lw=2, color=col, label=lab)
for x in (0, 45, 60): ax.axvline(x, color=GREY, ls=':')
ax.set(xlabel='Battery temperature (°C)', ylabel='V_TS / V_REGN (%)', title='Charger TS pin ratio vs temperature')
ax.legend(fontsize=8); save(fig, 'plot_ntc_divider.png')

# ---- Biot-Savart field vs distance ----
r = np.linspace(5, 60, 300)
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.plot(r, 4e-7 * math.pi * 3.78 / (2 * math.pi * r * 1e-3) * 1e6, color=BLUE, lw=2, label='straight wire, 3.78 A')
for d, b, lab in [(28.6, 14.5, 'U5 mag (path model) 14.5 µT'), (32.7, 9.9, 'U4 baro 9.9 µT'), (35.1, 5.6, 'U2 IMU 5.6 µT')]:
    ax.plot(d, b, 'o', color=ORANGE); ax.annotate(lab, (d, b), xytext=(6, 6), textcoords='offset points', fontsize=8)
ax.axhline(50, color=GREY, ls='--', label="Earth's field ≈ 50 µT")
ax.set(xlabel='Distance from pyro current path (mm)', ylabel='B (µT)', title='Field at the sensors during a Board 1 pyro fire')
ax.legend(fontsize=8); save(fig, 'plot_biot_savart.png')

# ---- pulse resistor curve ----
tp = np.logspace(0, 3, 200)
k = math.log(27 / 90) / math.log(10)
fig, ax = plt.subplots(figsize=(6.4, 4))
ax.loglog(tp, 90 * (tp / 10) ** k, color=BLUE, lw=2, label='CRM2512 ≥1 Ω pulse limit (2 points read off datasheet)')
ax.loglog(50, 34.4, 's', color=RED, ms=8, label='single 2.2 Ω: 34 W @ 50 ms (12 % margin)')
ax.loglog(50, 16.8, 'o', color=GREEN, ms=8, label='2× 4.7 Ω parallel: 16.8 W each (2.3×)')
ax.loglog(20, 34.4, '^', color=ORANGE, ms=8, label='single part, 20 ms limit (1.8×)')
ax.set(xlabel='Pulse width (ms)', ylabel='Pulse power (W)', title='Pyro limiter vs pulse power rating')
ax.legend(fontsize=7); save(fig, 'plot_pulse_resistor.png')

# ---- opto CTR margin ----
ctr = np.linspace(0.3, 4, 200)
fig, ax = plt.subplots(figsize=(6.4, 4))
for rs, col in [(470, BLUE), (1000, ORANGE)]:
    ax.plot(ctr * 100, ctr * (3.3 - 1.2) / rs * 1e3, lw=2, color=col, label=f'R_s = {rs} Ω')
ax.axhline(0.33, color=RED, ls='--', label='10 kΩ pull-up needs 0.33 mA')
for lo, hi, lab in [(130, 260, 'rank B'), (200, 400, 'rank C')]:
    ax.axvspan(lo, hi, alpha=0.08, color=GREEN); ax.text(lo + 5, 7.2 if lab == 'rank B' else 6.4, lab, fontsize=8, color=GREEN)
ax.set(xlabel='PC817 CTR (%)', ylabel='Collector current available (mA)', title='SYNC opto: switching margin vs CTR')
ax.legend(fontsize=8); save(fig, 'plot_opto_ctr.png')

# ---- boost duty and input current vs Vin ----
vin = np.linspace(3.0, 4.35, 200)
fig, ax1 = plt.subplots(figsize=(6.4, 4))
ax1.plot(vin, 5 * 3.1 / (0.9 * vin), color=BLUE, lw=2, label='average input current')
ax1.plot(vin, 5 * 3.1 / (0.9 * vin) + vin * (1 - vin / 5) / (1e-6 * 6e5) / 2, color=ORANGE, lw=2, label='inductor peak')
ax1.axhline(8.7, color=RED, ls='--', label='XAL4020-102 Isat 8.7 A')
ax1.set(xlabel='Cell voltage (V)', ylabel='Current (A)', title='TPS61088: 5 V / 3.1 A out, 1 µH, 600 kHz')
ax1.legend(fontsize=8); save(fig, 'plot_boost_current.png')

# ---- animation: boost inductor current ----
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 4.4), sharex=True)
D, Iav, dI = 0.34, 5.22, 1.87
T = 1 / 600e3 * 1e6  # us
ts = np.linspace(0, 3 * T, 600)
ph = (ts % T) / T
iL = np.where(ph < D, Iav - dI / 2 + dI * ph / D, Iav + dI / 2 - dI * (ph - D) / (1 - D))
sw = np.where(ph < D, 0, 5.0)
l1, = a1.plot([], [], color=BLUE, lw=2); l2, = a2.plot([], [], color=ORANGE, lw=2)
a1.set(xlim=(0, 3 * T), ylim=(3.5, 7), ylabel='i_L (A)', title='Boost inductor current and switch node (D = 0.34)')
a2.set(ylim=(-0.5, 6), ylabel='V_SW (V)', xlabel='Time (µs)')
def anim(k):
    n = max(2, k * 10); l1.set_data(ts[:n], iL[:n]); l2.set_data(ts[:n], sw[:n]); return l1, l2
ani = animation.FuncAnimation(fig, anim, frames=60, interval=60, blit=True)
ani.save(os.path.join(OUT, 'anim_boost_inductor.gif'), writer=animation.PillowWriter(fps=15)); plt.close(fig)

# ---- animation: sequencer timeline ----
fig, ax = plt.subplots(figsize=(7, 3.8))
sigs = ['PRESSED', 'COUNT_OK', 'FIRE_REQ', 'USED', 'NOT_EXPIRED', 'HS_EN', 'LS_GATE', 'FIRE I']
tt = np.linspace(0, 16, 800)
def wave(name, t):
    if name == 'PRESSED': return (t > 0.5) & (t < 14.6)
    if name == 'COUNT_OK': return (t > 0.5 + 10.4) & (t < 14.6)
    if name == 'FIRE_REQ': return (t > 13.5) & (t < 13.6)
    if name == 'USED': return t > 13.5
    if name == 'NOT_EXPIRED': return t < 13.5 + 1.49
    if name == 'HS_EN': return (t > 13.5) & (t < 13.5 + 1.49) & (t < 14.6)
    if name == 'LS_GATE': return (t > 13.45) & (t < 14.5)
    if name == 'FIRE I': return (t > 13.5) & (t < 14.5)
lines = []
for i, s in enumerate(sigs):
    ax.text(-0.3, -i * 1.3 + 0.3, s, ha='right', fontsize=8)
    ln, = ax.plot([], [], lw=2, color=RED if s == 'FIRE I' else BLUE); lines.append(ln)
ax.set(xlim=(-3.2, 16), ylim=(-len(sigs) * 1.3 + 0.5, 1.5), title='LC hardware sequencer: press at 0.5 s, fire command at 13.5 s', xlabel='Time (s)')
ax.set_yticks([]); vl = ax.axvline(0, color=GREY, ls=':')
def anim2(k):
    n = max(2, k * 16)
    for i, s in enumerate(sigs):
        lines[i].set_data(tt[:n], wave(s, tt[:n]).astype(float) - i * 1.3)
    vl.set_xdata([tt[min(n, len(tt) - 1)]] * 2); return lines + [vl]
ani = animation.FuncAnimation(fig, anim2, frames=50, interval=80, blit=True)
ani.save(os.path.join(OUT, 'anim_sequencer.gif'), writer=animation.PillowWriter(fps=12)); plt.close(fig)

# ---- animation: 4060 counter ----
fig, ax = plt.subplots(figsize=(6.4, 3.2))
bars = ax.bar(range(14), [0] * 14, color=BLUE)
ax.set(ylim=(0, 1.2), xticks=range(14), xticklabels=[f'Q{i+1}' for i in range(14)], yticks=[], title='')
txt = ax.text(0.02, 1.05, '', transform=ax.transAxes)
frames = [int(x) for x in np.concatenate([np.linspace(0, 64, 20), np.geomspace(65, 8192, 40)])]
def anim3(k):
    n = frames[k]
    for i, b in enumerate(bars):
        q = (n >> i) & 1 if i < 13 else (1 if n >= 8192 else 0)
        b.set_height(q); b.set_color(RED if i == 13 and q else BLUE)
    txt.set_text(f'cycles = {n}   t = {n * 10.38 / 8192:5.2f} s' + ('   COUNT_OK latched' if n >= 8192 else ''))
    return list(bars) + [txt]
ani = animation.FuncAnimation(fig, anim3, frames=len(frames), interval=100, blit=False)
ani.save(os.path.join(OUT, 'anim_4060_counter.gif'), writer=animation.PillowWriter(fps=10)); plt.close(fig)

# ---- load cell bridge ----
fig, ax = plt.subplots(figsize=(6.4, 4))
kg = np.linspace(0, 20, 100)
ax.plot(kg, kg * 20800 / 1000, color=BLUE, lw=2, label='bench slope 20,800 counts/kg')
ax.plot([0.1, 0.5, 1, 2], [x * 20.8 for x in (0.1, 0.5, 1, 2)], 'o', color=GREEN, label='verified 0.1-2 kg (~1 % linear)')
ax.axvspan(2, 20, color=ORANGE, alpha=0.08, label='not yet verified (kettlebell 5/10/20 kg)')
ax.set(xlabel='Load (kg)', ylabel='ADS1220 counts (×1000)', title='Load cell response, gain 128, 3.3 V ratiometric')
ax.legend(fontsize=8); save(fig, 'plot_load_cell.png')

# ---- clock drift ----
fig, ax = plt.subplots(figsize=(6.4, 3.6))
tm = np.linspace(0, 60, 100)
for ppm, col in [(20, BLUE), (50, ORANGE)]:
    ax.plot(tm, ppm * 1e-6 * tm * 60 * 1e3, color=col, lw=2, label=f'{ppm} ppm')
ax.axhline(0.1, color=GREEN, ls='--', label='SYNC jitter < 0.1 ms')
ax.set(xlabel='Session length (min)', ylabel='Clock offset (ms)', title='Why SYNC: drift between two free-running Teensy clocks')
ax.legend(fontsize=8); save(fig, 'plot_clock_drift.png')
print('plots done', sorted(os.listdir(OUT)))
