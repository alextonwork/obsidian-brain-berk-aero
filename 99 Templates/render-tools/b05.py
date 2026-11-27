from batchlib import *
import math, rtlib, zmod
d1=db('board1'); dc=db('carrier')
P=lambda n:'/B1-3 GPS and radio/'+n; A12='/B1-4 Pyro/PYRO_ARMED_12V'
sw=G.sweep
# 1 keepout
def draw(ax,f,n):
    k=f/(n-1); ax.add_patch(plt.Rectangle((3,1.5),4,2.5,fc='none',ec=G.C['b'],ls='--',lw=2)); ax.text(5,4.3,'keepout (tracks not allowed) under U2 (BMI088)',ha='center',fontsize=8,color=G.C['b'])
    ax.add_patch(plt.Rectangle((3.4,1.9),3.2,1.7,fc='#333',ec=G.FG)); ax.text(5,2.75,'U2',ha='center',color=G.FG)
    yy=2.75 if k<.5 else 0.8
    ax.plot([0.3,9.7],[yy,yy],color=G.C['c'] if k>=.5 else G.C['b'],lw=3)
    ax.text(5,0.3 if k>=.5 else 5.0,'route moved outside: DRC clean' if k>=.5 else 'track through the area -> DRC violation',ha='center',fontsize=9,color=G.FG)
G.scene('keepout_rule_area.gif','Rule area: no tracks under the sensor',draw,n=16,fps=4,xlim=(0,10),ylim=(0,5.5))
e=views('keepout','board1',['U2','U4'],[],co=[dict(ref='U2',text='U2 (BMI088 IMU): keep_U2_BMI088, F.Cu no tracks'),dict(ref='U4',text='U4 (BMP581 baro): keep_U4_BMP581')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** Two F.Cu rule areas (tracks not allowed) under U2 (BMI088) and U4 (BMP581), plus a third on all copper at the right edge (x ≈ 71 mm).',d3='**Board 1 3D.**'))
note('PCB Layout/Keepout rule area',e+[('keepout_rule_area.gif','**GIF.** A keepout makes the DRC reject any track inside it, so routing goes around.')],'assets keepout_*; Board 1 pcb/3d')
# 2 land pattern verification
pads=d1['parts']['U2']['pads']; cx,cy=d1['parts']['U2']['x'],d1['parts']['U2']['y']
def draw(ax,f,n):
    k=f/(n-1)
    for p in pads: ax.add_patch(plt.Rectangle((p['x']-cx-p['w']/2,-(p['y']-cy)-p['h']/2),p['w'],p['h'],fc=G.C['b'],alpha=.8))
    ax.add_patch(plt.Rectangle((-2.25,-1.5),4.5,3,fc='none',ec=G.C['c'] if k>.5 else G.C['a'],lw=2))
    ax.text(0,2.2,'package outline 4.5 x 3.0 mm laid over the pads' if k<=.5 else 'check pitch, pad size, pin 1, outline vs datasheet',ha='center',fontsize=8.5,color=G.FG)
G.scene('land_pattern_check_u2.gif','Verify a land pattern: overlay the datasheet package on the real pads',draw,n=12,fps=3,xlim=(-3.2,3.2),ylim=(-2.4,2.8))
e=views('landpat','board1',['U2'],[],co=[dict(ref='U2',text='U2 (BMI088): LGA-16 4.5 x 3 mm, pads 0.25 x 0.675 mm')],margin=3,sch=False,caps=dict(pcb='**Board 1 PCB.** U2 (BMI088) LGA-16 land pattern: 0.25 x 0.675 mm pads to check against the Bosch drawing.',d3='**Board 1 3D.**'))
note('PCB Layout/Land pattern verification',e+[('land_pattern_check_u2.gif','**GIF.** Real U2 (BMI088) pad positions from the PCB with the 4.5 x 3.0 mm body drawn over them.')],'assets landpat_*, land_pattern_check_u2; Board 1 pcb/3d')
# 3 microstrip
W=np.linspace(0.1,0.8,100); Z=np.array([zmod.ms(w) for w in W])
sw('microstrip_z0_vs_width.gif','Board 1 microstrip Z0 vs width (h 0.2104 mm, Er 4.4, 35 µm)',W,[(Z,'Z0 (Ω)',G.C['a'])],'track width (mm)','Ω',marks=[(0.2,'rev A 0.2 mm (68 Ω)'),(0.36,'REV-B 0.36 mm (51 Ω)')],readout=lambda i:'w = %.2f mm -> Z0 = %.1f Ω'%(W[i],Z[i]))
e=views('mstrip','board1',['J_GPS1','U6'],[P('GPS_RF_IN')],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): 0.36 mm microstrip'),dict(ref='U6',text='U6 (MAX-M10S GPS)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN: 0.36 mm on F.Cu over the In1 GND plane, $Z_0\\approx51$ Ω calculated.',d3='**Board 1 3D.**'))
note('PCB Layout/Microstrip impedance',e+[('microstrip_z0_vs_width.gif','**GIF.** Hammerstad-Jensen $Z_0$ (same formula as rework/scripts/z.py): widening 0.2 → 0.36 mm drops 68 → 51 Ω.')],'assets mstrip_*, microstrip_z0_vs_width; Board 1 pcb/3d')
# 4 mounting holes
G.bars('mounting_hole_sizes.gif','M3 mounting hole: screw vs hole vs head clearance (mm)',['M3 thread','Board 1 hole','screw head (DIN 912)'],grow([3.0,3.2,5.5],10),['']*9+['MH1-MH4: 3.2 mm NPTH, 3.5 mm from the corners'],ylabel='mm',fmt='{:.1f}')
e=views('mh','board1',['MH1'],[],co=[dict(ref='MH1',text='MH1 (M3, 3.2 mm hole) at (3.5, 3.5) mm')],margin=8,sch=False,caps=dict(pcb='**Board 1 PCB.** Corner with MH1 (M3 hole, 3.2 mm NPTH; MH2-MH4 match it): copper stays clear around them.',d3='**Board 1 3D.**'))
note('PCB Layout/Mounting holes',e+[('mounting_hole_sizes.gif','**GIF.** A 3.2 mm hole gives an M3 screw 0.2 mm of play; the head needs a ~5.5 mm copper-free circle.')],'assets mh_*, mounting_hole_sizes; Board 1 pcb/3d')
# 5 NPTH/PTH
def draw(ax,f,n):
    k=f/(n-1)
    for x0,t,pl in ((1,'PTH: plated barrel joins layers (J8 pins)',True),(5.5,'NPTH: bare hole, no copper (MH1-MH4)',False)):
        ax.add_patch(plt.Rectangle((x0,1),3,.25,fc='#9c8a4a')); ax.add_patch(plt.Rectangle((x0,3),3,.25,fc='#9c8a4a'))
        ax.add_patch(plt.Rectangle((x0,1.25),3,1.75,fc='#6b5d33'))
        ax.add_patch(plt.Rectangle((x0+1.1,0.9),.8,2.45,fc='#0b1220'))
        if pl and k>.3:
            for xx in (x0+1.1,x0+1.82): ax.add_patch(plt.Rectangle((xx,0.9),.08,2.45,fc=G.C['b']))
            ax.add_patch(plt.Rectangle((x0+.7,3.25),1.6,.12,fc=G.C['b'])); ax.add_patch(plt.Rectangle((x0+.7,.78),1.6,.12,fc=G.C['b']))
        ax.text(x0+1.5,4,t,ha='center',fontsize=8,color=G.FG)
G.scene('npth_vs_pth.gif','Plated vs non-plated through holes',draw,n=12,fps=3,xlim=(0,10),ylim=(0,4.6))
e=views('npth','carrier',['J8'],[],co=[dict(ref='J8',text='J8 (load-cell terminal): PTH pins')],margin=6,sch=False,caps=dict(pcb='**Carrier v3 PCB.** J8 (load-cell terminal) uses plated through holes, soldered on both sides.',d3='**Carrier v3 3D.**'))
e+=views('npth','board1',['MH3'],[],co=[dict(ref='MH3',text='MH3 (M3): NPTH, no pad')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** MH3 (M3 hole) is NPTH: no copper ring, drilled in a separate NPTH file.',d3='**Board 1 3D.**'))
note('PCB Layout/NPTH and PTH',e+[('npth_vs_pth.gif','**GIF.** PTH holes are copper-plated and connect layers; NPTH are plain mechanical holes.')],'assets npth_*; Carrier v3 J8 + Board 1 MH3 pcb/3d')
# 6 neck-down
w=np.linspace(0.2,1.2,100); I=0.048*(10**0.44)*(w/0.0254*1.378)**0.725
sw('neckdown_current_capacity.gif','IPC-2221 external track, 1 oz, ΔT = 10 °C: current vs width',w,[(I,'I (A)',G.C['b'])],'track width (mm)','A',marks=[(0.3,'branch to R34 / TP17'),(1.0,'PYRO_ARMED_12V main')],readout=lambda i:'%.2f mm -> %.2f A'%(w[i],I[i]))
e=views('neck','board1',['R34','TP17'],[A12],co=[dict(ref='R34',text='R34 (330k divider): 0.3 mm branch'),dict(ref='TP17',text='TP17 (PYRO_ARMED_12V test point)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** PYRO_ARMED_12V (green) runs 1.0 mm, then necks down to 0.3 mm for the low-current branch to R34 (330 kΩ sense divider) and TP17.',d3='**Board 1 3D.**'))
note('PCB Layout/Neck-down',e+[('neckdown_current_capacity.gif','**GIF.** $I=0.048\\,\\Delta T^{0.44}A^{0.725}$ (A in mil², 1 oz): the 0.3 mm neck only carries the µA sense current.')],'assets neck_*, neckdown_current_capacity; Board 1 pcb/3d')
# 7 netclass
G.bars('netclass_board1_widths.gif','Board 1 netclasses: default track width (mm)',['Default','Power','HiCurrent'],grow([0.2,0.25,0.5],10),['']*9+['Power: 5V_SYS, 3V3_D/A, VSYS...; HiCurrent: pyro 12 V paths'],ylabel='mm',fmt='{:.2f}')
e=views('netcls','board1',['R_PYRO1','R_PYRO2'],[A12,'5V_SYS'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω): HiCurrent nets'),dict(ref='R_PYRO2',text='R_PYRO2 (4.7 Ω)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** PYRO_ARMED_12V (green, HiCurrent class) and 5V_SYS (magenta, Power class) get wider default tracks than signals.',d3='**Board 1 3D.**'))
note('PCB Layout/Netclass',e+[('netclass_board1_widths.gif','**GIF.** The three Board 1 netclasses and their track widths (clearance 0.15/0.15/0.20 mm).')],'assets netcls_*, netclass_board1_widths; Board 1 pcb/3d')
# 8 pad size
G.bars('pad_sizes_board1.gif','Pad area on Board 1 footprints (mm²)',['U2 BMI088 LGA','R1 0603','C17 1206','D1 SMA','R_PYRO1 2512'],grow([0.25*0.675,0.8*0.95,1.8*1.15,1.8*2.5,1.225*3.35],12),['']*11+['bigger parts and higher current get bigger pads'],ylabel='mm²',fmt='{:.2f}')
e=views('pad','board1',['R_PYRO1','C51'],[],co=[dict(ref='R_PYRO1',text='R_PYRO1 (2512): 1.225 x 3.35 mm pads'),dict(ref='C51',text='C51 (0603 cap): small pads')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Pad sizes side by side: R_PYRO1 (4.7 Ω 2512) vs a nearby 0603 part.',d3='**Board 1 3D.**'))
note('PCB Layout/Pad size',e+[('pad_sizes_board1.gif','**GIF.** Pad areas taken from the real Board 1 footprints.')],'assets pad_*, pad_sizes_board1; Board 1 pcb/3d')
# 9 placement by noise
bb=d1['bbox']; zones=[('noisy power',['U8','U9','U11','L_BOOST1'],'#FF8A65'),('pyro high current',['R_PYRO1','R_PYRO3','Q11','Q13'],'#F06292'),('digital MCU',['A1'],'#4FC3F7'),('quiet sensors',['U2','U3','U4','U5'],'#81C784'),('RF',['U6','J_GPS1'],'#FFD54F')]
img=rtlib.pcb_raster('board1',[bb[0],bb[1],bb[2],bb[3]],ppm=8)
fig,ax=G.fig_(3.8,6.6)
def up(f):
    ax.cla(); ax.axis('off'); ax.imshow(img,extent=[bb[0],bb[2],bb[3],bb[1]])
    for t,rs,c in zones[:min(len(zones),f//3+1)]:
        xs=[d1['parts'][r]['x'] for r in rs]; ys=[d1['parts'][r]['y'] for r in rs]
        ax.add_patch(plt.Rectangle((min(xs)-4,min(ys)-4),max(xs)-min(xs)+8,max(ys)-min(ys)+8,fc=c,alpha=.25,ec=c,lw=2)); ax.text(min(xs)-3,min(ys)-5,t,color=c,fontsize=7,weight='bold')
    ax.set_title('Board 1 placement by noise class',fontsize=9)
G.save('placement_noise_board1.gif',fig,up,3*len(zones)+4,fps=3)
note('PCB Layout/Placement by noise and function',[('placement_noise_board1.gif','**Board 1 GIF.** Blocks shaded on the real layout: power U8/U9/U11 (charger, boost, buck), pyro R_PYRO/Q11-Q14, MCU A1 (Teensy 4.1), sensors U2-U5, RF U6 (MAX-M10S).')]+views('place','board1',['U5','R_PYRO1'],[],co=[dict(ref='U5',text='U5 (MMC5983MA mag): kept away from pyro current'),dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω): pyro limiter')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-005: the pyro limiter was 10.6 mm from U5 (MMC5983MA magnetometer); placement by function separates them.',d3='**Board 1 3D.**')),'assets placement_noise_board1, place_*; Board 1')
# 10 plane splits
def draw(ax,f,n):
    k=f/(n-1); ax.add_patch(plt.Rectangle((0.5,.5),9,4,fc=G.C['a'],alpha=.25))
    if k>.5: ax.add_patch(plt.Rectangle((4.9,.5),.2,4,fc='#0b1220'))
    xs=np.linspace(1,9,60); ax.plot(xs,np.full(60,2.5),color=G.C['b'],lw=3); ax.text(5,4.8,'signal crossing a split: return must detour (big loop)' if k>.5 else 'solid In1 GND: return runs right under the track',ha='center',fontsize=8.5,color=G.FG)
    if k>.5: ax.plot([1,4.8,4.8,5,5.2,5.2,9],[2.3,2.3,0.6,0.6,0.6,2.3,2.3],color='y',lw=1.5,ls='--')
    else: ax.plot([1,9],[2.3,2.3],color='y',lw=1.5,ls='--')
G.scene('plane_split_return.gif','Return current and plane splits',draw,n=14,fps=3,xlim=(0,10),ylim=(0,5.3))
note('PCB Layout/Plane splits',[('plane_split_return.gif','**GIF.** A gap in the reference plane forces the return current around it.')]+views('split','board1',['FB1'],['3V3_A','3V3_D'],co=[dict(ref='FB1',text='FB1 (600 Ω bead): 3V3_D / 3V3_A meet here')],margin=10,sch=False,caps=dict(pcb='**Board 1 PCB.** Board 1 keeps In1 as one GND plane and splits only the supply copper: 3V3_A (magenta) and 3V3_D (green) joined through FB1 (600 Ω bead).',d3='**Board 1 3D.**')),'assets split_*, plane_split_return; Board 1 pcb/3d')
# 11 prepreg and core
th=[('prepreg',0.2104),('core',1.6-2*0.2104-4*0.035),('prepreg',0.2104)]
G.bars('prepreg_core_thickness.gif','JLC04161H-7628 dielectric thicknesses (mm; core ≈ remainder of 1.6 mm)',['top prepreg (7628)','core','bottom prepreg (7628)'],grow([t for _,t in th],10),['']*9+['prepreg = h for the outer-layer microstrip'],ylabel='mm',fmt='{:.3f}')
note('PCB Layout/Prepreg and core',[('prepreg_core_thickness.gif','**GIF.** Prepreg (0.2104 mm) sits between outer copper and the inner planes; the core is the rigid middle. The core value is the 1.6 mm remainder, approximate.')]+views('prepreg','board1',['J_GPS1'],[P('GPS_RF_IN')],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): trace height = prepreg thickness')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** The GPS feed width is set by the 0.2104 mm prepreg between F.Cu and In1.',d3='**Board 1 3D.**')),'assets prepreg_*; Board 1 pcb/3d')
# 12 ref des
cnt={'R':0,'C':0,'U':0,'Q':0,'D':0,'J':0,'TP':0,'other':0}
import re
for r in d1['parts']:
    p=re.match(r'[A-Z]+',r).group(0); p=p if p in cnt else 'other'; cnt[p]+=1
G.bars('refdes_prefix_counts_board1.gif','Board 1 parts by reference designator prefix',list(cnt),grow(list(cnt.values()),10),['']*9+['%d parts total'%len(d1['parts'])],ylabel='parts',fmt='{:.0f}')
e=views('refdes','board1',['U9','C17','L_BOOST1'],[],co=[dict(ref='U9',text='U9 (TPS61088): U = IC'),dict(ref='C17',text='C17 (22 µF): C = capacitor'),dict(ref='L_BOOST1',text='L_BOOST1 (1 µH): L = inductor')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Silk labels U9 (TPS61088), C17 (22 µF), L_BOOST1 (1 µH) match the BOM and schematic.',d3='**Board 1 3D.**'))
note('PCB Layout/Reference designator',e+[('refdes_prefix_counts_board1.gif','**GIF.** Board 1 part count per prefix (R, C, U, Q, D, J, TP...).')],'assets refdes_*; Board 1 pcb/3d')
finish('b05')
