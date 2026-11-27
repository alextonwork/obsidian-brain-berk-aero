from batchlib import *
A=G.ASSETS
# ---- 1 C0G dielectric (LC1 C28 fire-window cap)
V=np.linspace(0,16,81)
x7r=220*(1/(1+(V/9.0)**1.6))*1.0; c0g=np.full_like(V,220.)
tau=lambda c: 9.76e6*c*1e-9
G.sweep('c0g_dc_bias_vs_x7r.gif','C0G vs X7R: 220 nF capacitance under DC bias (X7R curve illustrative)',V,[(c0g,'C0G 220 nF (C28)',G.C['c']),(x7r,'X7R 220 nF',G.C['b'])],'DC bias on the capacitor (V)','capacitance (nF)',
  readout=lambda i:'C0G: %.0f nF -> tau = 9.76 MΩ x C = %.2f s\nX7R: %.0f nF -> tau = %.2f s'%(220,tau(220),x7r[i],tau(x7r[i])),ylim=(0,250))
e=views('c0g','lc1',['C28','R59'],['CW'],co=[dict(ref='C28',text='C28 (220 nF C0G, 1210)',color='#00E5FF'),dict(ref='R59',text='R59 (9.76 MΩ, window resistor)')],
  caps=dict(pcb='**LC1 PCB.** C28 (220 nF C0G, 1210) and R59 (9.76 MΩ) form the fire-window RC on net CW (highlighted).',sch='**LC1 schematic.** C28 (220 nF C0G) charges through R59 (9.76 MΩ): $\\tau = R C \\approx 2.1\\,\\text{s}$.'))
note('Components/C0G dielectric',e+[('c0g_dc_bias_vs_x7r.gif','**GIF.** With C0G the window time stays $\\tau = RC$ at any voltage; an X7R part would lose capacitance as CW charges (illustrative curve).')],'assets c0g_*; LC1 C28/R59 pcb+sch (no 3D render for LC1)')
# ---- 2 Derating
labs=['C47\n10µF 25V\n(12 V arm)','C21\n10µF 16V\n(5 V)','C17\n22µF 16V\n(5 V)','C22\n22µF 10V\n(3.3 V)','D1 SMAJ14A\n(12.6 V pack)']
vals=[12.6/25,5.02/16,5.02/16,3.3/10,12.6/14]
fr=grow(vals,14); G.bars('derating_stress_ratio_board1.gif','Board 1 stress ratio = applied / rated (lower is safer)',labs,fr,['applied voltage ramping up...']*13+['final: caps ~0.3-0.5, TVS 0.9 (by design, it clamps above 14 V)'],ylabel='V applied / V rated',ylim=(0,1.1),refline=(0.5,'50 % derating rule'),fmt='{:.2f}')
e=views('derating','board1',['C47','C21','C22','D1'],['/B1-4 Pyro/PYRO_ARMED_12V'],co=[dict(ref='C47',text='C47 (10 µF 25 V X5R) on 12 V: ratio 0.50'),dict(ref='C21',text='C21 (10 µF 16 V X5R) on 5 V: ratio 0.31'),dict(ref='D1',text='D1 (SMAJ14A TVS)')],margin=14,
  caps=dict(pcb='**Board 1 PCB.** Voltage derating on C47 (10 µF 25 V), C21 (10 µF 16 V), C22 (22 µF 10 V) and TVS D1 (SMAJ14A). Highlighted: the 12 V armed pyro net.',sch='**Board 1 schematic.** Parts chosen with $V_{applied}/V_{rated} \\le 0.5$.',d3='**Board 1 3D.** Same parts in the r37 render.'))
note('Components/Derating',e+[('derating_stress_ratio_board1.gif','**GIF.** Stress ratio $V_{applied}/V_{rated}$ for Board 1 parts (pack 3S max 12.6 V, rails 5.0 V and 3.3 V).')],'assets derating_*; Board 1 pcb/sch/3d')
# ---- 3 Ferrite bead
f=np.logspace(4,9.3,160); w=2*np.pi*f; L=0.9e-6; Cp=0.4e-12
def Z(Rp):
    return 1/(1/Rp+1/(1j*w*L)+1j*w*Cp)
from scipy.optimize import brentq
k=np.argmin(abs(f-1e8)); Rp=brentq(lambda r:abs(Z(r)[k])-600,50,5e4); z=Z(Rp)
G.sweep('ferrite_bead_impedance.gif','Ferrite bead FB1 (600 Ω @ 100 MHz): impedance vs frequency (model scaled to datasheet point)',f,[(abs(z),'|Z|',G.C['a']),(z.real,'R (loss)',G.C['b']),(z.imag,'X (inductive)',G.C['c'])],'frequency (Hz)','ohms',logx=True,logy=True,
  marks=[(6e5,'boost 600 kHz'),(1e8,'100 MHz')],readout=lambda i:'f = %.3g MHz   |Z| = %.1f Ω'%(f[i]/1e6,abs(z[i])),ylim=(0.1,2000))
e=views('ferrite','board1',['FB1'],['3V3_D','3V3_A'],co=[dict(ref='FB1',text='FB1 (600 Ω @ 100 MHz ferrite bead)')],margin=8,
  caps=dict(pcb='**Board 1 PCB.** FB1 (600 Ω ferrite bead) between 3V3_D (green) and 3V3_A (magenta).',sch='**Board 1 schematic.** FB1 feeds the analog rail 3V3_A from 3V3_D.',d3='**Board 1 3D.** FB1 (0603) next to TP10.'))
e2=views('ferrite','lc1',['FB1','FB2'],['FIRE_P','PAD_P','FIRE_N','PAD_N'],co=[dict(ref='FB1',text='FB1 (12 A ferrite bead, FIRE_P to PAD_P)'),dict(ref='FB2',text='FB2 (12 A ferrite bead, FIRE_N to PAD_N)')],margin=8,
  caps=dict(pcb='**LC1 PCB.** FB1 and FB2 (12 A ferrite beads) in the pad lead path; FIRE_P/PAD_P and FIRE_N/PAD_N highlighted.',sch='**LC1 schematic.** FB1/FB2 (12 A beads) block RF pickup on the igniter leads.'))
note('Components/Ferrite bead',e+e2+[('ferrite_bead_impedance.gif','**GIF.** $|Z|$ of a 600 Ω @ 100 MHz bead: near 0 Ω at 600 kHz (boost switching), ~600 Ω at 100 MHz where noise is turned to heat.')],'assets ferrite_*; Board 1 FB1 pcb/sch/3d; LC1 FB1/FB2 pcb/sch')
# ---- 4 Fuse
I=np.linspace(1.0,40,160)
def tmelt(I,If): return np.where(I>If*1.05, 60*(If**2)/(I**2-(If*1.0)**2+1e-9)*0.12, np.nan)
t8=np.clip(tmelt(I,8.0),1e-3,1e4); t1=np.clip(tmelt(I,1.0),1e-3,1e4)
G.sweep('fuse_time_current.gif','Fuse time-current curves (illustrative shape): F1 8 A and F2 1 A',I,[(t8,'F1 8 A (LC1 battery)',G.C['b']),(t1,'F2 1 A (switch branch)',G.C['a'])],'current (A)','time to open (s)',logy=True,logx=True,
  marks=[(8,'F1 8 A'),(1,'F2 1 A')],readout=lambda i:'I = %.1f A   F1 opens in %s   F2 opens in %s'%(I[i],('%.2g s'%t8[i]) if I[i]>8.4 else 'never','%.2g s'%t1[i]),ylim=(1e-3,1e4))
e=views('fuse_f1','lc1',['F1'],['BAT_P','FUSED'],co=[dict(ref='F1',text='F1 (8 A nano fuse, BAT_P to FUSED)')],margin=10,
  caps=dict(pcb='**LC1 PCB.** F1 (8 A fuse) on the pack feed; BAT_P and FUSED highlighted.',sch='**LC1 schematic.** F1 (8 A) protects the pack feed.'))
e+=views('fuse_f2','lc1',['F2'],['BAT_P','BAT_SWF'],co=[dict(ref='F2',text='F2 (1 A 1206 fuse, BAT_P to BAT_SWF)')],margin=10,
  caps=dict(pcb='**LC1 PCB.** F2 (1 A fuse) on the small switch branch (BAT_SWF).'),sch=False)
note('Components/Fuse',e+[('fuse_time_current.gif','**GIF.** A fuse opens only above its rating *for long enough*: higher overload opens in less time (shape illustrative).')],'assets fuse_*; LC1 F1/F2 pcb/sch (not on Board 1)')
# ---- 5 Loop inductance
t=np.linspace(0,60,400)*1e-9; Co=200e-12; Iw=3.0
def ring(L): 
    Z0=np.sqrt(L/Co); wn=1/np.sqrt(L*Co); return 5+Iw*Z0*np.exp(-t/20e-9)*np.sin(wn*t)
G.timeseries('loop_inductance_ringing.gif','Switch-node ringing after the edge: bigger hot loop = bigger spike (illustrative, 3 A, 200 pF)',t*1e9,[(ring(2e-9),'loop 2 nH (tight)',G.C['c']),(ring(5e-9),'5 nH',G.C['d']),(ring(15e-9),'15 nH (large loop)',G.C['b'])],xlabel='time after edge (ns)',ylabel='switch-node voltage (V)',
  hlines=[(14.0,'14 V (SMAJ14A standoff)',G.C['f'])],readout=lambda i:'t = %.0f ns'%(t[i]*1e9))
e=views('loop_l','board1',['U9','L_BOOST1','C17','C18','C19'],['5V_SYS','/B1-1 Power/BOOST_SW'],co=[dict(ref='U9',text='U9 (TPS61088 boost converter)'),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH inductor)'),dict(ref='C17',text='C17 (22 µF 16 V, output cap)')],margin=6,
  caps=dict(pcb='**Board 1 PCB.** Boost hot loop: U9 (TPS61088), L_BOOST1 (1 µH) and output caps C17-C19 (22 µF); 5V_SYS and BOOST_SW highlighted. Loop area sets $L$.',sch='**Board 1 schematic.** The loop U9 (TPS61088) - L_BOOST1 - C17/C18/C19 carries the switching edge.',d3='**Board 1 3D.** Boost block in the r37 render.'))
e2=views('loop_l','lc1',['R33','Q4','Q5','FB2'],['FIRE_N','SHUNT_P','GND'],co=[dict(ref='R33',text='R33 (10 mΩ shunt, 2512)'),dict(ref='Q4',text='Q4 (AO3400A low-side fire FET)')],margin=8,
  caps=dict(pcb='**LC1 PCB.** Fire-path return loop: Q4/Q5 (AO3400A), shunt R33 (10 mΩ) and FIRE_N; its area sets the $L\\,di/dt$ spike on the fire pulse.'),sch=False)
note('Components/Loop inductance',e+e2+[('loop_inductance_ringing.gif','**GIF.** $V_{spike} = L\\,\\frac{di}{dt}$: ringing amplitude $\\approx I\\sqrt{L/C_{oss}}$ grows with loop inductance (values illustrative).')],'assets loop_l_*; Board 1 boost loop pcb/sch/3d; LC1 fire path pcb')
# ---- 6 MLCC DC bias
V=np.linspace(0,16,81); eff=lambda Vk,n:1/(1+(V/Vk)**n)
c22=22*eff(5.5,1.8); c10=10*eff(8.0,1.8)
G.sweep('mlcc_dc_bias_22u.gif','22 µF 16 V X5R 1206 (Board 1 C17): capacitance vs DC bias (illustrative curve)',V,[(c22,'22 µF X5R 1206',G.C['b'])],'DC bias (V)','effective capacitance (µF)',marks=[(5.02,'5V_SYS'),(3.3,'3V3')],
  readout=lambda i:'V = %.1f V   C = %.1f µF  (%.0f %% of nominal)'%(V[i],c22[i],100*c22[i]/22),ylim=(0,24))
e=views('mlcc_bias','board1',['C17','C18','C19'],['5V_SYS'],co=[dict(ref='C17',text='C17 (22 µF 16 V X5R)'),dict(ref='C18',text='C18 (22 µF 16 V X5R)'),dict(ref='C19',text='C19 (22 µF 16 V X5R)')],margin=7,
  caps=dict(pcb='**Board 1 PCB.** Three 22 µF caps C17/C18/C19 on 5V_SYS (highlighted): nominal 66 µF, but less once 5 V is applied.',sch='**Board 1 schematic.** C17-C19 (22 µF 16 V X5R) at the boost output.',d3='**Board 1 3D.** The three 1206 output caps.'))
e2=views('mlcc_bias','lc1',['C8','C9'],['CHG_SYS'],co=[dict(ref='C8',text='C8 (22 µF 1206)'),dict(ref='C9',text='C9 (22 µF 1206)')],margin=8,
  caps=dict(pcb='**LC1 PCB.** C8/C9 (22 µF 1206) on CHG_SYS.'),sch=False)
note('Components/MLCC DC bias derating',e+e2+[('mlcc_dc_bias_22u.gif','**GIF.** Effective capacitance of a Class 2 MLCC falls as DC bias rises: $C_{eff} = C_0 \\cdot f(V)$ (curve illustrative; read the maker curve for exact values).')],'assets mlcc_bias_*; Board 1 pcb/sch/3d; LC1 pcb')
# ---- 7 MLCC cracking
def draw(ax,f,n):
    k=np.sin(np.pi*f/(n-1)); xs=np.linspace(0.5,9.5,60); ys=1.5-0.9*k*np.sin(np.pi*(xs-.5)/9)
    ax.plot(xs,ys,color='#4a8c5a',lw=9,solid_capstyle='butt'); ax.text(5,0.4,'board flexes (e.g. screwing it down, depanel)',ha='center',color=G.FG,fontsize=8.5)
    for cx,w_,nm in ((3.0,.5,'0603'),(6.6,1.4,'1210 (C28)')):
        yb=1.5-0.9*k*np.sin(np.pi*(cx-.5)/9)+.55; ax.add_patch(plt.Rectangle((cx-w_/2,yb),w_,.55,fc='#8d6e63',ec='w'))
        slope=abs(0.9*k*np.pi/9*np.cos(np.pi*(cx-.5)/9)); strain=slope*w_*10
        ax.text(cx,yb+1.0,nm,ha='center',color=G.C['d'],fontsize=8)
        if strain>0.62*(1 if w_>1 else 99): ax.plot([cx-w_/2+.1,cx-w_/2+.3],[yb,yb+.55],color='red',lw=3); ax.text(cx,yb+1.55,'CRACK',color='red',ha='center',fontsize=9,weight='bold')
    G.label(ax,5,5.2,'longer chip = more strain across it: $\\varepsilon \\propto$ length x curvature',fs=8.5)
G.scene('mlcc_cracking_flex.gif','Flex cracking: the long 1210 cracks first',draw,n=40,fps=12)
e=views('mlcc_crack','lc1',['C28'],['CW'],co=[dict(ref='C28',text='C28 (220 nF C0G 1210), largest MLCC on LC1')],margin=10,
  caps=dict(pcb='**LC1 PCB.** C28 (220 nF, 1210) is the longest ceramic chip on the board, so the most flex-sensitive.',sch='**LC1 schematic.** C28 (220 nF C0G) in the fire-window timer.'))
e2=views('mlcc_crack','board1',['C47'],[],co=[dict(ref='C47',text='C47 (10 µF 25 V X5R, 1206)')],margin=10,
  caps=dict(pcb='**Board 1 PCB.** C47 (10 µF 1206) near the pyro terminals, the largest MLCC there.',d3='**Board 1 3D.** C47 in the r37 render.'),sch=False)
note('Components/MLCC cracking',e+e2+[('mlcc_cracking_flex.gif','**GIF.** As the board bends, the strain across a chip grows with its length, so the 1210 cracks before the 0603.')],'assets mlcc_crack_*; LC1 C28; Board 1 C47')
# ---- 8 MLCC
def draw(ax,f,n):
    N=2+int(10*f/(n-1)); w=7.0
    ax.add_patch(plt.Rectangle((1.5,.8),w,3.6,fc='#2a2f3a',ec='#777'))
    for i in range(N):
        y=1.0+i*3.2/max(N,2); col=G.C['a'] if i%2==0 else G.C['b']
        if i%2==0: ax.plot([1.5,1.5+w*.9],[y,y],color=col,lw=2.5)
        else: ax.plot([1.5+w*.1,1.5+w],[y,y],color=col,lw=2.5)
    ax.add_patch(plt.Rectangle((0.9,.8),.6,3.6,fc='#cfd8dc')); ax.add_patch(plt.Rectangle((1.5+w,.8),.6,3.6,fc='#cfd8dc'))
    ax.text(5,5.2,'C = N·ε0·εr·A / d',ha='center',color=G.FG,fontsize=11); ax.text(5,.2,'%d electrodes -> capacitance x %.1f'%(N,(N-1)/1.0),ha='center',color=G.C['d'],fontsize=9)
G.scene('mlcc_layers_stack.gif','MLCC cross-section: stack layers to multiply capacitance',draw,n=30,fps=10,xlim=(0,10),ylim=(0,6))
e=views('mlcc','board1',['C17','C18','C19','C21'],['5V_SYS'],co=[dict(ref='C17',text='C17 (22 µF 16 V X5R MLCC)'),dict(ref='C21',text='C21 (10 µF 16 V X5R MLCC)')],margin=7,
  caps=dict(pcb='**Board 1 PCB.** MLCCs C17/C18/C19 (22 µF) and C21 (10 µF) around the 5 V rail.',sch='**Board 1 schematic.** The same MLCC bank.',d3='**Board 1 3D.** Brown 1206/0805 chips are MLCCs.'))
e2=views('mlcc','carrier',['C4','C5'],['/VBAT','/+5VA'],co=[dict(ref='C4',text='C4 (1 µF 25 V X7R, leaded ceramic)'),dict(ref='C5',text='C5 (4.7 µF 16 V X7R, leaded ceramic)')],margin=8,
  caps=dict(pcb='**Carrier v3 PCB.** C4 (1 µF) and C5 (4.7 µF): the same multilayer ceramic in a leaded disc package.',d3='**Carrier v3 3D.** C4 and C5 on the hand-solder board.'))
note('Components/MLCC',e+e2+[('mlcc_layers_stack.gif','**GIF.** Interleaved electrodes in parallel: $C = N\\,\\varepsilon_0\\varepsilon_r A/d$, so more layers give more capacitance in the same body.')],'assets mlcc_*; Board 1 pcb/sch/3d; Carrier v3 pcb/3d (no schematic: KiCad 10)')
# ---- 9 MOSFET
Vg=np.linspace(0,5,101); Vth=1.05; k=3.2
Id=np.where(Vg>Vth,k*(Vg-Vth)**2/ (1+0.05*(Vg-Vth)),0.0)
G.sweep('mosfet_transfer_curve.gif','N-MOSFET (AO3400A class): drain current vs gate voltage (illustrative, Vth ≈ 1 V)',Vg,[(Id,'Id (A)',G.C['a'])],'gate-source voltage Vgs (V)','drain current Id (A)',marks=[(Vth,'Vth'),(3.3,'3.3 V logic')],
  readout=lambda i:'Vgs = %.1f V   %s'%(Vg[i],'OFF (no channel)' if Vg[i]<Vth else 'channel formed, Id up to %.1f A'%Id[i]),ylim=(0,60))
e=views('mosfet','board1',['Q11','Q12'],['/B1-4 Pyro/PYRO1_ARM_G','/B1-4 Pyro/PYRO1_FETMID','/B1-4 Pyro/PYRO1_FIRE_G'],co=[dict(ref='Q11',text='Q11 (AO3400A, ARM switch)'),dict(ref='Q12',text='Q12 (AO3400A, FIRE switch)')],margin=8,
  caps=dict(pcb='**Board 1 PCB.** Pyro channel 1: Q11 (AO3400A ARM) and Q12 (AO3400A FIRE) in series; gate and mid-point nets highlighted.',sch='**Board 1 schematic.** Two N-MOSFETs in series: both must be on for current to flow.',d3='**Board 1 3D.** Q11/Q12 (SOT-23).'))
e2=views('mosfet','lc1',['Q4','Q5','Q6'],['LS_G','LS_G2','FIRE_N'],co=[dict(ref='Q4',text='Q4 (AO3400A, low-side fire)'),dict(ref='Q5',text='Q5 (AO3400A, low-side fire)')],margin=8,
  caps=dict(pcb='**LC1 PCB.** Q4/Q5 (AO3400A) switch the igniter return; gate nets LS_G/LS_G2 highlighted.',sch='**LC1 schematic.** Low-side fire MOSFETs Q4/Q5 with shunt R33 (10 mΩ).'))
note('Components/MOSFET',e+e2+[('mosfet_transfer_curve.gif','**GIF.** Below $V_{th}$ nothing flows; above it $I_D \\propto (V_{gs}-V_{th})^2$ until the part is fully enhanced (curve illustrative).')],'assets mosfet_*; Board 1 Q11/Q12 pcb/sch/3d; LC1 Q4-Q6 pcb/sch')
# ---- 10 Package types
labs=['0603\nR/C','0805\nC','1206\nC','SOT-23\nQ','SOIC-8\nU10','VQFN-20\nU9','2512\nR_PYRO']
areas=[1.6*0.8,2.0*1.25,3.2*1.6,2.9*1.3,3.9*4.9,3.5*4.5,6.3*3.2]
G.bars('package_footprint_areas.gif','Body area of the packages on Board 1 (mm², larger = easier to hand-solder)',labs,grow(areas,14),['']*13+['0603 is 1.3 mm², a 2512 power resistor is 20 mm²'],ylabel='body area (mm²)',fmt='{:.1f}')
e=views('packages','board1',['R_PYRO1','Q11','U9','C17','R3'],[],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω, 2512)'),dict(ref='Q11',text='Q11 (AO3400A, SOT-23)'),dict(ref='U9',text='U9 (TPS61088, VQFN-20)'),dict(ref='C17',text='C17 (22 µF, 1206)'),dict(ref='R3',text='R3 (1.65 k, 0603)')],margin=3,pcb_kw=dict(minw=60,minh=60),
  caps=dict(pcb='**Board 1 PCB.** Same board, very different bodies: R_PYRO1 (2512), C17 (1206), Q11 (SOT-23), U9 (VQFN-20), R3 (0603).'),sch=False,d3=False)
note('Components/Package types',e+[('package_footprint_areas.gif','**GIF.** Package body areas used on Board 1, 0603 to 2512.')],'assets packages_*; Board 1 pcb only (wide crop)')
# ---- 11 Schottky
Vf=np.linspace(0,1.0,101); sch=lambda Is,n: Is*(np.exp(Vf/(n*0.02585))-1)
Is_s=np.clip(sch(3e-8,1.05),0,3); Isi=np.clip(sch(4e-9,1.8),0,3)
G.sweep('schottky_vs_silicon_iv.gif','Forward I-V: Schottky vs silicon diode (illustrative)',Vf,[(Is_s,'Schottky (SS14 class)',G.C['c']),(Isi,'silicon (1N4148 class)',G.C['b'])],'forward voltage (V)','forward current (A)',ylim=(0,3),
  readout=lambda i:'Vf = %.2f V  ->  Schottky %.2f A, silicon %.3f A'%(Vf[i],Is_s[i],Isi[i]))
e=views('schottky','board1',['D3','D4'],['/B1-4 Pyro/PYRO1_LO','/B1-4 Pyro/PYRO_ARMED_12V'],co=[dict(ref='D3',text='D3 (SS14 Schottky, flyback clamp ch1)'),dict(ref='D4',text='D4 (SS14 Schottky, flyback clamp ch2)')],margin=8,
  caps=dict(pcb='**Board 1 PCB.** D3/D4 (SS14 Schottky) clamp the pyro line to PYRO_ARMED_12V; PYRO1_LO and PYRO_ARMED_12V highlighted.',sch='**Board 1 schematic.** D3/D4 as flyback clamps.',d3='**Board 1 3D.** D3 and D4 (SMA).'))
e2=views('schottky','lc1',['D22','D8'],['FIRE_P','RELEASED'],co=[dict(ref='D22',text='D22 (PMEG4030ER, 40 V 3 A Schottky)'),dict(ref='D8',text='D8 (1N5819HW Schottky)')],margin=8,
  caps=dict(pcb='**LC1 PCB.** D22 (PMEG4030ER) across the fire path (FIRE_P to GND) and D8 (1N5819HW) in the counter reset.',sch='**LC1 schematic.** D22 and D8.'))
e3=views('schottky','carrier',['D1'],['+5V'],co=[dict(ref='D1',text='D1 (Schottky OR-diode on +5V)')],margin=10,
  caps=dict(pcb='**Carrier v3 PCB.** D1 (Schottky OR diode) on the +5V net; D2 (BAT54S) clamps PRESS_ADC elsewhere on the board.',d3='**Carrier v3 3D.** D1 (DO-41 Schottky).'))
note('Components/Schottky diode',e+e2+e3+[('schottky_vs_silicon_iv.gif','**GIF.** At the same current a Schottky drops about half the voltage of a silicon diode, so it wastes less power (curves illustrative).')],'assets schottky_*; Board 1, LC1, Carrier v3 pcb (+sch/3d where available)')
# ---- 12 X7R X5R
T=np.linspace(-55,125,181)
def dev(T,Tmax): 
    d=np.where(T>25,-((T-25)/(Tmax-25))**2.2*15,-((25-T)/80)**2*5-0); return d
x7=dev(T,125); x5=np.where(T<=85,dev(T,85),np.nan)
G.sweep('x7r_x5r_temperature.gif','X7R (-55..125 °C) vs X5R (-55..85 °C): capacitance change (limits ±15 %, curves illustrative)',T,[(x7,'X7R',G.C['a']),(x5,'X5R',G.C['b'])],'temperature (°C)','ΔC / C25 (%)',bands=[(85,125,'X5R not rated',G.C['b'])],ylim=(-20,10),
  readout=lambda i:'T = %.0f °C   X7R %.1f %%   X5R %s'%(T[i],x7[i],('%.1f %%'%x5[i]) if not np.isnan(x5[i]) else 'out of range'))
e=views('x7r','board1',['C17','C15'],['5V_SYS'],co=[dict(ref='C17',text='C17 (22 µF 16 V X5R)'),dict(ref='C15',text='C15 (2.7 nF 16 V X7R)')],margin=8,
  caps=dict(pcb='**Board 1 PCB.** X5R bulk cap C17 (22 µF) next to X7R C15 (2.7 nF) on the boost block.',sch='**Board 1 schematic.** The same X5R/X7R parts.',d3='**Board 1 3D.** C17, C41, C2.'))
e2=views('x7r','carrier',['C8'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='C8',text='C8 (10 nF 50 V C0G, load-cell signal)')],margin=14,
  caps=dict(pcb='**Carrier v3 PCB.** X7R 10 nF C0G C8 on the load-cell signal (the other 10 nF caps are X7R).',d3='**Carrier v3 3D.** The disc ceramics.'))
note('Components/X7R and X5R dielectrics',e+e2+[('x7r_x5r_temperature.gif','**GIF.** Class 2 temperature swing: X7R stays within ±15 % to 125 °C, X5R only to 85 °C.')],'assets x7r_*; Board 1 pcb/sch/3d; Carrier v3 pcb/3d')
files=finish('b01'); print(len(files))
