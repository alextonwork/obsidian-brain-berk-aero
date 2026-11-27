from batchlib import *
import math, json, rtlib
d1=db('board1'); dl=db('lc1')
sw=G.sweep; ts=G.timeseries
MC=json.load(open('/home/claude/berk-launch-controller/analysis/mc_timers.json'))
RES=json.load(open('/home/claude/berk-launch-controller/analysis/model/results.json'))
# 1 all-fire / no-fire
G.bars('allfire_nofire_currents.gif','Initiator currents (LC1 spec, assumed values) vs what LC1 drives',['continuity test','no-fire (0.10 A)','all-fire budget (2.0 A)','LC1 eFuse limit'],grow([0.0015,0.10,2.0,4.81],10),['']*9+['test current is ~70× below no-fire; fire current is ~2.4× the all-fire budget'],ylabel='A',fmt='{:.4g}',colors=[G.C['c'],G.C['d'],G.C['b'],G.C['a']])
e=views('allfire','lc1',['J7','D3'],['PAD_P','PAD_N'],co=[dict(ref='J7',text='J7 (PAD LEADS): igniter connects here'),dict(ref='D3',text='D3 (SMBJ10CA TVS) across the pad')],margin=6,caps=dict(pcb='**LC1 PCB.** PAD_P/PAD_N (green/magenta) to J7 (PAD LEADS), where the igniter sees either ~1.5 mA (test) or ~4.8 A (fire).',sch='**LC1 schematic.** Pad output with D3 (SMBJ10CA).'))
note('Pyro and launch safety/All-fire and no-fire current',e+[('allfire_nofire_currents.gif','**GIF.** Test current must sit far below no-fire; fire current far above all-fire. Spec values are hobby-source assumptions (spec/design.yaml).')],'assets allfire_*, allfire_nofire_currents; LC1 pcb/sch')
# 2 arming plug
def draw(ax,fr,n):
    k=fr//(n//2)
    ax.text(1,3,'3S pyro pack\nPYRO_BATT_RAW_12V',fontsize=8,color=G.FG,va='center')
    ax.add_patch(plt.Rectangle((4,2.6),1.6,.8,fc='#16233b',ec=G.FG)); ax.text(4.8,3.6,'J_PYRO_ARM1',ha='center',fontsize=8,color=G.FG)
    if k==1: ax.add_patch(plt.Rectangle((4.2,2.75),1.2,.5,fc=G.C['d'])); ax.text(4.8,2.2,'plug inserted',ha='center',fontsize=8,color=G.C['d'])
    ax.plot([2.9,4],[3,3],color=G.C['b'],lw=3); ax.plot([5.6,8],[3,3],color=G.C['b'] if k==1 else '#444',lw=3)
    ax.text(8.1,3,'PYRO_ARMED_12V\n-> R_PYRO, e-match',fontsize=8,color=G.C['b'] if k==1 else '#777',va='center')
    ax.text(5,1.2,'no plug: pyro rail physically dead' if k==0 else 'plug in: rail live, FETs still decide',ha='center',fontsize=9,color=G.FG)
G.scene('arming_plug_board1.gif','Board 1 arming plug: a physical break in the pyro supply',draw,n=12,fps=2,xlim=(0,10),ylim=(0.8,4))
e=views('armplug','board1',['J_PYRO_ARM1','J_PYRO_BATT1'],['/B1-4 Pyro/PYRO_ARMED_12V','/B1-4 Pyro/PYRO_BATT_RAW_12V'],co=[dict(ref='J_PYRO_ARM1',text='J_PYRO_ARM1 (XT30 arm plug pads)'),dict(ref='J_PYRO_BATT1',text='J_PYRO_BATT1 (XT30, 3S HV pyro pack)')],margin=6,caps=dict(pcb='**Board 1 PCB.** PYRO_BATT_RAW_12V (magenta) only reaches PYRO_ARMED_12V (green) through the plug on J_PYRO_ARM1.',sch='**Board 1 schematic.**',d3='**Board 1 3D.** "ARM PLUG" silk by the pads.'))
note('Pyro and launch safety/Arming plug',e+[('arming_plug_board1.gif','**GIF.** The plug is a mechanical interlock that firmware cannot override.')],'assets armplug_*, arming_plug_board1; Board 1 pcb/sch/3d')
# 3 charger interlock
tt=np.linspace(0,10,300); vbus=np.where((tt>4)&(tt<7),5,0); arm=np.where(vbus>0,0,3.3)
ts('charger_interlock_lc1.gif','LC1: USB VBUS present -> Q3 pulls ARM_EN low -> ARM rail off',tt,[(vbus,'VBUS (V)',G.C['d']),(arm,'ARM rail (V)',G.C['c'])],'time (s)','V',ylim=(-0.3,5.6))
e=views('chgint','lc1',['Q3','U4'],['ARM_EN','VBUS_G'],co=[dict(ref='Q3',text='Q3 (2N7002): gate from VBUS'),dict(ref='U4',text='U4 (TPS70933 ARM LDO): EN')],margin=6,caps=dict(pcb='**LC1 PCB.** Q3 (2N7002) pulls ARM_EN (green) low whenever VBUS_G is high.',sch='**LC1 schematic.** ARM LDO enable with the charger interlock (spec D48).'))
note('Pyro and launch safety/Charger interlock',e+[('charger_interlock_lc1.gif','**GIF.** No ARM rail while charging, so the sequencer and fire switches cannot work with USB plugged in.')],'assets chgint_*, charger_interlock_lc1; LC1 pcb/sch')
# 4 continuity
R=np.linspace(0,5,200); I=(3.3-0.3)/(2000+R)*1e3
sw('continuity_classes_lc1.gif','LC1 continuity: ~1.5 mA test current, class by loop resistance',R,[(I,'test current (mA)',G.C['a'])],'loop resistance (Ω)','mA',bands=[(0,0.6,'short',G.C['b']),(0.6,2.6,'PRESENT',G.C['c']),(2.6,5,'high R',G.C['d'])],readout=lambda i:'%.2f Ω -> %s'%(R[i],'INDETERMINATE (short)' if R[i]<0.6 else ('PRESENT' if R[i]<=2.6 else 'INDETERMINATE (high R)')),ylim=(1.49,1.51))
e=views('cont','lc1',['U12','D6'],['INA_INP','INA_INN','SENSE_SRC'],co=[dict(ref='U12',text='U12 (INA333, gain 100)'),dict(ref='D6',text='D6 (BAT54W): source diode to FIRE+')],margin=6,caps=dict(pcb='**LC1 PCB.** Continuity source through D6 (BAT54W) and the U12 (INA333) differential reading of the loop.',sch='**LC1 schematic.** Sense source on ARM, measurement on MAIN.'))
note('Pyro and launch safety/Continuity sense',e+[('continuity_classes_lc1.gif','**GIF.** $R=V_{diff}/I$ with I measured; PRESENT needs 0.6-2.6 Ω and 10 agreeing reads.')],'assets cont_*, continuity_classes_lc1; LC1 pcb/sch')
# 5 cut set
cs=RES['cut_sets']['by_order']
G.bars('cut_sets_lc1_model.gif','LC1 formal model: minimal cut sets for unintended launch',['order 1','order 2','order 3'],grow([len(cs['1']),len(cs['2']),len(cs['3'])],10),['']*9+['order 2: e.g. HS_SHORT + LS_SHORT; 4 of 8 need an adversarial MCU'],ylabel='cut sets',fmt='{:.0f}')
e=views('cutset','lc1',['U9','U10'],['HS_EN_G','LS_GATE'],co=[dict(ref='U9',text='U9 (SN74LV21A): HS_EN AND gate'),dict(ref='U10',text='U10 (SN74LV21A): LS_GATE AND gate')],margin=6,caps=dict(pcb='**LC1 PCB.** Two separate AND-gate packages, U9 and U10 (SN74LV21A), so one package fault cannot enable both switches.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Cut set',e+[('cut_sets_lc1_model.gif','**GIF.** From analysis/model/results.json: no single fault causes a launch; 8 pairs and 10 triples can.')],'assets cutset_*, cut_sets_lc1_model; LC1 pcb/sch')
# 6 dead bus
def draw(ax,fr,n):
    k=fr//(n//3)
    xs=[0.5,2.5,4.5,6.5,8.5]; lb=['FUSED','J5 KEY (NO)','KEY_SENSE','J6 ABORT (NC)','VINT -> U5 eFuse']
    key=k>=1; ab=k<2
    live=[True,key,key,key and ab,key and ab]
    for i,(x,l) in enumerate(zip(xs,lb)):
        ax.add_patch(plt.Rectangle((x-.7,2),1.4,.7,fc=G.C['b'] if live[i] else '#333',ec=G.FG)); ax.text(x,1.6,l,ha='center',fontsize=7.5,color=G.FG)
    ax.text(5,3.4,['key SAFE: everything after the key is dead','key ARM, ABORT released: VINT live','ABORT pressed: bus dead again'][k],ha='center',fontsize=9,color=G.FG)
G.scene('dead_bus_fire_path.gif','LC1 dead bus: fire supply only exists through key AND abort contacts',draw,n=15,fps=2,xlim=(-0.5,9.8),ylim=(1,3.8))
e=views('deadbus','lc1',['J5','J6'],['KEY_SENSE','VINT'],co=[dict(ref='J5',text='J5 (KEY NO)'),dict(ref='J6',text='J6 (ABORT NC)')],margin=6,caps=dict(pcb='**LC1 PCB.** KEY_SENSE (green, one 1.5 mm track, DEC-025) joins J5 (KEY NO) to J6 (ABORT NC); VINT (magenta) feeds the eFuse and ARM LDO.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Dead bus fire path',e+[('dead_bus_fire_path.gif','**GIF.** Contacts carry the fire current itself, so no logic can energise the bus with the key out.')],'assets deadbus_*, dead_bus_fire_path; LC1 pcb/sch')
# 7 dead-man
tt=np.linspace(0,16,400); press=np.where((tt>1)&(tt<15),1,0)
hold=np.where((tt>1)&(tt<4),1,0); cd=np.where((tt>=4)&(tt<14),1,0); fire=np.where((tt>=14)&(tt<15),1,0)
ts('deadman_launch_timeline.gif','LC1 LAUNCH hold: 3 s HOLD, 10 s COUNTDOWN, 1 s FIRE; release = abort',tt,[(press*0.8+3.3,'LAUNCH pressed',G.C['d']),(hold*0.8+2.2,'HOLD',G.C['a']),(cd*0.8+1.1,'COUNTDOWN',G.C['c']),(fire*0.8,'FIRE',G.C['b'])],'time from press (s)','',ylim=(-0.3,4.4))
e=views('deadman','lc1',['J8'],['PRESS_RAW','REL_RAW'],co=[dict(ref='J8',text='J8 (LAUNCH BTN): two contacts, PRESSED/RELEASED')],margin=8,caps=dict(pcb='**LC1 PCB.** J8 (LAUNCH BTN) brings both SPDT contacts (PRESS_RAW, REL_RAW) and a second contact for cross-checking.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Dead-man LAUNCH button',e+[('deadman_launch_timeline.gif','**GIF.** Fire command at 13 s of continuous press; releasing at any time before aborts.')],'assets deadman_*, deadman_launch_timeline; LC1 pcb/sch')
# 8 dummy load
V=np.linspace(10,13,100)
sw('dummy_load_pulse_power.gif','Board 1 limiter per channel: 2 × 4.7 Ω in parallel; watts per resistor',V,[(V**2/4.7,'per 4.7 Ω part (W)',G.C['c']),(V**2/2.2,'old single 2.2 Ω (W)',G.C['b'])],'pyro rail (V)','W',readout=lambda i:'%.1f V: %.1f W each (pair) vs %.1f W (single)'%(V[i],V[i]**2/4.7,V[i]**2/2.2))
e=views('dummy','board1',['R_PYRO1','R_PYRO3'],['/B1-4 Pyro/PYRO1_HI'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω 2512)'),dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω 2512): parallel with R_PYRO1')],margin=5,caps=dict(pcb='**Board 1 PCB.** Silk: "PYRO: DUMMY LOAD ONLY UNTIL REVIEWED"; the channel is bench-tested with a dummy resistor instead of an e-match.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Pyro and launch safety/Dummy load',e+[('dummy_load_pulse_power.gif','**GIF.** A dummy load proves the channel without an energetic device; the board stays dummy-only until the pyro review (FND-016).')],'assets dummy_*, dummy_load_pulse_power; Board 1 pcb/sch/3d')
# 9 FMEA
s=RES['single_fault_properties_adversarial_mcu']
cat={'no property broken':0,'only firmware cross-check (F)':0,'hardware property hit':0}
for k,v in s.items():
    f=v['first_violation_depth_ticks']
    if not f: cat['no property broken']+=1
    elif set(f)<= {'F'}: cat['only firmware cross-check (F)']+=1
    else: cat['hardware property hit']+=1
G.bars('fmea_single_faults_lc1.gif','LC1: %d single faults checked in the model (adversarial MCU)'%len(s),list(cat),grow(list(cat.values()),10),['']*9+['each still needs a second fault for launch (no order-1 cut set)'],ylabel='faults',fmt='{:.0f}')
e=views('fmea','lc1',['U11','U13'],['WDOG_OK','KICK'],co=[dict(ref='U11',text='U11 (TPS3430 window watchdog)'),dict(ref='U13',text='U13 (STM32G071 MCU)')],margin=6,caps=dict(pcb='**LC1 PCB.** Detection parts listed in the FMEA: U11 (TPS3430) watches U13 (STM32G071) through KICK/WDOG_OK.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/FMEA',e+[('fmea_single_faults_lc1.gif','**GIF.** Failure modes from the spec scope, grouped by what the formal model says each one breaks.')],'assets fmea_*, fmea_single_faults_lc1; LC1 pcb/sch')
# 10 fire window
tt=np.linspace(0,4,400); tau=220e-9*9.76e6; vc=3.3*(1-np.exp(-tt/tau))
ts('fire_window_rc_lc1.gif','Fire window: C28 220 nF via R59 9.76 MΩ crosses ARM/2 at %.2f s'%(tau*math.log(2)),tt,[(vc,'CW (V)',G.C['a']),(np.full_like(tt,1.65),'VREF_HALF',G.C['d']),(np.where(vc<1.65,3.3,0)*0.9,'NOT_EXPIRED (scaled)',G.C['c'])],'time after USED sets (s)','V',ylim=(-0.2,3.6))
e=views('window','lc1',['C28','R59','U8','D10'],['CW','NOT_EXPIRED'],co=[dict(ref='C28',text='C28 (220 nF C0G)'),dict(ref='R59',text='R59 (9.76 MΩ)'),dict(ref='U8',text='U8 (TLV7031 comparator)'),dict(ref='D10',text='D10 (BAS116 low-leak discharge)')],margin=5,caps=dict(pcb='**LC1 PCB.** CW copper (green) kept short beside U8 (TLV7031), ~13-17 mm after DEC-028, to limit leakage.',sch='**LC1 schematic.** RC one-shot: window 1.49 s nominal, 1.37-1.73 s worst case (DEC-018).'))
note('Pyro and launch safety/Fire window one-shot',e+[('fire_window_rc_lc1.gif','**GIF.** $t=RC\\ln2$; leakage on CW would lengthen the window, the unsafe direction (DEC-028).')],'assets window_*, fire_window_rc_lc1; LC1 pcb/sch')
finish('b12')
