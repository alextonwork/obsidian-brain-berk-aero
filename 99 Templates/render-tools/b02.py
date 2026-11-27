from batchlib import *
import collections, math, csv, rtlib
from scipy.spatial import cKDTree
d1=db('board1')
# ---------- 1 BOM
cnt=collections.Counter(); 
for r,p in d1['parts'].items():
    if r.startswith(('TP','MH','LOGO','H')) and not r.startswith('HOLD'): continue
    cnt[p['val'].split(' (')[0][:22]]+=1
top=cnt.most_common(8); labs=[t[0] for t in top]; vals=[t[1] for t in top]
G.bars('bom_board1_top_lines.gif','Board 1 BOM: the 8 lines with the most parts (qty)',labs,grow(vals,14),['']*13+['%d parts on %d BOM lines'%(sum(cnt.values()),len(cnt))],ylabel='quantity',fmt='{:.0f}')
e=views('bom','board1',['R_PYRO1','C17','U9','Q11'],[],co=[dict(ref='R_PYRO1',text='R_PYRO1-4 (4.7 Ω 2512): qty 4, one BOM line'),dict(ref='C17',text='C17,C18,C19,C27,C29 (22 µF 16 V): qty 5'),dict(ref='U9',text='U9 (TPS61088): qty 1'),dict(ref='Q11',text='Q11,Q13 (AO3400A ARM): qty 2')],margin=4,pcb_kw=dict(minw=50,minh=50),sch=False,
  caps=dict(pcb='**Board 1 PCB.** One BOM line groups identical parts: R_PYRO1-R_PYRO4 (4.7 Ω) share a line with qty 4.',d3='**Board 1 3D.** Same parts in the render.'))
note('Fabrication and assembly/BOM',e+[('bom_board1_top_lines.gif','**GIF.** Board 1 BOM lines ranked by quantity (counted from the PCB; 100 nF and 10 µF lines lead).')],'assets bom_*; Board 1 pcb/3d (BOM counted from PCB file)')
# ---------- 2 Black pad
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((0.5,0.5),9,1.2,fc='#b87333',ec='none')); ax.text(.7,1.1,'Cu',color='w',fontsize=9)
    ax.add_patch(plt.Rectangle((0.5,1.7),9,1.4,fc='#9e9e9e',ec='none')); ax.text(.7,2.4,'Ni (3-6 µm)',color='k',fontsize=9)
    ax.add_patch(plt.Rectangle((0.5,3.1),9,0.18,fc='#ffd54f',ec='none')); ax.text(9.4,3.65,'Au 0.05-0.1 µm',color='#ffd54f',fontsize=9,ha='right')
    rng=np.random.RandomState(3)
    for i in range(24):
        x=0.8+i*0.36; hh=k*(0.3+0.9*rng.rand()); ax.add_patch(plt.Polygon([[x,3.1],[x+.12,3.1],[x+.06,3.1-hh]],fc='#212121',ec='none'))
    ax.text(5,4.8,'immersion Au attacks Ni: spikes grow  ->  %s'%('brittle black P-rich layer' if k>.7 else 'corrosion building'),ha='center',color=G.FG,fontsize=9)
    ax.text(5,5.5,'solder wets Au, cannot bond to the corroded Ni = black pad',ha='center',color=G.C['b'],fontsize=8.5)
G.scene('black_pad_ni_corrosion.gif','Black pad: over-corroded nickel under the gold',draw,n=30,fps=10,xlim=(0,10),ylim=(0,6.2))
e=views('blackpad','board1',['U8'],[],co=[dict(ref='U8',text='U8 (BQ25622 WQFN-HR, fine-pitch ENIG pads)')],margin=5,
  caps=dict(pcb='**Board 1 PCB.** U8 (BQ25622 charger, 0.4 mm class WQFN) has many small ENIG pads; a black pad here would show up as a cold joint on one pin.',sch='**Board 1 schematic.** U8 (BQ25622).',d3='**Board 1 3D.** U8 and its neighbours.'))
note('Fabrication and assembly/Black pad',e+[('black_pad_ni_corrosion.gif','**GIF.** Stack of ENIG (Cu, Ni, Au) and how nickel corrosion spikes form under the thin gold layer.')],'assets blackpad_*; Board 1 U8 pcb/sch/3d')
# ---------- 3 CAF (closest different-net via pair on Board 1)
V=[(v['x'],v['y'],v['net'],v['d'],v['drill']) for v in d1['vias']]
T=cKDTree([(a[0],a[1]) for a in V]); best=None
for i,(x,y,n,dd,dr) in enumerate(V):
    for j in T.query_ball_point((x,y),3.0):
        if j>i and V[j][2]!=n:
            gap=math.hypot(x-V[j][0],y-V[j][1])-dr/2-V[j][4]/2   # hole wall to hole wall
            if best is None or gap<best[0]: best=(gap,i,j)
gap,i,j=best; a,b=V[i],V[j]; print('CAF pair',gap,a,b)
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((0.3,1.2),9.4,2.6,fc='#33402e',ec='none'))
    for y in np.linspace(1.5,3.5,5): ax.plot([0.3,9.7],[y,y],color='#8aa37a',lw=.8,alpha=.5)
    ax.add_patch(plt.Rectangle((1.5,0.8),0.7,3.4,fc='#b87333')); ax.add_patch(plt.Rectangle((7.8,0.8),0.7,3.4,fc='#b87333'))
    ax.text(1.85,4.5,'via A\n(+V)',ha='center',color=G.C['b'],fontsize=8.5); ax.text(8.15,4.5,'via B\n(GND)',ha='center',color=G.C['a'],fontsize=8.5)
    x1=8.0-(8.0-2.2)*k; ax.plot([8.0,x1],[2.5,2.5],color='#ffb300',lw=3,solid_capstyle='round')
    ax.text(5,5.4,'bias + humidity: copper salts grow along the glass fibre toward the anode',ha='center',fontsize=8.5,color=G.FG)
    ax.text(5,0.3,'filament length %.0f %% of the gap; short when it reaches via A'%(100*k),ha='center',fontsize=8.5,color=G.C['d'])
G.scene('caf_filament_growth.gif','Conductive anodic filament between two vias',draw,n=30,fps=10,xlim=(0,10),ylim=(0,6))
mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
pcb_view('board1',[],[a[2],b[2]],'caf_board1_pcb.png',box=[mx-9,my-6,mx+9,my+6],callouts=[dict(xy=(a[0],a[1]),text='via on %s'%a[2].split('/')[-1],side='L'),dict(xy=(b[0],b[1]),text='via on %s: hole wall gap %.2f mm'%(b[2].split('/')[-1],gap),side='R')],title='Board 1 PCB: closest pair of vias on different nets')
note('Fabrication and assembly/Conductive anodic filament',[('caf_board1_pcb.png','**Board 1 PCB.** Closest via pair on different nets: hole-wall gap %.2f mm (JLC rule: via hole-to-hole $\\ge 0.2$ mm). Both nets highlighted.'%gap),('caf_filament_growth.gif','**GIF.** A CAF filament grows along a glass fibre from cathode via to anode via under bias and humidity until it shorts them.')],'assets caf_*; Board 1 closest via pair (computed)')
# ---------- 4 Drill file
dr=collections.Counter(round(v['drill'],2) for v in d1['vias']); ks=sorted(dr)
G.bars('drill_file_via_sizes.gif','Board 1 via drill sizes in the Excellon file (qty)',['%.2f mm'%k for k in ks],grow([dr[k] for k in ks],12),['']*11+['plated via drills, from the PCB file'],ylabel='holes',fmt='{:.0f}')
e=views('drill','board1',['MH4','TP10'],[],co=[dict(ref='MH4',text='MH4 (M3 mounting hole, NPTH)'),dict(ref='TP10',text='TP10 (test point pad)')],margin=6,sch=False,
  caps=dict(pcb='**Board 1 PCB.** MH4 (M3 mounting hole) is non-plated; vias and pads like TP10 are plated, so they go in different drill sections.',d3='**Board 1 3D.** MH4 and TP10.'))
note('Fabrication and assembly/Drill file',e+[('drill_file_via_sizes.gif','**GIF.** The drill file groups holes by diameter and plating; this is the via part for Board 1.')],'assets drill_*; Board 1 pcb/3d')
# ---------- 5 ENIG
def draw(ax,f,n):
    k=f/(n-1); ni=1.3*min(1,k*2); au=0.18*max(0,min(1,(k-.55)*2.2))
    ax.add_patch(plt.Rectangle((0.5,0.5),9,1.2,fc='#b87333')); ax.text(.7,1.1,'Cu pad',color='w',fontsize=9)
    ax.add_patch(plt.Rectangle((0.5,1.7),9,ni,fc='#9e9e9e'))
    ax.add_patch(plt.Rectangle((0.5,1.7+ni),9,au,fc='#ffd54f'))
    ax.text(5,4.6,'step 1: electroless Ni 3-6 µm' if k<.55 else 'step 2: immersion Au 0.05-0.1 µm (protects Ni)',ha='center',color=G.FG,fontsize=9)
    ax.text(5,5.4,'result: flat, solderable pad that is good for fine pitch',ha='center',color=G.C['c'],fontsize=8.5)
G.scene('enig_plating_steps.gif','ENIG finish built up on a copper pad',draw,n=30,fps=10,xlim=(0,10),ylim=(0,6))
e=views('enig','board1',['U4','U5'],[],co=[dict(ref='U4',text='U4 (BMP581 barometer, 2x2 mm LGA)'),dict(ref='U5',text='U5 (MMC5983MA magnetometer, 3x3 mm LGA)')],margin=6,
  caps=dict(pcb='**Board 1 PCB.** LGA sensors U4 (BMP581) and U5 (MMC5983MA) need flat pads, so Board 1 uses ENIG.',sch='**Board 1 schematic.** U4/U5 sheet region.',d3='**Board 1 3D.** U4 and U5.'))
note('Fabrication and assembly/ENIG',e+[('enig_plating_steps.gif','**GIF.** ENIG = electroless nickel then a very thin immersion gold coat.')],'assets enig_*; Board 1 U4/U5 pcb/sch/3d')
# ---------- 6 ECM
def draw(ax,f,n):
    k=f/(n-1); ax.add_patch(plt.Rectangle((0.3,1.5),9.4,2.2,fc='#2c3b2a')); ax.add_patch(plt.Rectangle((1.3,3.7),1.2,.45,fc='#b87333')); ax.add_patch(plt.Rectangle((7.5,3.7),1.2,.45,fc='#b87333'))
    ax.text(1.9,4.6,'anode +',ha='center',color=G.C['b'],fontsize=9); ax.text(8.1,4.6,'cathode -',ha='center',color=G.C['a'],fontsize=9)
    rng=np.random.RandomState(1)
    for b_ in range(5):
        x=8.1; y=3.7; pts=[(x,y)]
        for s in range(int(30*k)): x-=0.18*(1+0.3*rng.rand()); y+=0.09*(rng.rand()-.35)+0.0; y=max(3.75,min(4.1,y)); pts.append((x,y))
        ax.plot([p[0] for p in pts],[p[1]+.1*b_ for p in pts],color='#ffb300',lw=1.3)
    ax.text(5,5.4,'surface moisture + ionic residue + bias: dendrites grow cathode -> anode (across the surface)',ha='center',fontsize=8.3,color=G.FG)
G.scene('ecm_dendrite_growth.gif','Electrochemical migration across a board surface',draw,n=30,fps=10,xlim=(0,10),ylim=(0,6))
e=views('ecm','board1',['R_PYRO1','C47'],['/B1-4 Pyro/PYRO_ARMED_12V','GND'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω 2512) on the 12 V armed net'),dict(ref='C47',text='C47 (10 µF 25 V): 12 V armed net next to GND')],margin=5,sch=False,
  caps=dict(pcb='**Board 1 PCB.** The 12 V armed pyro net (green) runs close to GND (magenta): the highest-voltage surface gap on the board.',d3='**Board 1 3D.** Same area in the render.'))
note('Fabrication and assembly/Electrochemical migration',e+[('ecm_dendrite_growth.gif','**GIF.** Dendrites grow from cathode to anode across a contaminated, damp surface and can bridge the gap.')],'assets ecm_*; Board 1 12 V armed net pcb/3d')
# ---------- 7 FR-4
Tt=np.linspace(20,200,181); E=np.where(Tt<135,1.0-0.0015*(Tt-20),0.83*np.exp(-(Tt-135)/18)+0.03)
G.sweep('fr4_modulus_vs_temperature.gif','FR-4 stiffness vs temperature: it softens near Tg (≈135 °C, illustrative)',Tt,[(E,'relative modulus',G.C['a'])],'temperature (°C)','modulus (relative)',marks=[(135,'Tg ~135 °C'),(85,'85 °C max (X5R)')],
  readout=lambda i:'T = %.0f °C  stiffness %.0f %%'%(Tt[i],100*E[i]),ylim=(0,1.1))
e=views('fr4','board1',['A1','J_USB1'],[],co=[dict(ref='A1',text='A1 (Teensy 4.1 socket)'),dict(ref='J_USB1',text='J_USB1 (USB-C charge connector)')],margin=2,pcb_kw=dict(minw=70,minh=140),sch=False,
  caps=dict(pcb='**Board 1 PCB.** The whole 74 x 140 mm board is 4 layers of FR-4, 1.6 mm thick (JLC04161H-7628 stackup).',d3='**Board 1 3D.** Green solder mask over FR-4.'))
note('Fabrication and assembly/FR-4',e+[('fr4_modulus_vs_temperature.gif','**GIF.** FR-4 softens quickly above its glass transition $T_g$; keep reflow time above it short.')],'assets fr4_*; Board 1 full board pcb/3d')
# ---------- 8 Gerber (real layers around U9)
ensure_layers('board1',('F.Cu','B.Cu','F.SilkS','B.SilkS','Edge.Cuts'))
u=d1['parts']['U9']; box=[u['x']-14,u['y']-9,u['x']+14,u['y']+9]
import matplotlib.pyplot as plt2
layers=[('F.Cu','F.Cu (top copper)'),('B.Cu','B.Cu (bottom copper)'),('F.SilkS','F.SilkS (silkscreen)'),('Edge.Cuts','Edge.Cuts (outline)')]
rasters={}
for L,_ in layers:
    a=rtlib._colorize(rtlib._crop_svg_to_png(rtlib._svg_path('board1',L),box,20),None); rasters[L]=a
fig,ax=G.fig_(6.4,4.0)
def up(f):
    ax.cla(); ax.axis('off'); k=min(f//6,3); ax.set_facecolor('#001023')
    img=np.zeros(rasters['F.Cu'].shape+(3,))+np.array(NAVY)/255.0
    have=[l[0] for l in layers[:k+1]]
    for L in ('B.Cu','F.Cu','F.SilkS','Edge.Cuts'):
        if L in have:
            col=np.array(COL[L])/255.0; a=rasters[L][...,None]*(0.55 if (L=='B.Cu' and 'F.Cu' in have) else 1.0); img=img*(1-a)+col*a
    ax.imshow(img,extent=[box[0],box[2],box[3],box[1]]); ax.set_title('Gerber layers: '+' + '.join(l[0] for l in layers[:k+1]),fontsize=9); ax.text(box[0]+.5,box[3]-.6,layers[k][1]+' (U9 area)',color='#FFD400',fontsize=9)
G.save('gerber_layers_stack_u9.gif',fig,up,24,fps=3)
e=views('gerber','board1',['U9'],[],co=[dict(ref='U9',text='U9 (TPS61088 boost converter)')],margin=8,sch=False,d3=False,
  caps=dict(pcb='**Board 1 PCB.** All layers shown together; each one becomes its own Gerber file (F_Cu, B_Cu, F_Silkscreen, Edge_Cuts...).'))
note('Fabrication and assembly/Gerber files',e+[('gerber_layers_stack_u9.gif','**GIF.** Real Board 1 layers around U9 (TPS61088) added one Gerber file at a time.')],'assets gerber_*; Board 1 U9 area (real layers from the PCB)')
# ---------- 9 HASL
def draw(ax,f,n):
    k=f/(n-1)
    for i,(x,lab,dome) in enumerate(((2.5,'HASL pad',True),(7.5,'ENIG pad',False))):
        ax.add_patch(plt.Rectangle((x-1.5,0.8),3,.6,fc='#b87333'))
        if dome: xs=np.linspace(x-1.5,x+1.5,40); ax.fill_between(xs,1.4,1.4+0.7*np.sqrt(np.clip(1-((xs-x)/1.5)**2,0,1)),color='#cfd8dc')
        else: ax.add_patch(plt.Rectangle((x-1.5,1.4),3,.12,fc='#ffd54f'))
        ax.text(x,.3,lab,ha='center',color=G.FG,fontsize=9)
        top=2.1 if dome else 1.52; yy=top+ (1-k)*2.0
        ax.add_patch(plt.Rectangle((x-1.1,yy),2.2,.35,fc='#455a64',ec='w'))
        ax.text(x,yy+.6,'part lead',ha='center',fontsize=8,color=G.FG)
    ax.text(5,5.5,'HASL dome is uneven (coplanarity); fine for 0.1 in headers',ha='center',fontsize=8.7,color=G.C['d'])
G.scene('hasl_vs_enig_pad_profile.gif','Pad profile after HASL vs ENIG',draw,n=26,fps=10,xlim=(0,10),ylim=(0,6))
e=views('hasl','carrier',['J6'],[],co=[dict(ref='J6',text='J6 (ADS1220 socket, 8-pin 2.54 mm header)')],margin=8,sch=False,
  caps=dict(pcb='**Carrier v3 PCB.** J6 (2.54 mm pitch socket): big pads and holes that suit leaded HASL.',d3='**Carrier v3 3D.** J6 and its neighbours.'))
note('Fabrication and assembly/HASL',e+[('hasl_vs_enig_pad_profile.gif','**GIF.** A HASL pad is domed, ENIG is flat: HASL is fine for through-hole and coarse pitch, not for fine-pitch parts.')],'assets hasl_*; Carrier v3 J6 pcb/3d')
# ---------- 10 Hand soldering
tt=np.linspace(0,8,161); Tj=25+(330-25)*(1-np.exp(-tt/1.2))
G.timeseries('hand_solder_joint_temperature.gif','Hand solder: joint temperature with a 330 °C tip (illustrative)',tt,[(Tj,'pad temperature',G.C['b'])],xlabel='contact time (s)',ylabel='°C',hlines=[(217,'217 °C (SAC305 melts)',G.C['c']),(183,'183 °C (Sn63/Pb37 melts)',G.C['a'])],vlines=[(3,'~3 s limit',G.C['d'])],readout=lambda i:'t = %.1f s   T = %.0f °C'%(tt[i],Tj[i]))
e=views('handsolder','carrier',['J8','J11'],[],co=[dict(ref='J8',text='J8 (LOAD CELL screw terminal)'),dict(ref='J11',text='J11 (PRESSURE screw terminal)')],margin=6,sch=False,
  caps=dict(pcb='**Carrier v3 PCB.** J8 (load-cell terminal) and J11 (pressure terminal): all through-hole, made to be hand-soldered.',d3='**Carrier v3 3D.** J8 and J11.'))
note('Fabrication and assembly/Hand soldering',e+[('hand_solder_joint_temperature.gif','**GIF.** The pad passes the solder melting point in about a second; hold time should stay near 3 s.')],'assets handsolder_*; Carrier v3 J8/J11 pcb/3d')
files=finish('b02')
