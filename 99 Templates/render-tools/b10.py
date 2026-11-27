from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 2S pack
soc=np.linspace(0,100,200); vc=3.0+0.45*(soc/100)**0.35+0.75*(soc/100)**3
sw('li_ion_2s_pack_lc1.gif','LC1 pack: 2 × Samsung 30Q in series (curve shape illustrative)',soc,[(2*vc,'pack V',G.C['a'])],'state of charge (%)','V',marks=[(0,'6.0 V cutoff'),(100,'8.4 V full')],readout=lambda i:'%.0f %% -> %.2f V (%.2f V/cell)'%(soc[i],2*vc[i],vc[i]),ylim=(5.8,8.6))
e=views('pack2s','lc1',['J1','F1'],['BAT_P','BATN'],co=[dict(ref='J1',text='J1 (XT30 PACK): 2S 30Q'),dict(ref='F1',text='F1 (8 A fuse)')],margin=6,caps=dict(pcb='**LC1 PCB.** J1 (XT30) brings in the 2S pack: BAT_P (green) through F1 (8 A fuse), BATN (magenta) to the protection FETs.',sch='**LC1 schematic.** Pack input.'))
note('Power/Li-ion 2S pack',e+[('li_ion_2s_pack_lc1.gif','**GIF.** 2S: 8.4 V full, 7.2 V nominal, 6.0 V cutoff (3.0 V/cell); 2.9 Ah minimum capacity.')],'assets pack2s_*, li_ion_2s_pack_lc1; LC1 pcb/sch')
# 2 LiHV
soc=np.linspace(0,100,200); li=3.0+0.45*(soc/100)**0.35+0.75*(soc/100)**3; hv=li*4.35/4.2
sw('lihv_vs_liion.gif','LiHV charges to 4.35 V/cell instead of 4.2 V (curves illustrative)',soc,[(li,'Li-ion 4.20 V',G.C['a']),(hv,'LiHV 4.35 V (Board 1)',G.C['b'])],'state of charge (%)','V/cell',readout=lambda i:'%.0f %%: %.2f V vs %.2f V'%(soc[i],li[i],hv[i]))
e=views('lihv','board1',['U8','J_BATT1'],['/B1-1 Power/LIHV_BAT_POS'],co=[dict(ref='U8',text='U8 (BQ25622): 4.35 V termination'),dict(ref='J_BATT1',text='J_BATT1 (BT2.0 pigtail, 1S LiHV)')],margin=6,caps=dict(pcb='**Board 1 PCB.** LIHV_BAT_POS (green) from J_BATT1 (BT2.0 pigtail) to U8 (BQ25622).',sch='**Board 1 schematic.** "1S LIHV charger + power path (set 4.35 V termination)"; battery noted as BETAFPV Lava II 1S 680 mAh LiHV.',d3='**Board 1 3D.**'))
note('Power/LiHV cell',e+[('lihv_vs_liion.gif','**GIF.** A LiHV cell stores more by charging higher; the charger must be set to 4.35 V, never more.')],'assets lihv_*, lihv_vs_liion; Board 1 pcb/sch/3d')
# 3 load shedding
tt=np.linspace(0,10,300); vb=4.0-0.06*tt-np.where(tt>6,0,0)
on2=np.where(tt<6,1.0,0.0); on3=np.where(tt<8,1.0,0.0)
ts('load_shedding_ports.gif','Firmware drops LSW1_EN/LSW2_EN as the battery falls (thresholds illustrative)',tt,[(vb,'battery V',G.C['a']),(on2*0.5+2.9,'Board 2 port (U12)',G.C['b']),(on3*0.5+2.2,'Board 3 port (U13)',G.C['c'])],'time (min)','',ylim=(2,4.2))
e=views('shed','board1',['U12','U13'],['LSW1_EN','LSW2_EN'],co=[dict(ref='U12',text='U12 (TPS2557): EN from A1'),dict(ref='U13',text='U13 (TPS2557): EN from A1')],margin=6,caps=dict(pcb='**Board 1 PCB.** LSW1_EN/LSW2_EN from A1 (Teensy 4.1) switch the Board 2/3 ports, so firmware can shed them.',sch='**Board 1 schematic.** EN pins with R20 (100k) pull-downs.',d3='**Board 1 3D.**'))
note('Power/Load shedding',e+[('load_shedding_ports.gif','**GIF.** Turning off non-critical loads first keeps the flight computer alive longer.')],'assets shed_*, load_shedding_ports; Board 1 pcb/sch/3d')
# 4 load switch
I=np.linspace(0,3,200); Vo=np.where(I<2.04,5.0-0.08*I,np.maximum(0,5.0-(I-2.04)*40))
sw('load_switch_limit_u12.gif','U12 (TPS2557, R21 53.6k): passes up to 1.80-2.28 A, then limits',I,[(Vo,'5V_B2 (V)',G.C['a'])],'load current (A)','V',marks=[(1.58,'Board 2 peak 1.58 A'),(2.04,'limit (mid)')],readout=lambda i:'%.2f A -> %.2f V'%(I[i],Vo[i]),ylim=(0,5.5))
e=views('lsw','board1',['U12','R21','C27'],['/B1-1 Power/5V_B2','5V_SYS'],co=[dict(ref='U12',text='U12 (TPS2557 load switch)'),dict(ref='R21',text='R21 (53.6k): ILIM'),dict(ref='C27',text='C27 (22 µF) on 5V_B2')],margin=5,caps=dict(pcb='**Board 1 PCB.** 5V_SYS (magenta) in, 5V_B2 (green) out to J_PWR1 (Board 2).',sch='**Board 1 schematic.** U12 (TPS2557) with ILIM, EN and FLT.',d3='**Board 1 3D.**'))
note('Power/Load switch',e+[('load_switch_limit_u12.gif','**GIF.** A load switch adds on/off control and a current limit to a rail (limit knee simplified).')],'assets lsw_*, load_switch_limit_u12; Board 1 pcb/sch/3d')
# 5 NTC window
T=np.linspace(-20,70,200); Rn=10e3*np.exp(3950*(1/(T+273.15)-1/298.15)); par=Rn*17.4e3/(Rn+17.4e3); r=par/(4.12e3+par)*100
sw('ntc_ts_divider_u8.gif','U8 TS pin: R4 4.12k / R5 17.4k with a 10k B3950 NTC (as % of TS bias)',T,[(r,'V_TS / V_BIAS (%)',G.C['a'])],'battery temperature (°C)','%',marks=[(0,'0 °C'),(45,'45 °C')],readout=lambda i:'%.0f °C -> %.1f %% (NTC %.1f kΩ)'%(T[i],r[i],Rn[i]/1e3))
e=views('ntc','board1',['R4','R5','J_BATT_NTC1'],['/B1-1 Power/CHG_TS'],co=[dict(ref='R4',text='R4 (4.12k)'),dict(ref='R5',text='R5 (17.4k)'),dict(ref='J_BATT_NTC1',text='J_BATT_NTC1 (10k B3950 NTC)')],margin=5,caps=dict(pcb='**Board 1 PCB.** CHG_TS (green): R4/R5 plus the pack NTC on J_BATT_NTC1.',sch='**Board 1 schematic.** TS divider into U8 (BQ25622).',d3='**Board 1 3D.**'))
note('Power/NTC temperature window',e+[('ntc_ts_divider_u8.gif','**GIF.** The charger compares this ratio with fixed thresholds to stop charging when the cell is too cold or hot (thresholds: BQ25622 datasheet).')],'assets ntc_*, ntc_ts_divider_u8; Board 1 pcb/sch/3d')
# 6 PMID loop
G.bars('pmid_loop_fnd012.gif','PMID cap GND path to U8 pin 15: layer changes (FND-012, DEC-006)',['rev A (via In1)','REV-B (on F.Cu)'],grow([2,0],10),['']*9+['charger SW moved to In2 so the C4/C5 return stays on top'],ylabel='layer changes',fmt='{:.0f}')
e=views('pmid','board1',['C4','C5','U8'],['/B1-1 Power/CHG_PMID'],co=[dict(ref='C4',text='C4 (10 µF 25V)'),dict(ref='C5',text='C5 (100 nF 25V)'),dict(ref='U8',text='U8 (BQ25622): PMID and GND pin 15')],margin=4,caps=dict(pcb='**Board 1 PCB.** CHG_PMID (green) caps C4/C5 return to U8 (BQ25622) pin 15 on F.Cu after DEC-006.',sch='**Board 1 schematic.** PMID decoupling.',d3='**Board 1 3D.**'))
note('Power/PMID capacitor loop',e+[('pmid_loop_fnd012.gif','**GIF.** The PMID cap is the input hot-loop cap of the charger buck; its ground must reach the IC without vias (datasheet §11.1).')],'assets pmid_*, pmid_loop_fnd012; Board 1 pcb/sch/3d')
# 7 power budget
names=['MCU','LCD','amp+WDT','lamps','ARM lamp','buzzer','cont.','seq.']; pk=[2.9,0.04,0.09,45,5,30,1.5,0.4]
G.bars('power_budget_lc1_peak.gif','LC1 3.3 V peak load by consumer (mW = mA × 3.3 V)',names,grow([p*3.3 for p in pk],10),['']*9+['total ≈ %.0f mW at peak'%(sum(pk)*3.3)],ylabel='mW',fmt='{:.0f}')
e=views('pbud','lc1',['U3'],['V3V3'],co=[dict(ref='U3',text='U3 (TPS62177 buck): supplies V3V3')],margin=8,caps=dict(pcb='**LC1 PCB.** The V3V3 net (green) fanning out from U3 (TPS62177) to the consumers in the budget.',sch='**LC1 schematic.**'))
note('Power/Power budget',e+[('power_budget_lc1_peak.gif','**GIF.** Peak 3.3 V budget from spec/loads.yaml: lamps and buzzer dominate.')],'assets pbud_*, power_budget_lc1_peak; LC1 pcb/sch')
# 8 power path
def draw(ax,fr,n):
    k=fr//(n//3)
    nodes={'VBUS (USB)':(1,3),'PMID':(3.5,3),'buck':(5.5,3),'VSYS':(8,3),'BAT (BATFET)':(8,0.8)}
    for nm,(x,y) in nodes.items(): ax.add_patch(plt.Rectangle((x-.8,y-.3),1.6,.6,fc='#16233b',ec=G.FG)); ax.text(x,y,nm,ha='center',va='center',fontsize=7.5,color=G.FG)
    flows=[[(1.8,3),(2.7,3)],[(4.3,3),(4.7,3)],[(6.3,3),(7.2,3)]]
    if k in(0,1):
        for a,b in flows: ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=G.C['c'],lw=2))
    if k==0: ax.annotate('',xy=(8,1.1),xytext=(8,2.7),arrowprops=dict(arrowstyle='->',color=G.C['c'],lw=2))
    if k==2: ax.annotate('',xy=(8,2.7),xytext=(8,1.1),arrowprops=dict(arrowstyle='->',color=G.C['b'],lw=2))
    if k==1: ax.annotate('',xy=(8,2.7),xytext=(8,1.1),arrowprops=dict(arrowstyle='->',color=G.C['d'],lw=2))
    ax.text(5,4,['USB in: powers VSYS and charges the cell','heavy load: USB + battery both feed VSYS','no USB: battery feeds VSYS through the BATFET'][k],ha='center',fontsize=9,color=G.FG)
G.scene('power_path_bq25622.gif','U8 (BQ25622) power path',draw,n=15,fps=2,xlim=(0,10),ylim=(0.2,4.4))
e=views('ppath','board1',['U8','L1'],['VSYS','/B1-1 Power/VBUS_USB'],co=[dict(ref='U8',text='U8 (BQ25622 power-path charger)'),dict(ref='L1',text='L1 (1 µH)')],margin=6,caps=dict(pcb='**Board 1 PCB.** VBUS_USB (magenta) in, VSYS (green) out from U8 (BQ25622).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Power path charger',e+[('power_path_bq25622.gif','**GIF.** The system runs from USB while charging, and from the battery when USB is absent.')],'assets ppath_*, power_path_bq25622; Board 1 pcb/sch/3d')
# 9 power pours
w=np.linspace(0.3,6,100)
sw('pour_vs_track_resistance.gif','10 mm of 1 oz copper: resistance vs width (track → pour)',w,[(0.5*10/w,'R (mΩ)',G.C['a'])],'copper width (mm)','mΩ',marks=[(0.5,'0.5 mm track'),(4,'pour ~4 mm')],readout=lambda i:'%.1f mm wide -> %.2f mΩ, %.0f mV at 5 A'%(w[i],5/w[i],25/w[i]))
e=views('ppour','board1',['U9','C17'],['5V_SYS','/B1-1 Power/VSYS'],co=[dict(ref='U9',text='U9 (TPS61088): VSYS in, 5V_SYS out'),dict(ref='C17',text='C17 (22 µF) on the VOUT pour')],margin=7,sch=False,caps=dict(pcb='**Board 1 PCB.** 5V_SYS (green) and VSYS (magenta) are copper pours on F.Cu/B.Cu around U9 (TPS61088), not thin tracks.',d3='**Board 1 3D.**'))
note('Power/Power pours',e+[('pour_vs_track_resistance.gif','**GIF.** $R=R_\\square\\,L/w$ with $R_\\square\\approx0.5$ mΩ for 1 oz: width is everything at amps.')],'assets ppour_*, pour_vs_track_resistance; Board 1 pcb/3d')
# 10 RHPZ
Io=np.linspace(0.3,4,100); D=1-3.7/5.02; Rl=5.02/Io; frhp=(1-D)**2*Rl/(2*np.pi*1e-6)
sw('rhp_zero_boost_u9.gif','U9 boost RHP zero: f = (1-D)² R_load / (2π L), 3.7 → 5.02 V, L 1 µH',Io,[(frhp/1e3,'f_RHPZ (kHz)',G.C['b']),(np.full_like(Io,20),'loop crossover 20 kHz',G.C['c'])],'load current (A)','kHz',logy=True,readout=lambda i:'%.1f A -> RHPZ %.0f kHz (%.0f× fc)'%(Io[i],frhp[i]/1e3,frhp[i]/20e3))
e=views('rhpz','board1',['U9','L_BOOST1','R13'],['/B1-1 Power/BOOST_COMP'],co=[dict(ref='U9',text='U9 (TPS61088)'),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH): small L pushes RHPZ up'),dict(ref='R13',text='R13 (13k): sets fc ≈ 20 kHz')],margin=5,caps=dict(pcb='**Board 1 PCB.** Boost power stage and COMP parts.',sch='**Board 1 schematic.** Comp chosen for $f_c\\approx20$ kHz.',d3='**Board 1 3D.**'))
note('Power/Right-half-plane zero',e+[('rhp_zero_boost_u9.gif','**GIF.** RHPZ drops as load rises; crossover is kept several times below it at the heaviest load.')],'assets rhpz_*, rhp_zero_boost_u9; Board 1 pcb/sch/3d')
# 11 schottky OR
tt=np.linspace(0,10,300); va=np.where((tt>3)&(tt<6),0,5.0); vb=np.full_like(tt,4.6)
vout=np.maximum(va,vb)-0.35
ts('schottky_or_carrier.gif','Diode-OR: the higher source wins, minus ~0.35 V Schottky drop (sources illustrative)',tt,[(va,'source A',G.C['a']),(vb,'source B',G.C['d']),(vout,'+5V rail',G.C['c'])],'time (s)','V',ylim=(-0.3,5.6))
e=views('schor','carrier',['D1'],['+5V'],co=[dict(ref='D1',text='D1 (Schottky): ORs a supply into +5V')],margin=8,caps=dict(pcb='**Carrier v3 PCB.** D1 (Schottky) feeds +5V (green) and blocks back-feed into its source.',d3='**Carrier v3 3D.**'))
note('Power/Schottky OR diode',e+[('schottky_or_carrier.gif','**GIF.** Whichever input is higher supplies the rail; a Schottky keeps the loss small.')],'assets schor_*, schottky_or_carrier; Carrier v3 pcb/3d')
finish('b10')
