from batchlib import *
import math, rtlib, zmod, collections
d1=db('board1'); dc=db('carrier')
P=lambda n:'/B1-3 GPS and radio/'+n; CH='/B1-5 CAN and interconnect/CAN_H'; CL='/B1-5 CAN and interconnect/CAN_L'
sw=G.sweep
# 1 DRC passes != good
G.bars('drc_vs_review_findings.gif','Board 1: DRC was clean, the design review still found 38 findings',['must-fix','should-fix / should','info / low / other'],grow([9,14,15],12),['']*11+['FND-001..FND-038 in findings_and_waivers.csv'],ylabel='findings',fmt='{:.0f}',colors=[G.C['b'],G.C['d'],G.C['a']])
e=views('drcgood','board1',['U9','C17','C18','C19'],['5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088 boost)'),dict(ref='C17',text='C17 (22 µF): rev A had caps ~9 mm from VOUT, DRC-clean (FND-001)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-001: rev A boost caps sat ~9 mm from U9 (TPS61088) VOUT and passed DRC. REV-B moved C17/C18/C19 (22 µF) to 1.8/4.1/6.4 mm.',d3='**Board 1 3D.** The same output caps beside U9 (TPS61088).'))
note('PCB Layout/DRC passes is not the same as good',e+[('drc_vs_review_findings.gif','**GIF.** DRC checks geometry only; the Board 1 review still logged 9 must-fix findings on a DRC-clean board.')],'assets drcgood_*, drc_vs_review_findings; Board 1 pcb/3d')
# 2 Dk
er_=np.linspace(3.5,5,100)
def zer(w,e): zmod.er=e; z=zmod.ms(w); zmod.er=4.4; return z
z36=np.array([zer(0.36,e) for e in er_])
sw('dielectric_constant_z0.gif','Board 1 GPS feed (0.36 mm on 0.2104 mm 7628 prepreg): Z0 vs Er',er_,[(z36,'Z0 (Ω)',G.C['a'])],'dielectric constant Er','Ω',marks=[(4.4,'JLC 7628 Er = 4.4')],readout=lambda i:'Er = %.2f -> Z0 = %.1f Ω'%(er_[i],z36[i]))
e=views('dk','board1',['J_GPS1','U6'],[P('GPS_RF_IN')],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL antenna connector)'),dict(ref='U6',text='U6 (MAX-M10S GPS)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN (green, 0.36 mm): its 51 Ω design uses $E_r=4.4$ for the 7628 prepreg (DEC-004).',d3='**Board 1 3D.**'))
note('PCB Layout/Dielectric constant',e+[('dielectric_constant_z0.gif','**GIF.** Higher $E_r$ lowers $Z_0$: the 0.36 mm feed is 51 Ω only if the fab really uses $E_r\\approx4.4$ (Hammerstad-Jensen, same as rework/scripts/z.py).')],'assets dk_*, dielectric_constant_z0; Board 1 GPS pcb/3d')
# 3 differential
t=np.linspace(0,4,400); bit=(np.floor(t)%2==0).astype(float); bit=np.array([1,0,1,1,0,0,1,0])[np.minimum((t*2).astype(int),7)]
nz=0.6*np.sin(2*np.pi*3*t)
h=2.5+bit+nz; l=2.5-bit+nz
G.timeseries('differential_can_noise.gif','CAN: same noise lands on CAN_H and CAN_L, the difference cancels it',t,[(h,'CAN_H',G.C['b']),(l,'CAN_L',G.C['a']),(h-l,'CAN_H - CAN_L',G.C['c'])],'time (bit periods)','V',ylim=(-1.5,4.5))
e=views('diff','board1',['U10'],[CH,CL],co=[dict(ref='U10',text='U10 (TJA1051T/3 CAN transceiver)')],margin=10,sch=False,caps=dict(pcb='**Board 1 PCB.** CAN_H (green, 36 mm) and CAN_L (magenta, 38 mm) leave U10 (TJA1051T/3) as a pair.',d3='**Board 1 3D.**'))
note('PCB Layout/Differential signal',e+[('differential_can_noise.gif','**GIF.** Dominant bit: CAN_H ≈ 3.5 V, CAN_L ≈ 1.5 V. Common noise shifts both; the receiver reads only $V_H-V_L$ (illustrative noise).')],'assets diff_*, differential_can_noise; Board 1 CAN pcb/3d')
# 4 edge clearance
G.bars('edge_clearance_board1.gif','Copper-to-board-edge: Board 1 closest track vs JLC minimum (mm)',['JLC min','Board 1 closest track'],grow([0.2,1.66],12),['']*11+['closest Board 1 track is ~1.7 mm from Edge.Cuts'],ylabel='mm',fmt='{:.2f}',colors=[G.C['d'],G.C['c']])
e=views('edge','board1',['MH1'],['GND'],co=[dict(ref='MH1',text='MH1 (M3 hole): pours stop short of the edge')],margin=8,sch=False,caps=dict(pcb='**Board 1 PCB.** Top-left corner by MH1 (M3 hole): copper pulls back from Edge.Cuts (white line).',d3='**Board 1 3D.**'))
note('PCB Layout/Edge clearance',e+[('edge_clearance_board1.gif','**GIF.** Closest Board 1 track to the edge (~1.7 mm, from the PCB file) vs the 0.2 mm JLC limit.')],'assets edge_*, edge_clearance_board1; Board 1 pcb/3d')
# 5 electrical length
zmod.er=4.4
u=0.36/0.2104; ee=(4.4+1)/2+(4.4-1)/2/math.sqrt(1+12/u)
lam=3e8/1575.42e6/math.sqrt(ee)*1e3
Lx=np.linspace(1,40,100)
sw('electrical_length_gps.gif','GPS L1 (1575.42 MHz) on Board 1 microstrip: length as a fraction of λ (λ ≈ %.0f mm)'%lam,Lx,[(Lx/lam,'L / λ',G.C['a'])],'track length (mm)','L / λ',marks=[(6.1,'REV-B 6.1 mm'),(18,'rev A 18 mm')],readout=lambda i:'%.0f mm = %.3f λ = %.0f° of phase'%(Lx[i],Lx[i]/lam,360*Lx[i]/lam))
e=views('elen','board1',['J_GPS1','U6'],[P('GPS_RF_IN')],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): feed now 6.1 mm long'),dict(ref='U6',text='U6 (MAX-M10S GPS)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN shortened from 18 mm to 6.1 mm (FND-007).',d3='**Board 1 3D.**'))
note('PCB Layout/Electrical length',e+[('electrical_length_gps.gif','**GIF.** $\\lambda=c/(f\\sqrt{\\varepsilon_{eff}})\\approx%.0f$ mm; 6.1 mm is about %.2f λ, so mismatch matters less than at 18 mm.'%(lam,6.1/lam))],'assets elen_*, electrical_length_gps; Board 1 GPS pcb/3d')
# 6 footprint
pads=d1['parts']['U9']['pads']; cx,cy=d1['parts']['U9']['x'],d1['parts']['U9']['y']
def draw(ax,f,n):
    k=int(len(pads)*(f+1)/n)
    for p in pads[:k]:
        ax.add_patch(plt.Rectangle((p['x']-cx-p['w']/2,-(p['y']-cy)-p['h']/2),p['w'],p['h'],fc=G.C['b'],ec='w',lw=.5))
        ax.text(p['x']-cx,-(p['y']-cy),p['n'],ha='center',va='center',fontsize=7,color='k')
    ax.text(0,2.9,'U9 (TPS61088) footprint: %d of %d pads placed'%(k,len(pads)),ha='center',color=G.FG,fontsize=9)
G.scene('footprint_pads_u9.gif','A footprint is the pad pattern the part solders to',draw,n=len(pads)+4,fps=4,xlim=(-3.5,3.5),ylim=(-3,3.4))
e=views('fp','board1',['U9'],[],co=[dict(ref='U9',text='U9 (TPS61088): VQFN pads + courtyard')],margin=3,sch=False,caps=dict(pcb='**Board 1 PCB.** The U9 (TPS61088) footprint: copper pads, silk and courtyard (yellow box).',d3='**Board 1 3D.** The package on those pads.'))
note('PCB Layout/Footprint',e+[('footprint_pads_u9.gif','**GIF.** Real U9 (TPS61088) pad positions from the Board 1 PCB, drawn pad by pad.')],'assets fp_*, footprint_pads_u9; Board 1 U9 pcb/3d')
# 7 freerouting
G.bars('freerouting_versions.gif','Freerouting on our boards',['Board 1 (v1.9)','Carrier v3 (v2.5.0)'],grow([1.9,2.5],10),['']*9+['Board 1: Freerouting on F.Cu/In2/B.Cu, leftovers by an A* script'],ylabel='Freerouting version',fmt='{:.1f}')
e=views('freer','board1',['A1'],[],co=[dict(ref='A1',text='A1 (Teensy 4.1): signals autorouted by Freerouting')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** Signal tracks around A1 (Teensy 4.1) came from Freerouting 1.9 via vtvl_board1.dsn; power paths were done by hand.',d3='**Board 1 3D.**'))
e+=views('freer','carrier',['J1'],[],co=[dict(ref='J1',text='J1 (Teensy socket, 24-pin)')],margin=6,sch=False,caps=dict(pcb='**Carrier v3 PCB.** Tracks from the Teensy socket J1 were autorouted with Freerouting v2.5.0.',d3='**Carrier v3 3D.**'))
note('PCB Layout/Freerouting',e+[('freerouting_versions.gif','**GIF.** Which Freerouting version routed which board (from the board READMEs).')],'assets freer_*; Board 1 + Carrier v3 pcb/3d')
# 8 stitching
nv=np.arange(1,11); Lv=0.5/nv
G.bars('stitching_vias_parallel.gif','N parallel GND vias: inductance ≈ L_via / N (L_via ≈ 0.5 nH, illustrative)',[str(i) for i in nv],grow(list(Lv),10),['']*9+['Board 1 has 413 GND vias out of 631'],ylabel='nH',fmt='{:.2f}')
e=views('stitch','board1',['U6'],['GND'],co=[dict(ref='U6',text='U6 (MAX-M10S): GND vias stitch top pour to In1')],margin=8,sch=False,caps=dict(pcb='**Board 1 PCB.** Magenta = GND; the small circles are stitching vias around U6 (MAX-M10S GPS) tying top pour to the In1 plane.',d3='**Board 1 3D.**'))
note('PCB Layout/GND stitching vias',e+[('stitching_vias_parallel.gif','**GIF.** Vias in parallel divide the return inductance: $L\\approx L_{via}/N$.')],'assets stitch_*, stitching_vias_parallel; Board 1 pcb/3d')
# 9 grid router (Lee/A* expansion)
import random
random.seed(3); N=16; obs=set()
for i in range(4,12): obs.add((7,i))
for i in range(2,8): obs.add((i,11))
from collections import deque
S,T=(2,3),(13,12); q=deque([S]); dist={S:0}; order=[]
while q:
    c=q.popleft(); order.append(c)
    if c==T: break
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        nx,ny=c[0]+dx,c[1]+dy
        if 0<=nx<N and 0<=ny<N and (nx,ny) not in obs and (nx,ny) not in dist: dist[(nx,ny)]=dist[c]+1; q.append((nx,ny))
path=[T]
while path[-1]!=S:
    c=path[-1]; path.append(min(((c[0]+a,c[1]+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1)) if (c[0]+a,c[1]+b) in dist),key=dist.get))
F=30
def draw(ax,f,n):
    k=int(len(order)*min(1,(f+1)/(n-6)))
    for c in obs: ax.add_patch(plt.Rectangle(c,1,1,fc='#555'))
    for c in order[:k]: ax.add_patch(plt.Rectangle(c,1,1,fc=G.C['a'],alpha=.35))
    if f>=n-6: xs=[p[0]+.5 for p in path]; ys=[p[1]+.5 for p in path]; ax.plot(xs,ys,color=G.C['b'],lw=3)
    for c,l in ((S,'start pad'),(T,'end pad')): ax.add_patch(plt.Rectangle(c,1,1,fc=G.C['d'])); ax.text(c[0]+.5,c[1]-.6,l,ha='center',fontsize=8,color=G.FG)
    ax.set_xticks([]); ax.set_yticks([])
G.scene('grid_router_wavefront.gif','Grid (maze) router: expand a wavefront, then trace back the shortest path',draw,n=F,fps=6,xlim=(0,N),ylim=(-1,N))
note('PCB Layout/Grid router',[('grid_router_wavefront.gif','**GIF.** Lee/A*-style search on a grid. Board 1 used a small A* grid script (rework/scripts/route1.py) for the nets Freerouting left over.')]+views('grid','board1',['A1'],[],co=[dict(ref='A1',text='A1 (Teensy 4.1) area: last nets routed by the A* script')],margin=6,sch=False,d3=False,caps=dict(pcb='**Board 1 PCB.** Around A1 (Teensy 4.1), where the leftover nets were finished by the grid path-finder.')),'assets grid_*; Board 1 pcb')
# 10 hatched
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((.5,.5),4,4,fc=G.C['b'],alpha=.7)); ax.text(2.5,4.8,'solid (all our boards)',ha='center',color=G.FG,fontsize=9)
    s=0.5+0.6*k
    for x in np.arange(5.5,9.5,s): ax.plot([x,x],[.5,4.5],color=G.C['b'],lw=3)
    for y in np.arange(.5,4.5,s): ax.plot([5.5,9.5],[y,y],color=G.C['b'],lw=3)
    ax.text(7.5,4.8,'hatched: gap %.1f mm (less copper, weaker return path)'%s,ha='center',color=G.FG,fontsize=8)
G.scene('hatched_vs_solid_pour.gif','Solid vs hatched copper pour',draw,n=16,fps=5,xlim=(0,10),ylim=(0,5.3))
note('PCB Layout/Hatched copper pours',[('hatched_vs_solid_pour.gif','**GIF.** Hatched pours trade copper for flex/weight. Not on our boards: every zone on Board 1, LC1 and Carrier v3 is solid fill.')],'assets hatched_vs_solid_pour; not on any board (all pours solid), board views skipped')
# 11 isolation clearance
G.bars('isolation_ipc2221_b2.gif','IPC-2221 B2 (external, uncoated) min spacing vs voltage, and Carrier U2 gap',['0-30 V','31-150 V','151-300 V','301-500 V','Carrier U2 gap'],grow([0.1,0.6,1.25,2.5,6.02],12),['']*11+['U2 (PC817C) input-to-output pad gap ≈ 6.0 mm'],ylabel='mm',fmt='{:.2f}',colors=[G.C['a']]*4+[G.C['c']])
e=views('iso','carrier',['U2'],['/B1_GND','GND'],co=[dict(ref='U2',text='U2 (PC817C opto): B1_GND side | GND side')],margin=6,sch=False,caps=dict(pcb='**Carrier v3 PCB.** U2 (PC817C optocoupler) bridges B1_GND (pins 1-2) and box GND (pins 3-4) with ~6 mm between pad rows.',d3='**Carrier v3 3D.**'))
note('PCB Layout/Isolation clearance',e+[('isolation_ipc2221_b2.gif','**GIF.** Required spacing grows with voltage; the U2 (PC817C) gap (7.62 mm rows minus 1.6 mm pads) is far above the low-voltage need.')],'assets iso_*, isolation_ipc2221_b2; Carrier v3 U2 pcb/3d')
# 12 stackup
lay=[('F.Cu 35 µm',0.035,G.C['b']),('7628 prepreg 0.2104 mm, Er 4.4',0.2104,'#9c8a4a'),('In1 (GND)',0.035,G.C['b']),('core',1.0,'#6b5d33'),('In2',0.035,G.C['b']),('7628 prepreg 0.2104 mm',0.2104,'#9c8a4a'),('B.Cu 35 µm',0.035,G.C['b'])]
def draw(ax,f,n):
    k=min(len(lay),f//2+1); y=0
    for nm,th,c in lay[::-1][:k]:
        hh=max(th,0.06)*3; ax.add_patch(plt.Rectangle((1,y),5,hh,fc=c,ec='k')); ax.text(6.3,y+hh/2,nm,va='center',fontsize=8,color=G.FG); y+=hh
    if k==len(lay): ax.annotate('',xy=(.6,y),xytext=(.6,y-0.6*3-0.1),arrowprops=dict(arrowstyle='<->',color='y')); ax.text(.1,y-.9,'h for\nGPS feed',fontsize=7,color='y')
G.scene('jlc04161h_7628_stackup.gif','JLC04161H-7628: 4 layers, 1.6 mm (thin layers drawn thicker)',draw,n=18,fps=4,xlim=(0,10),ylim=(0,5.5))
e=views('stack','board1',['J_GPS1'],[P('GPS_RF_IN')],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): F.Cu trace over In1 GND, 0.2104 mm below')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** The GPS feed by J_GPS1 (U.FL) is sized for this stackup: 0.36 mm → 51 Ω (DEC-004; UNK-003 open until chosen at order).',d3='**Board 1 3D.**'))
note('PCB Layout/JLC04161H-7628 stackup',e+[('jlc04161h_7628_stackup.gif','**GIF.** Layer order of the JLC04161H-7628 stack used for the Board 1 impedance numbers ($h=0.2104$ mm, $E_r=4.4$).')],'assets stack_*, jlc04161h_7628_stackup; Board 1 pcb/3d')
finish('b04')
