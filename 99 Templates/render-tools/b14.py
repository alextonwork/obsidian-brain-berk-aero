from batchlib import *
import math, json, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 limiter
G.bars('pyro_limiter_short_current.gif','Board 1 ch1 at 12.6 V: current with the e-match in vs shorted leads',['e-match in','shorted + limiter','shorted, no limiter'],grow([12.6/3.35,12.6/2.35,12.6/0.1],10),['']*9+['2.35 Ω limiter, 1.0 Ω e-match; no-limiter path ~0.1 Ω (est.)'],ylabel='A',fmt='{:.1f}',colors=[G.C['c'],G.C['d'],G.C['b']])
e=views('plim','board1',['R_PYRO1','R_PYRO3','J_PYRO1'],['/B1-4 Pyro/PYRO1_HI'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω CRM2512)'),dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω CRM2512)'),dict(ref='J_PYRO1',text='J_PYRO1 (e-match ch1)')],margin=5,caps=dict(pcb='**Board 1 PCB.** PYRO1_HI (green): the parallel limiter pair feeds J_PYRO1 (DEC-001, 2.35 Ω per channel).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Pyro and launch safety/Pyro current limiting resistor',e+[('pyro_limiter_short_current.gif','**GIF.** $I=V/(R_{lim}+R_{load})$: the resistor sets the fire current and bounds the short-circuit current.')],'assets plim_*, pyro_limiter_short_current; Board 1 pcb/sch/3d')
# 2 range safety codes
G.bars('range_safety_lc1_vs_nar.gif','LC1 timing vs NAR rules (spec/design.yaml)',['countdown: NAR HPR min','countdown: LC1','misfire wait: NAR','lockout: LC1'],grow([5,10,60,60],10),['']*9+['LC1 meets the 5 s countdown and 60 s misfire wait'],ylabel='s',fmt='{:.0f}',colors=[G.C['d'],G.C['c'],G.C['d'],G.C['c']])
e=views('range2','lc1',['J12'],['DIAL_ADC'],co=[dict(ref='J12',text='J12 (COUNTDOWN DIAL): 10-60 s')],margin=6,caps=dict(pcb='**LC1 PCB.** J12 (countdown dial, 10-60 s, DEC-008) and U13 (STM32G071) firmware lockout.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Range safety codes',e+[('range_safety_lc1_vs_nar.gif','**GIF.** Code rules turned into numbers in the LC1 spec (NAR HPR Rule 6, Model Rule 4).')],'assets range_*, range_safety_lc1_vs_nar; LC1 pcb/sch')
# 3 ripple counter
n=np.arange(0,15); f0=1/(2.2*57.6e3*10e-9)
G.bars('ripple_counter_4060.gif','U6 (74HC4060): f_osc = 1/(2.2 Rt Ct) = %.0f Hz; stage Qn period = 2^n / f'%f0,['Q%d'%i for i in range(4,15)],grow([2**i/f0 for i in range(4,15)],10),['']*9+['Q14 rises after 2^13 = 8192 cycles = %.2f s'%(8192/f0)],ylabel='s',fmt='{:.2f}')
e=views('ripple','lc1',['U6','D7'],['OSC_RT','OSC_CT','COUNT_OK'],co=[dict(ref='U6',text='U6 (74HC4060 14-stage counter)'),dict(ref='D7',text='D7 (1N4148W): latches Q14')],margin=5,caps=dict(pcb='**LC1 PCB.** U6 (74HC4060) with its Rt (57.6 kΩ) and Ct (10 nF C0G) oscillator.',sch='**LC1 schematic.** Q14 = COUNT_OK; D7 stops the oscillator once it is high.'))
note('Pyro and launch safety/Ripple counter timer',e+[('ripple_counter_4060.gif','**GIF.** Each stage halves the frequency; a 790 Hz RC oscillator gives ~10.4 s at Q14.')],'assets ripple_*, ripple_counter_4060; LC1 pcb/sch')
# 4 separation
def draw(ax,fr,n):
    k=fr//(n//2)
    for x,l,c in ((1.5,'Static test box\n(measures)',G.C['a']),(5,'Board 1\n(flight, fires)',G.C['b']),(8.5,'LC1\n(ground, fires)',G.C['b'])):
        ax.add_patch(plt.Rectangle((x-1.2,1.8),2.4,1.4,fc='#16233b',ec=c,lw=2)); ax.text(x,2.5,l,ha='center',va='center',fontsize=8,color=G.FG)
    ax.plot([2.7,3.8],[2.5,2.5],color=G.C['d'],lw=2,ls='--'); ax.text(3.25,2.75,'opto U2',ha='center',fontsize=7,color=G.C['d'])
    if k==1: ax.plot([2.7,7.3],[1.6,1.6],color=G.C['c'],lw=2,ls=':'); ax.text(5,1.2,'Ethernet UDP: thrust in, log-only FIRE event out (DEC-007)',ha='center',fontsize=8,color=G.C['c'])
    ax.text(5,3.7,'no shared conductor: sync through an optocoupler, data over Ethernet',ha='center',fontsize=9,color=G.FG)
G.scene('separation_measure_fire.gif','Separation of measurement and firing',draw,n=12,fps=2,xlim=(0,10),ylim=(0.8,4))
e=views('sep','carrier',['U2'],['/B1_GND','GND'],co=[dict(ref='U2',text='U2 (PC817C): SYNC from Board 1 crosses optically')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** U2 (PC817C optocoupler) keeps Board 1 ground (B1_GND) off the box ground.',d3='**Carrier v3 3D.**'))
e+=views('sep','lc1',['J14'],[],co=[dict(ref='J14',text='J14 (ETHERNET module header)')],margin=6,caps=dict(pcb='**LC1 PCB.** J14 to the WIZ850io Ethernet module: LC1 talks to the box over Ethernet only (DEC-007, DEC-014).',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Separation of measurement and firing',e+[('separation_measure_fire.gif','**GIF.** The measuring system cannot fire, and fire current cannot flow in the measurement grounds.')],'assets sep_*, separation_measure_fire; Carrier v3 + LC1')
# 5 shorting plug
tt=np.linspace(0,2,400); emf=2.0*np.sin(2*np.pi*3*tt)*np.exp(-tt)
ts('shorting_plug_induced.gif','Induced EMF on open leads vs a shorting clip (illustrative)',tt,[(emf,'open leads: V across bridgewire',G.C['b']),(emf*0.01,'shorted: ~0 V',G.C['c'])],'time (s)','V',ylim=(-2.2,2.2))
e=views('short','lc1',['J7'],['PAD_P','PAD_N'],co=[dict(ref='J7',text='J7 (PAD LEADS): no shorting on SAFE')],margin=8,caps=dict(pcb='**LC1 PCB.** J7 (PAD LEADS). LC1 has no on-board shorting plug or relay (FND-022, FND-046); a shorting-clip procedure covers handling.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Shorting plug',e+[('shorting_plug_induced.gif','**GIF.** A short across the leads leaves no voltage for RF or static to develop across the bridgewire.')],'assets short_*, shorting_plug_induced; LC1 pcb/sch (shorting clip is procedural)')
# 6 static bleed
tt=np.linspace(0,10,300); C=10e-9
ts('static_bleed_rc.gif','Charge on FIRE+ bleeding through 100 kΩ with 10 nF (τ = 1 ms) vs no bleed',tt,[(1000*np.exp(-tt/1),'100k bleed (V)',G.C['c']),(np.full_like(tt,1000),'no bleed: stays',G.C['b'])],'time (ms)','V (from a 1 kV static event)',ylim=(0,1100))
e=views('bleed','lc1',['R42','R45','R43','R47'],['FIRE_P','FIRE_N'],co=[dict(ref='R42',text='R42 (100k) FIRE_P'),dict(ref='R43',text='R43 (100k) FIRE_N')],margin=5,caps=dict(pcb='**LC1 PCB.** 100 kΩ bleeds on FIRE_P (green) and FIRE_N (magenta): inside the 10k-100k range of SRC-128 13.3.1.6.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Static bleed',e+[('static_bleed_rc.gif','**GIF.** $\\tau=RC$: the bleed drains static in milliseconds while drawing only µA in normal use.')],'assets bleed_*, static_bleed_rc; LC1 pcb/sch')
# 7 TVS
V=np.linspace(0,20,400); I=np.where(V<11,1e-6*np.exp(V-10),1e-6*np.exp(1)+ (V-11)**2*2)
sw('tvs_iv_smbj10ca.gif','D3 (SMBJ10CA): 10 V standoff, ~17 V clamp (shape illustrative)',V,[(np.minimum(I,40),'I (A)',G.C['b'])],'V across TVS','A',marks=[(10,'standoff 10 V'),(17,'clamp 17 V')],readout=lambda i:'%.1f V -> %.3g A'%(V[i],min(I[i],40)))
e=views('tvs','lc1',['D3'],['PAD_P','PAD_N'],co=[dict(ref='D3',text='D3 (SMBJ10CA bidirectional TVS)')],margin=6,caps=dict(pcb='**LC1 PCB.** D3 (SMBJ10CA) across PAD_P/PAD_N at J7: lead surges and ESD get clamped before reaching the FETs.',sch='**LC1 schematic.**'))
e+=views('tvs','board1',['D1'],['/B1-4 Pyro/PYRO_BATT_RAW_12V'],co=[dict(ref='D1',text='D1 (SMAJ14A, 14 V standoff)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** D1 (SMAJ14A) on PYRO_BATT_RAW_12V.',d3='**Board 1 3D.**'))
note('Pyro and launch safety/TVS diode',e+[('tvs_iv_smbj10ca.gif','**GIF.** Leakage only below standoff; above breakdown current rises steeply and the voltage is held near the clamp.')],'assets tvs_*, tvs_iv_smbj10ca; LC1 + Board 1')
# 8 window comparator
tt=np.linspace(0,3,300); tau=220e-9*9.76e6; vc=3.3*(1-np.exp(-tt/tau))
ts('comparator_not_expired.gif','U8 (TLV7031): NOT_EXPIRED = (CW < VREF_HALF), flips at %.2f s'%(tau*math.log(2)),tt,[(vc,'CW (IN-)',G.C['a']),(np.full_like(tt,1.65),'VREF_HALF (IN+)',G.C['d']),(np.where(vc<1.65,3.3,0),'NOT_EXPIRED',G.C['c'])],'time after USED (s)','V',ylim=(-0.2,3.6))
e=views('wcomp','lc1',['U8'],['CW','VREF_HALF','NOT_EXPIRED'],co=[dict(ref='U8',text='U8 (TLV7031 comparator)')],margin=6,caps=dict(pcb='**LC1 PCB.** U8 (TLV7031) with CW (green), VREF_HALF and NOT_EXPIRED.',sch='**LC1 schematic.** IN+ = ARM/2, IN− = CW.'))
note('Pyro and launch safety/Window comparator',e+[('comparator_not_expired.gif','**GIF.** The comparator turns a slow RC ramp into a clean logic edge; offset (≤6 mV) shifts the time only slightly.')],'assets wcomp_*, comparator_not_expired; LC1 pcb/sch')
# 9 window watchdog
kick=np.linspace(0,100,300)
sw('window_watchdog_tps3430.gif','U11 (TPS3430, CWD 330 pF): kicks must land between 11.0 ms and 72.9 ms',kick,[(np.where((kick>11)&(kick<72.9),1,0),'WDOG_OK',G.C['c'])],'kick interval (ms)','',bands=[(0,11,'too early',G.C['b']),(11,72.9,'OK',G.C['c']),(72.9,100,'too late',G.C['b'])],marks=[(50,'firmware kick 50 ms')],readout=lambda i:'%.0f ms -> %s'%(kick[i],'OK' if 11<kick[i]<72.9 else 'reset + WDOG_OK low'),ylim=(-0.2,1.3))
e=views('wdog','lc1',['U11','C33','D12'],['WDOG_OK','KICK','WD_CWD'],co=[dict(ref='U11',text='U11 (TPS3430 window watchdog)'),dict(ref='C33',text='C33 (330 pF): window timing'),dict(ref='D12',text='D12 (BAT54W) to NRST')],margin=5,caps=dict(pcb='**LC1 PCB.** U11 (TPS3430): WDOG_OK feeds both AND gates and resets U13 via D12.',sch='**LC1 schematic.** "BLOCK: watchdog".'))
note('Pyro and launch safety/Window watchdog',e+[('window_watchdog_tps3430.gif','**GIF.** A crashed loop that kicks too fast is caught as well as one that stops; both drop HS_EN and LS_GATE.')],'assets wdog_*, window_watchdog_tps3430; LC1 pcb/sch')
# 10 igniter
I=np.linspace(0.3,5,100); t15=0.015/(I**2*1.0)*1e3
sw('igniter_energy_time.gif','Time to deliver 15 mJ into a 1.0 Ω bridgewire (adiabatic, assumed values)',I,[(t15,'t (ms)',G.C['a'])],'current (A)','ms',logy=True,marks=[(0.1,''),(2.0,'all-fire budget 2 A'),(3.76,'Board 1 ~3.8 A')],readout=lambda i:'%.2f A -> %.1f ms'%(I[i],t15[i]))
e=views('ign','board1',['J_PYRO1','J_PYRO2'],['/B1-4 Pyro/PYRO1_HI','/B1-4 Pyro/PYRO2_HI'],co=[dict(ref='J_PYRO1',text='J_PYRO1 (e-match ch1, 1.0 Ω)'),dict(ref='J_PYRO2',text='J_PYRO2 (e-match ch2, 1.0 Ω)')],margin=5,caps=dict(pcb='**Board 1 PCB.** The two e-match terminals J_PYRO1/J_PYRO2 (1.0 Ω assumed in the schematic value).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Pyro and launch safety/igniter',e+[('igniter_energy_time.gif','**GIF.** $E=I^2Rt$: at 3.8 A the assumed 15 mJ arrives in ~1 ms; below no-fire, heat leaks away faster than it builds.')],'assets ign_*, igniter_energy_time; Board 1 pcb/sch/3d')
finish('b14')
