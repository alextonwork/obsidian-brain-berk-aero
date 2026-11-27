from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1')
sw=G.sweep; ts=G.timeseries
# 1 analog/digital supply split
f=np.logspace(4,9,200); Z=np.abs(1j*2*np.pi*f*0.5e-6+ 600*(f/1e8)**2/(1+(f/1e8)**2))
x=f/1e8; Zb=0.05+600*x*np.sqrt(2)/np.sqrt(1+x**2)
sw('ferrite_split_impedance.gif','FB1 600 Ω @ 100 MHz between 3V3_D and 3V3_A (shape illustrative)',f,[(Zb,'|Z| of FB1 (Ω)',G.C['b'])],'frequency (Hz)','Ω',logx=True,logy=True,marks=[(1e8,'100 MHz: 600 Ω')],readout=lambda i:'%.2g Hz: %.3g Ω'%(f[i],Zb[i]))
e=views('adsplit2','board1',['FB1'],['3V3_A','3V3_D'],co=[dict(ref='FB1',text='FB1 (600 Ω bead): 3V3_D in, 3V3_A out')],margin=8,caps=dict(pcb='**Board 1 PCB.** 3V3_D (green) feeds FB1 (600 Ω bead), whose output 3V3_A (magenta) supplies the sensors.',sch='**Board 1 schematic.** FB1 (ferrite bead) splits the digital and analog 3.3 V rails.',d3='**Board 1 3D.**'))
note('Power/Analog and digital supply split',e+[('ferrite_split_impedance.gif','**GIF.** The bead is near 0 Ω at DC and blocks MHz noise from the digital side.')],'assets adsplit_*, ferrite_split_impedance; Board 1 pcb/sch/3d')
# 2 BATFET
I=np.linspace(0,10,100)
sw('batfet_ocp_fnd004.gif','Board 1: port limits could ask more than the BQ25622 BATFET allows (FND-004)',I,[(np.where(I<6,1,0),'BATFET on (1) / tripped (0)',G.C['c'])],'battery discharge current (A)','state',marks=[(6,'BATFET OCP 6 A'),(9,'worst case ~9 A')],readout=lambda i:'%.1f A -> %s'%(I[i],'BATFET conducts' if I[i]<6 else 'BATFET trips'),ylim=(-0.2,1.3))
e=views('batfet','board1',['U8'],['/B1-1 Power/LIHV_BAT_POS','VSYS'],co=[dict(ref='U8',text='U8 (BQ25622 charger): BATFET between BAT and VSYS')],margin=8,caps=dict(pcb='**Board 1 PCB.** U8 (BQ25622) internal BATFET connects LIHV_BAT_POS (green) to VSYS (magenta).',sch='**Board 1 schematic.** U8 (BQ25622) BAT and SYS pins.',d3='**Board 1 3D.**'))
note('Power/BATFET',e+[('batfet_ocp_fnd004.gif','**GIF.** Two port limits of 2.16-2.68 A plus the system could pull ~9 A, above the 6 A BATFET OCP (FND-004).')],'assets batfet_*, batfet_ocp_fnd004; Board 1 pcb/sch/3d')
# 3 back-to-back
def draw(ax,fr,n):
    k=fr//(n//3)
    for x,l,on in ((3,'Q1 (DO, discharge)',k!=1),(6.5,'Q2 (CO, charge)',k!=2)):
        ax.add_patch(plt.Rectangle((x-1,1.6),2,1.2,fc=G.C['c'] if on else '#555')); ax.text(x,2.2,l,ha='center',fontsize=8,color='k')
    ax.plot([0.5,2],[2.2,2.2],[4,5.5],[2.2,2.2],[7.5,9.5],[2.2,2.2],color=G.FG,lw=2)
    ax.annotate('',xy=(3.5,1.3),xytext=(2.5,1.3),arrowprops=dict(arrowstyle='->',color='y')); ax.annotate('',xy=(6.0,1.3),xytext=(7.0,1.3),arrowprops=dict(arrowstyle='->',color='y'))
    ax.text(3,0.9,'body diode',fontsize=7,color='y',ha='center'); ax.text(6.5,0.9,'body diode (opposed)',fontsize=7,color='y',ha='center')
    ax.text(5,3.6,['both on: current flows both ways','Q1 off: discharge blocked, charging still possible','Q2 off: charge blocked, discharge still possible'][k],ha='center',fontsize=9,color=G.FG)
G.scene('back_to_back_fets.gif','LC1 pack protection: Q1/Q2 CSD17577Q3A back to back',draw,n=15,fps=2,xlim=(0,10),ylim=(0.5,4))
e=views('b2b','lc1',['Q1','Q2','U1'],['PROT_DRAIN','BATN'],co=[dict(ref='Q1',text='Q1 (CSD17577Q3A): gated by PROT_DO'),dict(ref='Q2',text='Q2 (CSD17577Q3A): gated by PROT_CO'),dict(ref='U1',text='U1 (S-8252, battery protection chip)')],margin=6,caps=dict(pcb='**LC1 PCB.** Q1 and Q2 (CSD17577Q3A) share PROT_DRAIN (green); U1 (S-8252) drives their gates.',sch='**LC1 schematic.** Common-drain pair in the pack minus lead, driven by U1 (S-8252).'))
note('Power/Back-to-back MOSFETs',e+[('back_to_back_fets.gif','**GIF.** Opposed body diodes let U1 (S-8252) block charge and discharge separately.')],'assets b2b_*, back_to_back_fets; LC1 pcb/sch (no LC1 3D render)')
# 4 CC-CV
t=np.linspace(0,4,300); tcc=2.55
V=np.where(t<tcc,6.4+2.0*(t/tcc)**0.6,8.4); Ic=np.where(t<tcc,1.0,np.exp(-(t-tcc)/0.35))
ts('cc_cv_lc1_2s.gif','LC1 2S pack charge with U2 (BQ25886): 1.0 A CC, then 8.4 V CV (illustrative timing)',t,[(V,'pack V',G.C['a']),(Ic*5,'current x5 (A)',G.C['b'])],'hours','V  /  A x5',ylim=(0,9.5))
e=views('cccv','lc1',['U2'],['BAT_P'],co=[dict(ref='U2',text='U2 (BQ25886 2S charger): ICHG 1.0 A')],margin=8,caps=dict(pcb='**LC1 PCB.** U2 (BQ25886) charges the 2S pack on BAT_P (green).',sch='**LC1 schematic.** U2 (BQ25886) with ICHG and ILIM resistors (ICHG = 3810/R, 3.83 kΩ → 1.0 A).'))
note('Power/Battery charging CC-CV',e+[('cc_cv_lc1_2s.gif','**GIF.** Constant current until 4.2 V/cell, then constant voltage while current tapers.')],'assets cccv_*, cc_cv_lc1_2s; LC1 pcb/sch')
# 5 protection IC
Ip=np.linspace(0,40,200); Vds=Ip*0.0086
sw('s8252_overcurrent.gif','U1 (S-8252) trips when the FET drop reaches 0.200 V',Ip,[(Vds,'V across Q1+Q2 (8.6 mΩ max)',G.C['a'])],'pack current (A)','V',marks=[(0.2/0.0086,'trip ≈ 23 A')],readout=lambda i:'%.0f A -> %.3f V %s'%(Ip[i],Vds[i],'TRIP' if Vds[i]>=0.2 else ''),ylim=(0,0.36))
e=views('prot','lc1',['U1','R3'],['PROT_VM','PROT_DO','PROT_CO'],co=[dict(ref='U1',text='U1 (S-8252, battery protection chip)'),dict(ref='R3',text='R3 (2k): VM sense')],margin=6,caps=dict(pcb='**LC1 PCB.** U1 (S-8252) senses the pack through R3 (2 kΩ) on VM and drives PROT_DO/PROT_CO.',sch='**LC1 schematic.** U1 (S-8252) with R1/R2 (470 Ω) and C1/C2 (100 nF) supply filters.'))
note('Power/Battery protection IC',e+[('s8252_overcurrent.gif','**GIF.** $I_{trip}=V_{OCD}/R_{FETs}=0.200/0.0086\\approx23$ A (paper-design FET values; LC1 uses CSD17577Q3A).')],'assets prot_*, s8252_overcurrent; LC1 pcb/sch')
# 6 sag
tt=np.linspace(0,2,300); Il=np.where((tt>0.5)&(tt<1.5),4.81,0.1); Vb=7.2-Il*(0.04+0.0086)
ts('battery_sag_fire.gif','LC1 pack during a fire pulse at the 4.81 A eFuse limit (R_pack 40 mΩ assumed)',tt,[(Vb,'pack V',G.C['a'])],'time (s)','V',ylim=(6.8,7.3))
e=views('sag','lc1',['F1','U5'],['BAT_P','FUSED'],co=[dict(ref='F1',text='F1 (8 A fuse)'),dict(ref='U5',text='U5 (TPS26636 eFuse): 4.81 A limit')],margin=6,caps=dict(pcb='**LC1 PCB.** Fire current from BAT_P through F1 (8 A fuse) toward U5 (TPS26636 eFuse).',sch='**LC1 schematic.** Pack input path.'))
note('Power/Battery sag',e+[('battery_sag_fire.gif','**GIF.** $\\Delta V=I\\,(R_{cells}+R_{FET})$: about 0.23 V at 4.81 A (cell resistance assumed).')],'assets sag_*, battery_sag_fire; LC1 pcb/sch')
# 7 boost
Vin,Vo,L,fs=3.7,5.02,1e-6,600e3; Dc=1-Vin/Vo; T=1/fs; Io=2.0
tt=np.linspace(0,4*T,400); ph=(tt%T)/T; Iin=Io/(1-Dc); dI=Vin*Dc*T/L
il=np.where(ph<Dc,Iin-dI/2+dI*ph/Dc,Iin+dI/2-dI*(ph-Dc)/(1-Dc))
ts('boost_inductor_current.gif','U9 (TPS61088): 3.7 V -> 5.02 V, 600 kHz, L_BOOST1 1 µH, 2 A out (D = %.2f)'%Dc,tt*1e6,[(il,'inductor current (A)',G.C['b'])],'time (µs)','A')
e=views('boost','board1',['U9','L_BOOST1','R14','R15'],['/B1-1 Power/BOOST_SW','5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088 boost)'),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH XAL4020)'),dict(ref='R14',text='R14/R15 (178k/56.2k): 5.02 V')],margin=5,caps=dict(pcb='**Board 1 PCB.** VSYS → L_BOOST1 (1 µH) → U9 (TPS61088) → 5V_SYS (magenta); BOOST_SW in green.',sch='**Board 1 schematic.** U9 (TPS61088) with R12 (270k, 600 kHz) and R11 (56.2k, 8.2 A ILIM).',d3='**Board 1 3D.**'))
note('Power/Boost converter',e+[('boost_inductor_current.gif','**GIF.** $D=1-V_{in}/V_{out}$; the inductor ramps up while the switch is on, then dumps into the output.')],'assets boost_*, boost_inductor_current; Board 1 pcb/sch/3d')
# 8 buck
Vin,Vo,L,fs=5.0,3.317,2.2e-6,1.5e6; Dc=Vo/Vin; T=1/fs; Io=1.0; dI=(Vin-Vo)*Dc*T/L
tt=np.linspace(0,4*T,400); ph=(tt%T)/T
il=np.where(ph<Dc,Io-dI/2+dI*ph/Dc,Io+dI/2-dI*(ph-Dc)/(1-Dc))
ts('buck_inductor_current.gif','U11 (TLV62569): 5 V -> 3.32 V, L2 2.2 µH, 1 A (D = %.2f, ~1.5 MHz)'%Dc,tt*1e6,[(il,'inductor current (A)',G.C['b'])],'time (µs)','A')
e=views('buck','board1',['U11','L2','R18','R19'],['3V3_D','/B1-1 Power/BUCK_SW'],co=[dict(ref='U11',text='U11 (TLV62569 buck)'),dict(ref='L2',text='L2 (2.2 µH)'),dict(ref='R18',text='R18/R19 (226k/49.9k): 3.32 V')],margin=5,caps=dict(pcb='**Board 1 PCB.** 5V_SYS → U11 (TLV62569) → L2 (2.2 µH) → 3V3_D (green).',sch='**Board 1 schematic.** U11 (TLV62569) with feedback R18/R19.',d3='**Board 1 3D.**'))
note('Power/Buck converter',e+[('buck_inductor_current.gif','**GIF.** $D=V_{out}/V_{in}$; ripple $\\Delta I=(V_{in}-V_{out})D/(fL)$.')],'assets buck_*, buck_inductor_current; Board 1 pcb/sch/3d')
# 9 bulk
tt=np.linspace(0,200e-6,300); step=np.where(tt>50e-6,2.0,0.0)
def droop(C): return 5.0-np.where(tt>50e-6,np.minimum(step*(tt-50e-6)/C,0.5)*np.exp(-(tt-50e-6)/30e-6),0)
ts('bulk_cap_droop.gif','5V_SYS droop for a 2 A load step before the loop reacts (illustrative)',tt*1e6,[(droop(22e-6),'22 µF',G.C['b']),(droop(66e-6),'66 µF (C17+C18+C19)',G.C['c'])],'time (µs)','V',ylim=(4.4,5.1))
e=views('bulk','board1',['C17','C18','C19'],['5V_SYS'],co=[dict(ref='C17',text='C17 (22 µF 16V X5R)'),dict(ref='C19',text='C19 (22 µF 16V X5R)')],margin=5,caps=dict(pcb='**Board 1 PCB.** Bulk on 5V_SYS: C17/C18/C19 (3 × 22 µF X5R) at 1.8/4.1/6.4 mm from U9 VOUT.',sch='**Board 1 schematic.** Output bulk caps.',d3='**Board 1 3D.**'))
note('Power/Bulk capacitance',e+[('bulk_cap_droop.gif','**GIF.** $\\Delta V\\approx I\\,\\Delta t/C$: tripling C cuts the droop to a third (ceramic DC-bias derating ignored).')],'assets bulk_*, bulk_cap_droop; Board 1 pcb/sch/3d')
# 10 compensation
fq=np.logspace(2,7,300); fz=1/(2*np.pi*13e3*2.7e-9); fp=1/(2*np.pi*13e3*15e-12)
G_=20*np.log10(np.abs((1+1j*fq/fz)/(1j*fq/fz*(1+1j*fq/fp))))+20
sw('compensation_type2_u9.gif','U9 comp: R13 13k + C15 2.7 nF zero (%.1f kHz), C16 15 pF pole (%.0f kHz)'%(fz/1e3,fp/1e3),fq,[(G_,'EA gain (dB, relative)',G.C['a'])],'frequency (Hz)','dB',logx=True,marks=[(fz,'zero'),(2e4,'fc 20 kHz'),(fp,'pole')],readout=lambda i:'%.3g Hz: %.1f dB'%(fq[i],G_[i]))
e=views('comp','board1',['R13','C15','C16'],['/B1-1 Power/BOOST_COMP','/B1-1 Power/BOOST_COMP_RC'],co=[dict(ref='R13',text='R13 (13k)'),dict(ref='C15',text='C15 (2.7 nF)'),dict(ref='C16',text='C16 (15 pF C0G)')],margin=4,caps=dict(pcb='**Board 1 PCB.** The U9 (TPS61088) COMP network: R13 (13 kΩ), C15 (2.7 nF), C16 (15 pF).',sch='**Board 1 schematic.** Type II network, designed for $f_c\\approx20$ kHz.',d3='**Board 1 3D.**'))
note('Power/Compensation network',e+[('compensation_type2_u9.gif','**GIF.** $f_z=1/(2\\pi R_{13}C_{15})$, $f_p=1/(2\\pi R_{13}C_{16})$ shape the loop around 20 kHz.')],'assets comp_*, compensation_type2_u9; Board 1 pcb/sch/3d')
# 11 copper weight
oz=['0.5 oz inner','1 oz inner']; R=[3.5,1.75]
G.bars('copper_weight_chg_sw.gif','CHG_SW on In2 (~6 mm, 1.7-2.1 mm wide): resistance vs inner copper (FND-018)',oz,grow(R,10),['']*9+['~30 mW at 3 A with 0.5 oz; DEC-004 picks 1 oz inner'],ylabel='mΩ',fmt='{:.2f}')
e=views('cuw','board1',['U8','L1'],['/B1-1 Power/CHG_SW'],co=[dict(ref='U8',text='U8 (BQ25622): SW node partly on In2'),dict(ref='L1',text='L1 (1 µH charger inductor)')],margin=5,caps=dict(pcb='**Board 1 PCB.** CHG_SW (green) between U8 (BQ25622) and L1 (1 µH); part of it runs on In2, where copper weight sets its resistance (UNK-011).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Copper weight',e+[('copper_weight_chg_sw.gif','**GIF.** Halving copper thickness doubles $R=\\rho L/(wt)$; 1 oz ≈ 35 µm.')],'assets cuw_*, copper_weight_chg_sw; Board 1 pcb/sch/3d')
# 12 current limiting
Rl=np.linspace(2.5e3,8e3,100)
sw('efuse_ilim_tps26636.gif','LC1 U5 (TPS26636) current limit vs R_ILIM (≈ 18 kΩ·A / R, fitted to 3.74 kΩ → 4.81 A)',Rl,[(4.81*3.74e3/Rl,'I_LIM (A)',G.C['b'])],'R_ILIM (Ω)','A',marks=[(3.74e3,'R27 3.74 kΩ')],readout=lambda i:'%.2f kΩ -> %.2f A'%(Rl[i]/1e3,4.81*3.74e3/Rl[i]))
e=views('ilim','lc1',['U5','R27'],['EF_ILIM','FIRE_P'],co=[dict(ref='U5',text='U5 (TPS26636 eFuse)'),dict(ref='R27',text='R27 (3.74k): ILIM ≈ 4.81 A ±7 %')],margin=6,caps=dict(pcb='**LC1 PCB.** R27 (3.74 kΩ) on EF_ILIM sets the U5 (TPS26636) fire-path limit (DEC-002).',sch='**LC1 schematic.** U5 (TPS26636) with ILIM, UVLO (360k/100k ≈ 5.5 V) and IMON.'))
e+=views('ilim','board1',['U12','R21'],['/B1-1 Power/5V_B2'],co=[dict(ref='U12',text='U12 (TPS2557 load switch)'),dict(ref='R21',text='R21 (53.6k): 1.80-2.28 A')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** U12 (TPS2557) limits the Board 2 port 5V_B2 (green) to 1.80-2.28 A via R21 (53.6 kΩ).',d3='**Board 1 3D.**'))
note('Power/Current limiting',e+[('efuse_ilim_tps26636.gif','**GIF.** Limit current scales as $1/R_{ILIM}$ (inverse-law fit through the LC1 design point; see the datasheet table for the exact constant).')],'assets ilim_*, efuse_ilim_tps26636; LC1 pcb/sch + Board 1 pcb/3d')
finish('b08')
