from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1')
sw=G.sweep; ts=G.timeseries
I221=lambda w,dt,t_mil=1.378,k=0.048:k*dt**0.44*(w/0.0254*t_mil)**0.725
# 1 soft start
tt=np.linspace(0,10,300)
ts('soft_start_ramp.gif','Soft start: bigger C_SS = slower ramp, smaller inrush (relative, illustrative)',tt,[(5.02*np.minimum(1,tt/2),'C_SS small',G.C['b']),(5.02*np.minimum(1,tt/4.7),'C_SS 47 nF (C14)',G.C['a']),(5.02*np.minimum(1,tt/9),'C_SS large',G.C['c'])],'time (ms)','5V_SYS (V)',ylim=(0,5.6))
e=views('ss','board1',['C14','U9'],['/B1-1 Power/BOOST_SS'],co=[dict(ref='C14',text='C14 (47 nF X7R): BOOST_SS'),dict(ref='U9',text='U9 (TPS61088)')],margin=4,caps=dict(pcb='**Board 1 PCB.** C14 (47 nF) on the soft-start pin of U9 (TPS61088).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Soft start',e+[('soft_start_ramp.gif','**GIF.** The SS cap charges from a small current, so the reference and the output ramp up slowly.')],'assets ss_*, soft_start_ramp; Board 1 pcb/sch/3d')
# 2 switch node
tt=np.linspace(0,3.4,800); T=1/0.6; ph=(tt%T)/T; D=0.26
v=np.where(ph<D,0,5.02+0.35); ring=np.where(ph>=D,1.5*np.exp(-(ph-D)*T*60)*np.sin(2*np.pi*(ph-D)*T*250),0); v=v+ring
ts('switch_node_boost.gif','U9 BOOST_SW node: 0 V / ~5.4 V square wave (ringing illustrative)',tt,[(v,'SW node (V)',G.C['b'])],'time (µs)','V',ylim=(-1,7.5))
e=views('swnode','board1',['U9','L_BOOST1'],['/B1-1 Power/BOOST_SW'],co=[dict(ref='U9',text='U9 (TPS61088): SW pins'),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH)')],margin=4,caps=dict(pcb='**Board 1 PCB.** BOOST_SW (green) kept short: a big, fast-switching copper area is an antenna.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Switch node',e+[('switch_node_boost.gif','**GIF.** Large $dV/dt$ on the SW node couples noise capacitively, so its copper area stays small.')],'assets swnode_*, switch_node_boost; Board 1 pcb/sch/3d')
# 3 fsw
fs=np.linspace(200e3,2e6,100); D=1-3.7/5.02; dI=3.7*D/(fs*1e-6)
sw('switching_freq_ripple_u9.gif','U9 inductor ripple vs fsw (3.7 → 5.02 V, L 1 µH); R12 270k sets ~600 kHz',fs/1e3,[(dI,'ΔI (A p-p)',G.C['a'])],'fsw (kHz)','A',marks=[(600,'R12 270k')],readout=lambda i:'%.0f kHz -> ΔI %.2f A'%(fs[i]/1e3,dI[i]))
e=views('fsw','board1',['R12','U9'],['/B1-1 Power/BOOST_FSW'],co=[dict(ref='R12',text='R12 (270k 1%): fsw ~600 kHz'),dict(ref='U9',text='U9 (TPS61088)')],margin=4,caps=dict(pcb='**Board 1 PCB.** R12 (270 kΩ) on BOOST_FSW sets the boost frequency.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Switching frequency',e+[('switching_freq_ripple_u9.gif','**GIF.** $\\Delta I=V_{in}D/(f_{sw}L)$: higher frequency, less ripple, more switching loss.')],'assets fsw_*, switching_freq_ripple_u9; Board 1 pcb/sch/3d')
# 4 Teensy VIN VUSB
def draw(ax,fr,n):
    k=fr//(n//2)
    ax.add_patch(plt.Rectangle((3.5,1),3,2.5,fc='#16233b',ec=G.FG)); ax.text(5,3.8,'A1 (Teensy 4.1)',ha='center',fontsize=9,color=G.FG)
    ax.text(2,3,'5V_SYS',fontsize=8,color=G.C['a']); ax.annotate('',xy=(3.6,2.8),xytext=(2.4,2.9),arrowprops=dict(arrowstyle='->',color=G.C['a']))
    ax.text(7.2,1.3,'laptop USB',fontsize=8,color=G.C['d']); ax.annotate('',xy=(6.4,1.5),xytext=(7.2,1.5),arrowprops=dict(arrowstyle='->',color=G.C['d']))
    ax.plot([4.2,5.8],[2.2,2.2],color=G.C['b'] if k==0 else '#555',lw=4); ax.text(5,1.8,'VIN-VUSB pad '+('joined' if k==0 else 'cut'),ha='center',fontsize=8,color=G.FG)
    ax.text(5,0.4,'joined: two 5 V supplies fight (back-feed)' if k==0 else 'cut: VIN from 5V_SYS only, USB stays separate',ha='center',fontsize=9,color=G.C['b'] if k==0 else G.C['c'])
G.scene('teensy_vin_vusb.gif','Teensy VIN-VUSB pad (FND-030)',draw,n=12,fps=2,xlim=(0,10),ylim=(0,4.2))
e=views('vusb','board1',['A1'],['5V_SYS'],co=[dict(ref='A1',text='A1 (Teensy 4.1): VIN from 5V_SYS')],margin=3,caps=dict(pcb='**Board 1 PCB.** A1 (Teensy 4.1) VIN pin on 5V_SYS (green).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Power/Teensy VIN VUSB pad',e+[('teensy_vin_vusb.gif','**GIF.** FND-030: do not plug the Teensy USB while 5V_SYS is powered unless the VUSB-VIN pad is cut.')],'assets vusb_*, teensy_vin_vusb; Board 1 pcb/sch/3d')
# 5 thermal resistance
def draw(ax,fr,n):
    k=fr/(n-1); P=1.0*k*2
    segs=[('junction',0),('case',P*5),('board',P*5+P*15),('air',P*41.7)]
    for i,(nm,_) in enumerate(segs): ax.add_patch(plt.Circle((1.5+i*2.5,2),.45,fc=G.C['a'])); ax.text(1.5+i*2.5,1.2,nm,ha='center',fontsize=8,color=G.FG)
    for i,(r) in enumerate([5,15,21.7]): ax.add_patch(plt.Rectangle((2.2+i*2.5,1.85),1.1,.3,fc='none',ec=G.FG)); ax.text(2.75+i*2.5,2.4,'%g °C/W'%r,ha='center',fontsize=7.5,color=G.FG)
    ax.text(5,3.5,'P = %.1f W -> Tj = 25 + %.1f × 41.7 = %.0f °C'%(P,P,25+P*41.7),ha='center',fontsize=9,color='y')
G.scene('thermal_resistance_chain.gif','Thermal resistance adds in series like resistors (split illustrative, total 41.7 °C/W)',draw,n=16,fps=4,xlim=(0,10),ylim=(0.8,4))
e=views('rth','lc1',['U5'],[],co=[dict(ref='U5',text='U5 (TPS26636): pad via array to inner copper')],margin=5,caps=dict(pcb='**LC1 PCB.** U5 (TPS26636 eFuse) thermal pad uses the footprint via array (DEC-002).',sch='**LC1 schematic.**'))
note('Power/Thermal resistance',e+[('thermal_resistance_chain.gif','**GIF.** $T_j=T_a+P\\,\\theta_{JA}$; 41.7 °C/W is the paper-design eFuse value on an EVM-style board.')],'assets rth_*, thermal_resistance_chain; LC1 pcb/sch')
# 6 TSD
tt=np.linspace(0,30,400); Tj=np.zeros_like(tt); on=np.zeros_like(tt); T=25; s=1
for i,t in enumerate(tt):
    if s and T>=154: s=0
    if not s and T<=134: s=1
    T+= (s*3.5*41.7+25-T)*0.06; Tj[i]=T; on[i]=s
ts('thermal_shutdown_cycle.gif','Thermal shutdown: off at 154 °C, back on after cooling (hysteresis 20 °C assumed)',tt,[(Tj,'Tj (°C)',G.C['b']),(on*40,'output on (×40)',G.C['c'])],'time (s, scale illustrative)','°C',ylim=(0,190))
e=views('tsd','lc1',['U5','Q4','Q5'],['FIRE_P'],co=[dict(ref='U5',text='U5 (TPS26636 eFuse)'),dict(ref='Q4',text='Q4 (AO3400A low-side fire)')],margin=6,caps=dict(pcb='**LC1 PCB.** U5 (TPS26636) protects the FIRE_P path (green); its thermal shutdown is a last-line limit.',sch='**LC1 schematic.**'))
note('Power/Thermal shutdown',e+[('thermal_shutdown_cycle.gif','**GIF.** A die that keeps overheating cycles off and on; LC1 sets latch-off (MODE open, DEC-002) for faults.')],'assets tsd_*, thermal_shutdown_cycle; LC1 pcb/sch')
# 7 thermal vias
N=np.arange(1,13); Rv=100/N
G.bars('thermal_vias_parallel.gif','Thermal vias in parallel: ~100 °C/W each (0.3 mm, 1.6 mm board, estimate)',[str(n) for n in N],grow(list(Rv),10),['']*9+['many small vias under a pad act in parallel'],ylabel='°C/W',fmt='{:.0f}')
e=views('thvia','lc1',['U5'],[],co=[dict(ref='U5',text='U5 (TPS26636): thermal-pad vias')],margin=4,caps=dict(pcb='**LC1 PCB.** Via array under the U5 (TPS26636) exposed pad.',sch='**LC1 schematic.**'))
e+=views('thvia','board1',['U9'],['GND'],co=[dict(ref='U9',text='U9 (TPS61088): GND vias next to the PGND pads')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** GND vias around U9 (TPS61088) carry heat into the In1 plane.',d3='**Board 1 3D.**'))
note('Power/Thermal vias',e+[('thermal_vias_parallel.gif','**GIF.** $\\theta_{total}\\approx\\theta_{via}/N$ (via estimate from $\\theta=L/(kA)$ of the copper barrel).')],'assets thvia_*, thermal_vias_parallel; LC1 + Board 1 pcb')
# 8 trace capacity
w=np.linspace(0.2,2.5,100)
sw('trace_current_lc1_fire.gif','LC1 fire path at 5.15 A worst case: IPC-2221 outer 1 oz, ΔT 10 °C',w,[(I221(w,10),'allowed I (A)',G.C['a']),(np.full_like(w,5.15),'5.15 A (ILIM + 7 %)',G.C['b'])],'track width (mm)','A',marks=[(0.8,'FIRE class 0.8 mm'),(1.5,'KEY_SENSE 1.5 mm')],readout=lambda i:'%.2f mm -> %.2f A'%(w[i],I221(w[i],10)))
e=views('tcap','lc1',['F1'],['FUSED','BAT_P'],co=[dict(ref='F1',text='F1 (8 A): FUSED leaves on wide copper')],margin=8,caps=dict(pcb='**LC1 PCB.** FUSED (green) and BAT_P (magenta) carry the fire current; trace_check rates them for 5.15 A, 1.8 s.',sch='**LC1 schematic.**'))
note('Power/Trace current capacity',e+[('trace_current_lc1_fire.gif','**GIF.** For a steady 10 °C rise 0.8 mm carries ~2 A; the fire pulse is short (1.8 s), which is why trace_check also does a pulse/fusing estimate.')],'assets tcap_*, trace_current_lc1_fire; LC1 pcb/sch')
# 9 UVLO
Rt=np.linspace(250e3,450e3,100); Vth=1.2*(1+Rt/100e3)
sw('uvlo_divider_lc1.gif','U5 (TPS26636) UVLO: V_on ≈ V_ref (1 + R25 / R26), R26 = 100k (V_ref ≈ 1.2 V)',Rt/1e3,[(Vth,'turn-on V',G.C['a'])],'R25 (kΩ)','V',marks=[(360,'R25 360k -> ~5.5 V')],readout=lambda i:'R25 %.0fk -> %.2f V'%(Rt[i]/1e3,Vth[i]))
e=views('uvlo','lc1',['R25','R26','U5'],['EF_UVLO'],co=[dict(ref='R25',text='R25 (360k)'),dict(ref='R26',text='R26 (100k)'),dict(ref='U5',text='U5 (TPS26636 eFuse)')],margin=4,caps=dict(pcb='**LC1 PCB.** EF_UVLO (green) divider R25/R26 keeps U5 off below ~5.5 V.',sch='**LC1 schematic.**'))
note('Power/Under-voltage lockout',e+[('uvlo_divider_lc1.gif','**GIF.** Below the UVLO point the eFuse stays off, so a flat 2S pack (cutoff 6.0 V) cannot half-fire.')],'assets uvlo_*, uvlo_divider_lc1; LC1 pcb/sch')
# 10 vias per amp
d=np.linspace(0.2,0.6,100); Iv=I221(np.pi*d,10,t_mil=0.98)
sw('via_current_estimate.gif','Via current estimate: barrel as a π·d wide, 25 µm thick conductor (IPC-2221, ΔT 10 °C)',d,[(Iv,'A per via',G.C['a'])],'drill (mm)','A',marks=[(0.3,'0.3 mm'),(0.5,'LC1 FIRE 0.5 mm')],readout=lambda i:'%.2f mm drill -> %.1f A; 5.15 A needs %d vias'%(d[i],Iv[i],math.ceil(5.15/Iv[i])))
e=views('vpa','lc1',['Q4','Q5'],['FIRE_P'],co=[dict(ref='Q4',text='Q4 (AO3400A low-side fire)'),dict(ref='Q5',text='Q5 (AO3400A low-side fire)')],margin=6,caps=dict(pcb='**LC1 PCB.** FIRE netclass vias are 1.0 / 0.5 mm (DEC-012); several in parallel at each layer change.',sch='**LC1 schematic.**'))
note('Power/Vias per amp',e+[('via_current_estimate.gif','**GIF.** Rough sizing: count vias so each carries ≤ its estimate, then add margin.')],'assets vpa_*, via_current_estimate; LC1 pcb/sch')
# 11 eFuse
tt=np.linspace(0,10,400); Id=np.where(tt<3,3.0,np.where(tt<4,9.0,0))
Ie=np.where(tt<3,3.0,np.where(tt<3.6,4.81,0))
ts('efuse_limit_latch.gif','LC1 U5 (TPS26636): short at t = 3 ms, limits at 4.81 A, then latches off (timing illustrative)',tt,[(Id,'current without eFuse',G.C['b']),(Ie,'current with eFuse',G.C['c'])],'time (ms)','A',ylim=(-0.3,10))
e=views('efuse','lc1',['U5','R27','R28'],['FIRE_P','EF_ILIM','EF_IMON'],co=[dict(ref='U5',text='U5 (TPS26636 eFuse)'),dict(ref='R27',text='R27 (3.74k): ILIM'),dict(ref='R28',text='R28 (10k): IMON')],margin=5,caps=dict(pcb='**LC1 PCB.** U5 (TPS26636) on the fire path, with R27 (ILIM) and R28 (IMON current monitor).',sch='**LC1 schematic.** SHDN driven by HS_EN; MODE open → latch-off (DEC-002).'))
note('Power/eFuse',e+[('efuse_limit_latch.gif','**GIF.** The eFuse clamps current at $I_{LIM}$ instead of letting a short pull the pack down, then latches off.')],'assets efuse_*, efuse_limit_latch; LC1 pcb/sch')
finish('b11')
