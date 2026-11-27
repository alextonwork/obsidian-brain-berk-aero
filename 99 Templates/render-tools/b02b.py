from batchlib import *
import collections, math, csv, rtlib
d1=db('board1'); dl=db('lc1')
def stats(d):
    tw=min(t['w'] for t in d['tracks']); vd=min(v['d'] for v in d['vias']); vh=min(v['drill'] for v in d['vias']); ring=min((v['d']-v['drill'])/2 for v in d['vias'])
    return tw,vd,vh,ring
s1=stats(d1); sl=stats(dl); print(s1,sl)
# --- IPC classes: annular ring distribution
rings=sorted(set(round((v['d']-v['drill'])/2,3) for v in d1['vias'])); rc=collections.Counter(round((v['d']-v['drill'])/2,3) for v in d1['vias'])
G.bars('ipc_class2_annular_ring_board1.gif','Board 1 via annular rings (JLC via minimum ring: 0.05 mm)',['%.3f mm'%r for r in rings],grow([rc[r] for r in rings],12),['']*11+['smallest via ring is 0.125 mm, above the 0.05 mm via minimum'],ylabel='vias',fmt='{:.0f}')
e=views('ipc','board1',['U9'],[],co=[dict(ref='U9',text='U9 (TPS61088): dense vias and pads, built to IPC Class 2')],margin=8,sch=False,
  caps=dict(pcb='**Board 1 PCB.** All three boards are ordered as IPC Class 2 (JLC standard): dedicated-service electronics, no coupons or Class 3 inspection.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/IPC classes',e+[('ipc_class2_annular_ring_board1.gif','**GIF.** Annular ring $=(D_{pad}-D_{hole})/2$ of every Board 1 via; JLC via minimum is 0.05 mm (0.15 mm applies to plated component holes).')],'assets ipc_*; Board 1 pcb/3d')
# --- JLC capabilities & DFM
labs=['min track\n(mm)','min via pad\n(mm)','min via drill\n(mm)','via ring\n(mm)']
ours=[s1[0],s1[1],s1[2],s1[3]]; lim=[0.09,0.25,0.15,0.05]
fr=[[o*a for o in ours]+[l for l in lim] for a in np.linspace(0.05,1,12)]
# two bars per group: ours then limit
G.bars('jlc_capabilities_board1_vs_limits.gif','Board 1 smallest values (left bar of each pair) vs JLC multilayer minimums (right)',[l+'\nours' for l in labs]+[l+'\nJLC' for l in labs],fr,['']*11+['ours >= limit everywhere (precheck result)'],ylabel='mm',fmt='{:.2f}',colors=[G.C['a']]*4+[G.C['d']]*4)
e=views('jlccap','lc1',['U13'],[],co=[dict(ref='U13',text='U13 (STM32G071RB, LQFP-64 0.5 mm pitch)')],margin=6,sch=False,
  caps=dict(pcb='**LC1 PCB.** U13 (STM32G071, 0.5 mm pitch) is the densest area; tracks and gaps must stay above JLC limits (track/gap $\\ge 0.09$ mm).'))
note('Fabrication and assembly/JLC capabilities',e+[('jlc_capabilities_board1_vs_limits.gif','**GIF.** Board 1 smallest track, via pad, drill and ring beside the JLC published minimums.')],'assets jlccap_*; LC1 U13 pcb; Board 1 values computed')
# DFM
tw=collections.Counter(round(t['w'],2) for t in d1['tracks']); ks=sorted(tw)
G.bars('jlc_dfm_board1_track_widths.gif','Board 1 track widths (count): JLCDFM flags anything below 0.09 mm',['%.2f'%k for k in ks],grow([tw[k] for k in ks],12),['']*11+['smallest track %.2f mm, above the JLC limit'%s1[0]],ylabel='track segments',fmt='{:.0f}')
e=views('jlcdfm','board1',['U8','U4'],[],co=[dict(ref='U8',text='U8 (BQ25622, fine-pitch WQFN)'),dict(ref='U4',text='U4 (BMP581 LGA)')],margin=6,sch=False,
  caps=dict(pcb='**Board 1 PCB.** Fine-pitch U8 (BQ25622) and U4 (BMP581) are where JLCDFM would flag track/pad/mask limits.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/JLC DFM',e+[('jlc_dfm_board1_track_widths.gif','**GIF.** Distribution of Board 1 track widths; the DFM check compares the smallest with the fab limit.')],'assets jlcdfm_*; Board 1 pcb/3d')
# --- Metal whiskers
mo=np.linspace(0,60,121); pure=np.where(mo>6,45*(1-np.exp(-(mo-6)/14)),0.0); pb=np.where(mo>30,6*(1-np.exp(-(mo-30)/25)),0.0)
G.sweep('metal_whisker_growth.gif','Whisker length over time: pure tin vs Sn-Pb (illustrative shape)',mo,[(pure,'pure tin finish',G.C['b']),(pb,'Sn-Pb (leaded HASL)',G.C['c'])],'months','whisker length (µm)',readout=lambda i:'%.0f months: pure Sn %.0f µm, Sn-Pb %.0f µm'%(mo[i],pure[i],pb[i]))
e=views('whisker','carrier',['U1'],[],co=[dict(ref='U1',text='U1 (LP2985-5.0 LDO, SOT-23-5, fine lead spacing)')],margin=8,sch=False,
  caps=dict(pcb='**Carrier v3 PCB.** Board finish is leaded HASL (Pb in Sn slows whiskers); part finishes like U1 (LP2985) are not controlled.',d3='**Carrier v3 3D.**'))
note('Fabrication and assembly/Metal whiskers',e+[('metal_whisker_growth.gif','**GIF.** Whiskers grow slowly on pure tin; lead in the finish suppresses (not removes) them.')],'assets whisker_*; Carrier v3 U1 pcb/3d')
# --- Parts order (real csv)
rows=list(csv.DictReader(open('/home/claude/static-test-rig/carrier_v3/release_UNAPPROVED/carrier_v3_parts_to_order.csv',encoding='utf8')))
rq=[(r['Ref'],int(r['Qty'] or 0)) for r in rows if r['Qty'].strip().isdigit()][:10]
G.bars('parts_order_carrier_v3_lines.gif','Carrier v3 parts-to-order lines (ref: qty)',[r for r,_ in rq],grow([q for _,q in rq],10),['']*9+['%d lines in carrier_v3_parts_to_order.csv'%len(rows)],ylabel='qty',fmt='{:.0f}')
e=views('parts','carrier',['J1','J2','U2'],[],co=[dict(ref='J1',text='J1,J2 (24-pin sockets for the Teensy): not on the PCB order'),dict(ref='U2',text='U2 (PC817C optocoupler): bought separately')],margin=4,sch=False,pcb_kw=dict(minw=40,minh=40),
  caps=dict(pcb='**Carrier v3 PCB.** J1/J2 (24-pin sockets) and U2 (PC817C opto) are parts ordered separately from the bare PCB.',d3='**Carrier v3 3D.**'))
note('Fabrication and assembly/Parts order',e+[('parts_order_carrier_v3_lines.gif','**GIF.** First lines of the real carrier v3 parts-to-order list.')],'assets parts_*; Carrier v3 pcb/3d')
# --- Pick and place
pp=[(r,p['x'],p['y']) for r,p in d1['parts'].items() if r in ('U9','U8','U11','U10','U2','U3','U4','U5','L_BOOST1','L1','L2','Q11','Q12','D3','C17')]
pp.sort(key=lambda t:(round(t[2]/20),t[1]))
fig,ax=G.fig_(4.2,6.2)
bb=d1['bbox']
def up(f):
    ax.cla(); ax.set_xlim(bb[0],bb[2]); ax.set_ylim(bb[3],bb[1]); ax.set_aspect('equal'); ax.set_facecolor('#0b2a1a'); ax.set_title('Pick and place order (Board 1, x/y/rot per part)',fontsize=9)
    k=min(f,len(pp)-1)
    for i,(r,x,y) in enumerate(pp):
        ax.plot([x],[y],'o',color=G.C['c'] if i<=k else G.C['g'],ms=6)
        if i==k: ax.annotate('%s  (%.1f, %.1f) mm'%(r,x,y),(x,y),xytext=(5,bb[1]+8),color='w',fontsize=8,arrowprops=dict(arrowstyle='->',color='y'),bbox=dict(fc='#1b2a44',ec='y'))
    xs=[p[1] for p in pp[:k+1]]; ys=[p[2] for p in pp[:k+1]]; ax.plot(xs,ys,color=G.C['d'],lw=1)
G.save('pick_and_place_path_board1.gif',fig,up,len(pp)+4,fps=3)
e=views('cpl','board1',['U9','L_BOOST1','U8'],[],co=[dict(ref='U9',text='U9 (TPS61088): X %.1f, Y %.1f mm'%(d1['parts']['U9']['x'],d1['parts']['U9']['y'])),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH): X %.1f, Y %.1f mm'%(d1['parts']['L_BOOST1']['x'],d1['parts']['L_BOOST1']['y'])),dict(ref='U8',text='U8 (BQ25622): X %.1f, Y %.1f mm'%(d1['parts']['U8']['x'],d1['parts']['U8']['y']))],margin=5,sch=False,pcb_kw=dict(minw=45,minh=45),
  caps=dict(pcb='**Board 1 PCB.** The CPL gives each part X, Y, rotation and side; values from the PCB file are shown for U9, L_BOOST1 and U8.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Pick and place file',e+[('pick_and_place_path_board1.gif','**GIF.** The machine visits each CPL coordinate in turn (a few Board 1 parts shown).')],'assets cpl_*; Board 1 coordinates from PCB')
# --- Reflow
t=np.linspace(0,300,301)
prof=np.interp(t,[0,90,150,200,225,245,300],[25,150,180,217,245,200,100])
G.timeseries('reflow_profile_sac305.gif','Reflow profile (SAC305, illustrative): preheat, soak, reflow, cool',t,[(prof,'board temperature',G.C['b'])],xlabel='time (s)',ylabel='°C',hlines=[(217,'217 °C liquidus',G.C['c'])],readout=lambda i:'t = %d s   T = %.0f °C'%(t[i],prof[i]),ylim=(0,270))
e=views('reflow','board1',['U8','U9'],[],co=[dict(ref='U8',text='U8 (BQ25622, thermal pad part)'),dict(ref='U9',text='U9 (TPS61088, thermal pad part)')],margin=6,sch=False,
  caps=dict(pcb='**Board 1 PCB.** Reflowed parts with exposed pads: U8 (BQ25622) and U9 (TPS61088) need enough time above 217 °C for the big pad to melt.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Reflow soldering',e+[('reflow_profile_sac305.gif','**GIF.** The oven ramps the whole board through preheat and soak to a short peak above the solder melting point.')],'assets reflow_*; Board 1 pcb/3d')
# --- Solder joint fatigue
dT=np.linspace(10,120,111); N=lambda L: 1e5*(30/dT)**2.0*(2.0/L)
G.sweep('solder_joint_fatigue_cycles.gif','Cycles to failure vs temperature swing (Coffin-Manson shape, illustrative)',dT,[(N(1.6),'0603 (1.6 mm)',G.C['c']),(N(6.3),'2512 (6.3 mm)',G.C['b'])],'ΔT per cycle (°C)','cycles to crack',logy=True,logx=True,readout=lambda i:'ΔT = %.0f °C: 0603 %.0f cycles, 2512 %.0f cycles'%(dT[i],N(1.6)[i],N(6.3)[i]))
e=views('fatigue','board1',['R_PYRO3','R_PYRO4'],[],co=[dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω 2512, long part)'),dict(ref='R_PYRO4',text='R_PYRO4 (4.7 Ω 2512, long part)')],margin=5,sch=False,
  caps=dict(pcb='**Board 1 PCB.** R_PYRO3/R_PYRO4 (2512 resistors, 6.3 mm long) have the largest expansion mismatch and the shortest thermal-cycle life on the board.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Solder joint fatigue',e+[('solder_joint_fatigue_cycles.gif','**GIF.** $N_f \\propto \\Delta T^{-2}$: longer parts and bigger swings crack joints sooner.')],'assets fatigue_*; Board 1 pcb/3d')
# --- Stencil
Wd=np.linspace(0.15,0.6,91); L_=1.0
def AR(T): return (L_*Wd)/(2*(L_+Wd)*T)
G.sweep('stencil_area_ratio.gif','Stencil area ratio for a 1.0 mm long aperture: release needs AR > 0.66',Wd,[(AR(0.10),'100 µm stencil',G.C['c']),(AR(0.12),'120 µm',G.C['d']),(AR(0.15),'150 µm',G.C['b'])],'aperture width (mm)','area ratio',marks=[(0.25,'0.5 mm pitch pad')],readout=lambda i:'w = %.2f mm: AR = %.2f (100 µm) %.2f (150 µm)'%(Wd[i],AR(.10)[i],AR(.15)[i]),ylim=(0,2.2))
e=views('stencil','board1',['U8'],[],co=[dict(ref='U8',text='U8 (BQ25622): smallest apertures on Board 1')],margin=6,sch=False,
  caps=dict(pcb='**Board 1 PCB.** Paste openings follow the pads of U8 (BQ25622); small pads limit stencil thickness.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Solder paste stencil',e+[('stencil_area_ratio.gif','**GIF.** $AR = \\frac{L W}{2(L+W)T}$: thinner stencils release paste from small apertures more reliably.')],'assets stencil_*; Board 1 pcb/3d')
# --- Staking
g=np.linspace(0,60,121)
G.sweep('staking_force_vs_g.gif','Inertial force on the joints, F = m·a, for 2, 5 and 10 g parts',g,[(0.002*9.81*g,'2 g part',G.C['c']),(0.005*9.81*g,'5 g part (staking limit)',G.C['d']),(0.010*9.81*g,'10 g part',G.C['b'])],'acceleration (g)','force (N)',readout=lambda i:'%.0f g: 5 g part pulls with %.1f N on its joints'%(g[i],0.005*9.81*g[i]))
e=views('staking','board1',['A1','BZ1'],[],co=[dict(ref='A1',text='A1 (Teensy 4.1 socket): hold-down is RTV plus strap'),dict(ref='BZ1',text='BZ1 (12 mm magnetic buzzer): heavy, stake it')],margin=2,sch=False,pcb_kw=dict(minw=70,minh=100),
  caps=dict(pcb='**Board 1 PCB.** A1 (Teensy 4.1) and BZ1 (buzzer) are the heavy parts; staking sends vibration load through adhesive, not the solder.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Staking',e+[('staking_force_vs_g.gif','**GIF.** Joint load grows linearly with part mass and vibration level; parts above about 5 g get staked.')],'assets staking_*; Board 1 A1/BZ1 pcb/3d')
# --- Surface finish
G.bars('surface_finish_thickness.gif','Typical coating thickness (µm, mid of range): HASL vs ENIG gold vs OSP',['HASL\nsolder','ENIG\nNi','ENIG\nAu','OSP'],grow([20,4.5,0.075,0.35],12),['']*11+['HASL thick/uneven, ENIG flat, OSP thinnest'],ylabel='µm (typ.)',fmt='{:.2f}')
e=views('finish','carrier',['J6'],[],co=[dict(ref='J6',text='J6 (8-pin ADS1220 socket): leaded HASL')],margin=8,sch=False,caps=dict(pcb='**Carrier v3 PCB.** Carrier v3 uses leaded HASL (coarse 2.54 mm pitch); Board 1 uses ENIG for fine-pitch parts.',d3='**Carrier v3 3D.**'))
e+=views('finish','board1',['U4'],[],co=[dict(ref='U4',text='U4 (BMP581 LGA): flat ENIG pads')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** U4 (BMP581, 2 x 2 mm LGA) wants flat ENIG pads.',d3='**Board 1 3D.**'))
note('Fabrication and assembly/Surface finish',e+[('surface_finish_thickness.gif','**GIF.** Relative coating thickness of the three finishes (typical values).')],'assets finish_*; Carrier v3 + Board 1 pcb/3d')
finish('b02b')
