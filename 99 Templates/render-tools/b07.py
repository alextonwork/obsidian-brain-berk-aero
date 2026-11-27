from batchlib import *
import math, rtlib, collections
d1=db('board1')
P=lambda n:'/B1-3 GPS and radio/'+n
sw=G.sweep
Ell=__import__('matplotlib.patches').patches
# 1 teardrop
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Circle((3,2.5),.6,fc=G.C['b'])); ax.add_patch(plt.Circle((3,2.5),.3,fc='#0b1220'))
    ax.plot([3,9.5],[2.5,2.5],color=G.C['b'],lw=6)
    if k>.4: ax.add_patch(plt.Polygon([(3,2.5+.6*min(1,(k-.4)*3)),(3+2.2*min(1,(k-.4)*3),2.5),(3,2.5-.6*min(1,(k-.4)*3))],fc=G.C['b']))
    ax.text(5.5,4,'plain track-to-via joint: stress and drill breakout concentrate here' if k<=.4 else 'teardrop: wider neck, survives drill wander and flex',ha='center',fontsize=8.5,color=G.FG)
G.scene('teardrop_joint.gif','Teardrop at a via',draw,n=16,fps=4,xlim=(0,10),ylim=(0.8,4.5))
e=views('tear','board1',['U9','C17'],['5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088): teardrops on power vias')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** Teardrops added by script as KiCad teardrop zones (DEC-005, fixing FND-010); GND and GPS_RF_IN were skipped.',d3='**Board 1 3D.**'))
note('PCB Layout/Teardrop',e+[('teardrop_joint.gif','**GIF.** A teardrop widens the track where it meets a pad or via.')],'assets tear_*, teardrop_joint; Board 1 pcb/3d')
# 2 tented via
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((1,1),8,1.6,fc='#6b5d33'))
    for x in (3,7):
        ax.add_patch(plt.Rectangle((x-.4,.9),.8,1.8,fc='#0b1220')); ax.add_patch(plt.Rectangle((x-.45,.9),.08,1.8,fc=G.C['b'])); ax.add_patch(plt.Rectangle((x+.37,.9),.08,1.8,fc=G.C['b']))
        ax.add_patch(plt.Rectangle((x-.7,2.6),1.4,.1,fc=G.C['b']))
    ax.add_patch(plt.Rectangle((1,2.7),8,.12,fc='#2e7d32'))
    ax.add_patch(plt.Rectangle((6.3,2.7),1.4,.12,fc='#0b1220'))
    if k>.5: ax.add_patch(Ell.Ellipse((7,2.45),.8,.5*(k-.5)*2,fc='#cfd8dc')); ax.text(7,3.4,'open via: paste can wick down the hole',ha='center',fontsize=8,color=G.C['b'])
    ax.text(3,3.4,'tented: mask covers the via',ha='center',fontsize=8,color=G.C['c'])
G.scene('tented_vs_open_via.gif','Tented vs open via',draw,n=14,fps=4,xlim=(0,10),ylim=(0.5,3.9))
e=views('tent','board1',['C28'],['GND'],co=[dict(ref='C28',text='C28: residual GND via next to its pad, tented')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Every Board 1 via is tented (r37 fab README, "Via covering: Tented"), including the residual via by C28.',d3='**Board 1 3D.** Tented vias show as bumps under green mask.'))
note('PCB Layout/Tented via',e+[('tented_vs_open_via.gif','**GIF.** Mask over a via keeps solder and contamination out of the hole.')],'assets tent_*, tented_vs_open_via; Board 1 pcb/3d')
# 3 test points
tp=collections.Counter()
grp={'power rails':['TP1','TP6','TP7','TP8','TP9','TP10','TP11','TP12','TP13'],'charger status':['TP2','TP3','TP4','TP5'],'GPS':['TP14','TP15','TP16'],'pyro':['TP17','TP18','TP19','TP20'],'CAN/sync/IO':['TP21','TP22','TP23','TP24','TP25']}
G.bars('test_points_board1.gif','Board 1: 25 test points (1.0 mm pads) by group',list(grp),grow([len(v) for v in grp.values()],10),['']*9+['TP8 5V_SYS, TP10 3V3_A, TP21/22 CAN_H/L, TP17 PYRO_ARMED_12V...'],ylabel='test points',fmt='{:.0f}')
e=views('tp','board1',['TP21','TP22','TP23','TP24'],[],co=[dict(ref='TP21',text='TP21 (CAN_H)'),dict(ref='TP22',text='TP22 (CAN_L)'),dict(ref='TP23',text='TP23 (SYNC)'),dict(ref='TP24',text='TP24 (FAULT_N)')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** Probe pads TP21 (CAN_H), TP22 (CAN_L), TP23 (SYNC), TP24 (FAULT_N) near the top edge.',d3='**Board 1 3D.** Gold 1.0 mm pads.'))
note('PCB Layout/Test points',e+[('test_points_board1.gif','**GIF.** What the 25 Board 1 test points cover.')],'assets tp_*, test_points_board1; Board 1 pcb/3d')
# 4 thermal relief
def draw(ax,f,n):
    k=f/(n-1); sol=k<.5
    ax.add_patch(plt.Rectangle((.5,.5),9,4,fc=G.C['a'],alpha=.5))
    ax.add_patch(plt.Circle((5,2.5),1.2 if not sol else .9,fc='#0b1220' if not sol else G.C['a'],alpha=1 if not sol else 0))
    ax.add_patch(plt.Circle((5,2.5),.9,fc=G.C['b']))
    if not sol:
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)): ax.plot([5+dx*.9,5+dx*1.3],[2.5+dy*.9,2.5+dy*1.3],color=G.C['a'],lw=5)
    ax.text(5,4.8,'solid join: the pour sinks the iron heat (hard to solder)' if sol else 'thermal relief: gap 0.5 mm + 0.3 mm spokes (Board 1 GND pours)',ha='center',fontsize=8.5,color=G.FG)
G.scene('thermal_relief_spokes.gif','Thermal relief on a through-hole pad',draw,n=14,fps=3,xlim=(0,10),ylim=(0,5.2))
e=views('thermal','board1',['A1'],['GND'],co=[dict(ref='A1',text='A1 (Teensy 4.1): THT GND pins get spokes')],margin=4,pcb_kw=dict(minw=30,minh=25),sch=False,caps=dict(pcb='**Board 1 PCB.** GND pours use "thru-hole only" thermals: THT pins like A1 (Teensy 4.1) GND get 0.3 mm spokes, SMD pads join solid.',d3='**Board 1 3D.**'))
note('PCB Layout/Thermal relief',e+[('thermal_relief_spokes.gif','**GIF.** Spokes limit heat flow into the plane so the joint reaches solder temperature.')],'assets thermal_*, thermal_relief_spokes; Board 1 pcb/3d')
# 5 track width
w=np.linspace(0.2,3,100); I=lambda w,dt:0.048*dt**0.44*(w/0.0254*1.378)**0.725
sw('track_width_ipc2221.gif','IPC-2221 external 1 oz: current for 10 °C and 20 °C rise',w,[(I(w,10),'ΔT 10 °C',G.C['a']),(I(w,20),'ΔT 20 °C',G.C['b'])],'track width (mm)','A',marks=[(0.5,'rev A boost output 0.5 mm (FND-001)')],readout=lambda i:'%.2f mm: %.1f A (10 °C), %.1f A (20 °C)'%(w[i],I(w[i],10),I(w[i],20)))
e=views('tw','board1',['U9','C17','C19'],['5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088): ~5 A output'),dict(ref='C19',text='C19 (22 µF) on the VOUT bar')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-001: rev A ran ~5 A boost current on 0.2-0.5 mm tracks; REV-B uses a copper bar/pour at U9 (TPS61088) VOUT.',d3='**Board 1 3D.**'))
note('PCB Layout/Track width',e+[('track_width_ipc2221.gif','**GIF.** $I=0.048\\,\\Delta T^{0.44}A^{0.725}$ (A in mil²): 5 A needs a few mm of 1 oz copper or a pour.')],'assets tw_*, track_width_ipc2221; Board 1 pcb/3d')
# 6 via fence
fr=np.linspace(0.5,6,100); lam=300/fr/np.sqrt(3.3)
sw('via_fence_spacing.gif','Fence via spacing rule of thumb: ≤ λ/10 in the board (Er_eff ≈ 3.3)',fr,[(lam/10,'max via pitch (mm)',G.C['a'])],'frequency (GHz)','mm',marks=[(1.575,'GPS L1')],readout=lambda i:'%.2f GHz -> vias every %.1f mm or closer'%(fr[i],lam[i]/10))
e=views('fence','board1',['J_GPS1','U6'],[P('GPS_RF_IN'),'GND'],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): 6.1 mm feed, no fence'),dict(ref='U6',text='U6 (MAX-M10S GPS)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** No via fence on Board 1: only 1 GND via lies within 1.6 mm of the 6.1 mm GPS feed, which is short (~0.06 λ).',d3='**Board 1 3D.**'))
note('PCB Layout/Via fence',e+[('via_fence_spacing.gif','**GIF.** A fence needs vias closer than about λ/10; at 1.575 GHz that is ~10 mm.')],'assets fence_*, via_fence_spacing; Board 1 GPS (no fence used) pcb/3d')
# 7 via in pad
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((2,2),3,1.4,fc=G.C['b'])); ax.text(3.5,3.7,'pad',ha='center',fontsize=8,color=G.FG)
    vx=6.5-3.2*k
    ax.add_patch(plt.Circle((vx,2.7),.45,fc=G.C['b'],ec='w')); ax.add_patch(plt.Circle((vx,2.7),.22,fc='#0b1220'))
    ax.text(5,1.2,'via ring overlaps pin: solder wicks into the hole (FND-011 on U8 CE)' if vx<5.4 else 'via outside the pad',ha='center',fontsize=8.5,color=G.FG)
G.scene('via_in_pad_wicking.gif','Via in pad (unfilled): solder wicking',draw,n=14,fps=3,xlim=(0,10),ylim=(0.8,4.2))
e=views('vip','board1',['U8'],[],co=[dict(ref='U8',text='U8 (BQ25622): CE via moved off the pin (CHG-002)')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-011: the U8 (BQ25622) CE via ring overlapped its pin; CHG-002 moved it to (34.82, 104.72).',d3='**Board 1 3D.**'))
note('PCB Layout/Via in pad',e+[('via_in_pad_wicking.gif','**GIF.** An open via in a pad steals solder unless it is filled and capped (an extra fab step).')],'assets vip_*, via_in_pad_wicking; Board 1 pcb/3d')
# 8 via inductance
hmm=np.linspace(0.2,1.6,100); dmm=0.3
Lv=5.08*(hmm/25.4)*(np.log(4*hmm/dmm)+1)
sw('via_inductance_length.gif','Via inductance L = 5.08 h [ln(4h/d) + 1] nH (h, d in inches), d = 0.3 mm',hmm,[(Lv,'L (nH)',G.C['a'])],'via length h (mm)','nH',marks=[(0.21,'F.Cu to In1'),(1.6,'full board')],readout=lambda i:'h %.2f mm -> %.2f nH'%(hmm[i],Lv[i]))
e=views('vind','board1',['C17'],['GND'],co=[dict(ref='C17',text='C17 (22 µF): GND via to In1 is only 0.21 mm deep')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Bypass caps drop to the In1 GND plane, so the effective via length is the 0.2104 mm prepreg, not 1.6 mm.',d3='**Board 1 3D.**'))
note('PCB Layout/Via inductance',e+[('via_inductance_length.gif','**GIF.** A 0.3 mm via is ~0.1 nH to In1 but ~1.3 nH through the full 1.6 mm board.')],'assets vind_*, via_inductance_length; Board 1 pcb/3d')
# 9 via
G.bars('board1_via_sizes.gif','Board 1 via sizes (pad / drill, mm): 631 vias',['0.6 / 0.3','0.45 / 0.2','0.8 / 0.4'],grow([572,45,14],10),['']*9+['0.8/0.4 vias are HiCurrent class (pyro paths)'],ylabel='vias',fmt='{:.0f}')
e=views('via','board1',['R_PYRO1'],['/B1-4 Pyro/PYRO_ARMED_12V'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω): larger HiCurrent vias nearby')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** Vias of three sizes; the HiCurrent netclass uses 0.8 / 0.4 mm on the pyro nets.',d3='**Board 1 3D.**'))
note('PCB Layout/Via',e+[('board1_via_sizes.gif','**GIF.** Via size mix counted from the Board 1 PCB file.')],'assets via_*, board1_via_sizes; Board 1 pcb/3d')
finish('b07')
