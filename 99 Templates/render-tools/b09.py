from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 decoupling
f=np.logspace(5,9,300)
def zc(C,esl,esr): return np.abs(esr+1j*(2*np.pi*f*esl-1/(2*np.pi*f*C)))
sw('decoupling_cap_impedance.gif','Cap impedance: 100 nF 0603 vs 10 µF 0805 (ESL 0.6/0.9 nH assumed)',f,[(zc(100e-9,0.6e-9,0.02),'100 nF',G.C['a']),(zc(10e-6,0.9e-9,0.005),'10 µF',G.C['b'])],'frequency (Hz)','|Z| (Ω)',logx=True,logy=True,readout=lambda i:'%.3g Hz: 100n %.3f Ω, 10µ %.3f Ω'%(f[i],zc(100e-9,0.6e-9,0.02)[i],zc(10e-6,0.9e-9,0.005)[i]))
e=views('decap','board1',['U9','C11','C9'],['/B1-1 Power/VSYS'],co=[dict(ref='C11',text='C11 (100 nF X7R): next to U9 VIN'),dict(ref='C9',text='C9 (10 µF X5R)')],margin=5,caps=dict(pcb='**Board 1 PCB.** VSYS (green) at U9 (TPS61088): C11 (100 nF) for high frequency, C9/C10 (10 µF) for bulk.',sch='**Board 1 schematic.** VSYS decoupling.',d3='**Board 1 3D.**'))
note('Power/Decoupling capacitor',e+[('decoupling_cap_impedance.gif','**GIF.** Each cap is low impedance only near its self-resonance $1/(2\\pi\\sqrt{LC})$, so values are mixed.')],'assets decap_*, decoupling_cap_impedance; Board 1 pcb/sch/3d')
# 2 dropout
Vi=np.linspace(4.5,7,200); Vo=np.minimum(5.0,Vi-0.28)
sw('ldo_dropout_lp2985.gif','Carrier U1 (LP2985-5.0): output vs VBAT at 150 mA (dropout ~0.28 V typ)',Vi,[(Vo,'+5VA out',G.C['a']),(Vi,'VBAT in',G.C['d'])],'VBAT (V)','V',marks=[(5.28,'regulation edge')],readout=lambda i:'VBAT %.2f V -> out %.2f V %s'%(Vi[i],Vo[i],'(in dropout)' if Vo[i]<5 else ''))
e=views('dropout','carrier',['U1'],['/VBAT','/+5VA'],co=[dict(ref='U1',text='U1 (LP2985-5.0 LDO): VBAT -> +5VA')],margin=8,caps=dict(pcb='**Carrier v3 PCB.** U1 (LP2985-5.0) makes +5VA (magenta) from VBAT (green) for the analog side.',d3='**Carrier v3 3D.**'))
note('Power/Dropout voltage',e+[('ldo_dropout_lp2985.gif','**GIF.** Below $V_{out}+V_{DO}$ the LDO stops regulating and the output follows the input.')],'assets dropout_*, ldo_dropout_lp2985; Carrier v3 pcb/3d (no Carrier schematic in KiCad 7)')
# 3 energy budget
ph=['safe','armed','sequence','peak']; I3=[12.2,26.0,36.8,84.9]
Ib=[i*3.3/(7.2*0.85)+0.07 for i in I3]; H=[2900*0.7/b for b in Ib]
G.bars('energy_budget_lc1.gif','LC1 runtime on 2S 30Q (2.9 Ah min, 70 % cold, 85 % buck assumed)',ph,grow(H,10),['']*9+['3.3 V loads: %.1f / %.1f / %.1f / %.1f mA (spec/loads.yaml)'%tuple(I3)],ylabel='hours',fmt='{:.0f}')
e=views('energy','lc1',['U3','L2'],['V3V3'],co=[dict(ref='U3',text='U3 (TPS62177 buck): pack -> 3.3 V'),dict(ref='L2',text='L2 (10 µH)')],margin=6,caps=dict(pcb='**LC1 PCB.** U3 (TPS62177) feeds V3V3 (green), which carries the loads in the budget.',sch='**LC1 schematic.** Main 3.3 V buck.'))
note('Power/Energy budget',e+[('energy_budget_lc1.gif','**GIF.** $t=C_{usable}/I_{bat}$, $I_{bat}=I_{3V3}\\cdot3.3/(7.2\\,\\eta)$; load numbers from spec/loads.yaml.')],'assets energy_*, energy_budget_lc1; LC1 pcb/sch')
# 4 feedback divider
Rt=np.linspace(150e3,260e3,100)
sw('feedback_divider_buck.gif','U11 (TLV62569): Vout = 0.6 V (1 + R18 / R19), R19 = 49.9k',Rt,[(0.6*(1+Rt/49.9e3),'Vout (V)',G.C['a'])],'R18 (Ω)','V',marks=[(226e3,'R18 = 226k -> 3.32 V')],readout=lambda i:'R18 %.0fk -> %.3f V'%(Rt[i]/1e3,0.6*(1+Rt[i]/49.9e3)))
e=views('fbdiv','board1',['R18','R19','U11'],['/B1-1 Power/BUCK_FB'],co=[dict(ref='R18',text='R18 (226k 1%)'),dict(ref='R19',text='R19 (49.9k 1%)'),dict(ref='U11',text='U11 (TLV62569 buck)')],margin=4,caps=dict(pcb='**Board 1 PCB.** BUCK_FB (green) divider R18/R19 at U11 (TLV62569).',sch='**Board 1 schematic.** Divider sets 3.32 V; the boost uses R14/R15 (178k/56.2k) for 5.02 V.',d3='**Board 1 3D.**'))
note('Power/Feedback divider',e+[('feedback_divider_buck.gif','**GIF.** $V_{out}=V_{ref}(1+R_{top}/R_{bot})$ with $V_{ref}=0.6$ V.')],'assets fbdiv_*, feedback_divider_buck; Board 1 pcb/sch/3d')
# 5 forced PWM
tt=np.linspace(0,60,600)
fp=0.5+0.5*np.sign(np.sin(2*np.pi*tt/1.67)); pfm=np.where((tt%15)<3,0.5+0.5*np.sign(np.sin(2*np.pi*tt/1.67)),0)
ts('fpwm_vs_pfm.gif','Light load: forced PWM keeps switching at 600 kHz, PFM bursts (illustrative)',tt,[(fp+1.3,'FPWM switch node',G.C['a']),(pfm,'PFM switch node',G.C['b'])],'time (µs)','',ylim=(-0.3,2.6))
e=views('fpwm','board1',['U9','R11'],['/B1-1 Power/BOOST_ILIM'],co=[dict(ref='U9',text='U9 (TPS61088 boost)'),dict(ref='R11',text='R11 (56.2k): ILIM 8.2 A, FPWM eq 4')],margin=4,caps=dict(pcb='**Board 1 PCB.** R11 (56.2 kΩ) on BOOST_ILIM; its value note uses the datasheet FPWM current-limit equation.',sch='**Board 1 schematic.** U9 (TPS61088) ILIM and FSW resistors.',d3='**Board 1 3D.**'))
note('Power/Forced PWM mode',e+[('fpwm_vs_pfm.gif','**GIF.** FPWM gives a fixed switching frequency (predictable noise) at the cost of light-load efficiency.')],'assets fpwm_*, fpwm_vs_pfm; Board 1 pcb/sch/3d')
# 6 hold-up
C=2200e-6; I=0.3; dV=np.linspace(0,1.5,100)
sw('holdup_carrier_c1.gif','Carrier C1 (2200 µF, DNP): hold-up time t = C ΔV / I at 300 mA (load assumed)',dV,[(C*dV/I*1e3,'t (ms)',G.C['c'])],'allowed droop ΔV (V)','ms',readout=lambda i:'ΔV %.2f V -> %.1f ms'%(dV[i],C*dV[i]/I*1e3))
e=views('holdup','carrier',['C1','D1'],['+5V'],co=[dict(ref='C1',text='C1 (2200 µF 16V, DNP)'),dict(ref='D1',text='D1 (Schottky OR into +5V)')],margin=8,caps=dict(pcb='**Carrier v3 PCB.** C1 (2200 µF, footprint fitted but DNP) on +5V (green) after D1 (Schottky): a hold-up option.',d3='**Carrier v3 3D.**'))
note('Power/Hold-up capacitor',e+[('holdup_carrier_c1.gif','**GIF.** The diode stops the cap back-feeding the source; the cap rides through short dropouts.')],'assets holdup_*, holdup_carrier_c1; Carrier v3 pcb/3d')
# 7 hot loop
def draw(ax,fr,n):
    k=fr/(n-1); on=(fr//4)%2==0
    pts={'VSYS':(1,3),'L_BOOST1':(3.5,3),'SW':(5.5,3),'U9 low-side':(5.5,1),'C17 out':(8,2),'GND':(5.5,0.3)}
    for nm,(x,y) in pts.items(): ax.plot(x,y,'o',color=G.FG); ax.text(x,y+.25,nm,ha='center',fontsize=7,color=G.FG)
    ax.plot([1,3.5,5.5],[3,3,3],color=G.C['b'],lw=3)
    if on: ax.plot([5.5,5.5],[3,0.3],color=G.C['b'],lw=3)
    else: ax.plot([5.5,8,8,5.5],[3,3,0.3,0.3],color=G.C['b'],lw=3)
    ax.add_patch(plt.Rectangle((5.3,0.15),3,3.1,fc='none',ec='y',ls='--')); ax.text(6.9,3.55,'hot loop: current here switches on/off',ha='center',fontsize=8,color='y')
    ax.text(5,-0.3,'switch ON: L charges through U9' if on else 'switch OFF: L dumps into C17',ha='center',fontsize=8.5,color=G.FG)
G.scene('hot_loop_boost.gif','Boost hot loop: switch, output cap, ground return',draw,n=16,fps=3,xlim=(0,10),ylim=(-0.6,3.9))
e=views('hotloop','board1',['U9','C17'],['/B1-1 Power/BOOST_SW','5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088)'),dict(ref='C17',text='C17 (22 µF): 1.8 mm from VOUT')],margin=4,caps=dict(pcb='**Board 1 PCB.** The REV-B boost hot loop: U9 (TPS61088) SW/VOUT/PGND with C17 (22 µF) 1.8 mm away (FND-001).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Hot loop',e+[('hot_loop_boost.gif','**GIF.** In a boost the output-cap loop carries the chopped current, so it must be the smallest loop.')],'assets hotloop_*, hot_loop_boost; Board 1 pcb/sch/3d')
# 8 IR drop
L=np.linspace(0,110,100); R_per=0.5e-3/0.3*1.0
sw('ir_drop_5v_sys_fnd002.gif','5V_SYS on a 0.3 mm, 1 oz track (≈ 1.6 mΩ/mm) at 2 A: rev A ran ~107 mm (FND-002)',L,[(5.02-2*R_per*L,'voltage at the port (V)',G.C['a'])],'track length (mm)','V',marks=[(107,'rev A ~107 mm')],readout=lambda i:'%.0f mm: drop %.2f V'%(L[i],2*R_per*L[i]))
e=views('irdrop2','board1',['U12','U13'],['5V_SYS'],co=[dict(ref='U12',text='U12 (TPS2557): Board 2 port'),dict(ref='U13',text='U13 (TPS2557): Board 3 port')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** 5V_SYS (green) arriving at the port switches U12/U13 (TPS2557), far from the boost at the bottom edge; REV-B widened this path (FND-002).',d3='**Board 1 3D.**'))
note('Power/IR drop',e+[('ir_drop_5v_sys_fnd002.gif','**GIF.** $V_{drop}=I\\,\\rho L/(wt)$; 0.5 mΩ/sq for 1 oz copper.')],'assets irdrop_*, ir_drop_5v_sys_fnd002; Board 1 pcb/3d')
# 9 inductor saturation
I=np.linspace(0,6,200); Lsat=1.0/(1+np.exp((I-3.8)/0.25))*0.95+0.05
sw('inductor_saturation_l1.gif','Charger L1 (1 µH, Isat ≥ 3.5 A): inductance collapses past saturation (curve illustrative)',I,[(Lsat,'L (µH)',G.C['b'])],'current (A)','µH',marks=[(3.5,'Isat spec ≥ 3.5 A')],readout=lambda i:'%.1f A -> %.2f µH'%(I[i],Lsat[i]))
e=views('isat','board1',['L1','U8'],['/B1-1 Power/CHG_SW'],co=[dict(ref='L1',text='L1 (1 µH, Isat ≥ 3.5 A)'),dict(ref='U8',text='U8 (BQ25622 charger)')],margin=5,caps=dict(pcb='**Board 1 PCB.** L1 on CHG_SW (green) at U8 (BQ25622).',sch='**Board 1 schematic.** L1 value note: "TI app circuit; Isat ≥ 3.5 A".',d3='**Board 1 3D.**'))
note('Power/Inductor saturation',e+[('inductor_saturation_l1.gif','**GIF.** Past $I_{sat}$ the core saturates, L drops and ripple current spikes.')],'assets isat_*, inductor_saturation_l1; Board 1 pcb/sch/3d')
# 10 inrush
tt=np.linspace(0,10e-3,400); Css=47e-9; tss=4.7e-3
Vout=5.02*np.minimum(1,tt/tss); Iin=66e-6*5.02/tss*np.where(tt<tss,1,0)
ts('inrush_softstart_u9.gif','U9 soft start (C14 47 nF): 5V_SYS ramp and cap current (illustrative)',tt*1e3,[(Vout,'5V_SYS (V)',G.C['a']),(Iin*20,'cap charge current x20 (A)',G.C['b'])],'time (ms)','',ylim=(0,6))
e=views('inrush','board1',['C14','U9'],['/B1-1 Power/BOOST_SS'],co=[dict(ref='C14',text='C14 (47 nF): soft-start'),dict(ref='U9',text='U9 (TPS61088)')],margin=4,caps=dict(pcb='**Board 1 PCB.** C14 (47 nF) on BOOST_SS sets how fast U9 (TPS61088) ramps its output.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Inrush current',e+[('inrush_softstart_u9.gif','**GIF.** $I=C\\,dV/dt$: a slower ramp means a smaller inrush into the output caps.')],'assets inrush_*, inrush_softstart_u9; Board 1 pcb/sch/3d')
# 11 Tj
P=np.linspace(0,3,100)
sw('junction_temp_theta.gif','Tj = Ta + P θJA (θJA 41.7 °C/W, paper-design eFuse; Ta 25 °C)',P,[(25+41.7*P,'Tj (°C)',G.C['b'])],'power dissipated (W)','°C',marks=[(3.08,'')],readout=lambda i:'%.2f W -> Tj %.0f °C'%(P[i],25+41.7*P[i]),xlim=(0,3))
e=views('tj','lc1',['U5'],['FIRE_P'],co=[dict(ref='U5',text='U5 (TPS26636 eFuse): exposed pad to GND copper')],margin=6,caps=dict(pcb='**LC1 PCB.** U5 (TPS26636) sits on copper that spreads heat from its thermal pad (DEC-002).',sch='**LC1 schematic.**'))
note('Power/Junction temperature',e+[('junction_temp_theta.gif','**GIF.** Every watt raises $T_j$ by $\\theta_{JA}$; 154 °C is where the paper-design eFuse shuts down.')],'assets tj_*, junction_temp_theta; LC1 pcb/sch')
# 12 LDO
Il=np.linspace(0,0.15,100); Pd=(7.4-5.0)*Il
sw('ldo_power_lp2985.gif','Carrier U1 (LP2985-5.0): heat = (Vin - Vout) I, from a 7.4 V pack (Vin assumed)',Il*1e3,[(Pd*1e3,'P (mW)',G.C['b'])],'load current (mA)','mW',readout=lambda i:'%.0f mA -> %.0f mW, efficiency %.0f %%'%(Il[i]*1e3,Pd[i]*1e3,5/7.4*100))
e=views('ldo','carrier',['U1'],['/+5VA'],co=[dict(ref='U1',text='U1 (LP2985-5.0 LDO)')],margin=8,caps=dict(pcb='**Carrier v3 PCB.** U1 (LP2985-5.0) for a quiet +5VA rail (magenta).',d3='**Carrier v3 3D.**'))
e+=views('ldo','lc1',['U4'],['ARM'],co=[dict(ref='U4',text='U4 (TPS70933 LDO): ARM rail')],margin=6,caps=dict(pcb='**LC1 PCB.** U4 (TPS70933) makes the 3.3 V ARM rail (green), enabled by ARM_EN.',sch='**LC1 schematic.**'))
note('Power/LDO',e+[('ldo_power_lp2985.gif','**GIF.** An LDO burns $(V_{in}-V_{out})I$ as heat; quiet output, poor efficiency at large drop.')],'assets ldo_*, ldo_power_lp2985; Carrier v3 pcb/3d + LC1 pcb/sch')
finish('b09')
