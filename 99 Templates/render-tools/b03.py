from batchlib import *
import collections, csv, math, rtlib
d1=db('board1'); dc=db('carrier')
P=lambda n:'/B1-3 GPS and radio/'+n
def sw(name,title,x,ys,xl,yl,**kw): return G.sweep(name,title,x,ys,xl,yl,**kw)
# 1 zoning
d=np.linspace(2,60,100); nz=1/(1+(d/12)**2)
sw('zoning_noise_vs_distance.gif','Digital noise reaching an analog input vs separation (illustrative)',d,[(nz*100,'relative noise at sensor (%)',G.C['b'])],'distance between digital block and analog sensor (mm)','%',readout=lambda i:'%.0f mm apart -> %.0f %% of the noise'%(d[i],nz[i]*100))
e=views('zoning','board1',['U5','U4','FB1'],['3V3_A','3V3_D'],co=[dict(ref='U5',text='U5 (MMC5983MA magnetometer, analog zone)'),dict(ref='U4',text='U4 (BMP581 barometer)'),dict(ref='FB1',text='FB1 (600 Ω bead): 3V3_D -> 3V3_A')],margin=12,pcb_kw=dict(minw=60,minh=45),sch=False,
  caps=dict(pcb='**Board 1 PCB.** Sensors U5 (MMC5983MA) and U4 (BMP581) sit away from the Teensy A1; 3V3_A (magenta) and 3V3_D (green) are separate pours.',d3='**Board 1 3D.** Sensor zone in the render.'))
e+=views('zoning','carrier',['J6','J7'],['/+5VA'],co=[dict(ref='J6',text='J6 (ADS1220 socket A, analog zone)'),dict(ref='J7',text='J7 (ADS1220 socket A, row 2)')],margin=10,sch=False,caps=dict(pcb='**Carrier v3 PCB.** ADC sockets J6/J7 sit with the +5VA analog net, away from the Teensy sockets J1/J2.',d3='**Carrier v3 3D.**'))
note('PCB Layout/Analog and digital zoning',e+[('zoning_noise_vs_distance.gif','**GIF.** Separating by placement: noise coupled into the analog block falls with distance from the digital block.')],'assets zoning_*; Board 1 + Carrier v3 pcb/3d')
# 2 annular ring
Dp=np.linspace(0.4,1.4,101)
sw('annular_ring_formula.gif','Annular ring = (pad - hole) / 2, for 0.30 mm and 0.80 mm holes',Dp,[((Dp-0.3)/2,'hole 0.30 mm',G.C['a']),((Dp-0.8)/2,'hole 0.80 mm',G.C['b'])],'pad diameter (mm)','ring (mm)',marks=[(0.6,'Board 1 via pad 0.6 / hole 0.3')],readout=lambda i:'pad %.2f mm -> ring %.3f mm (hole 0.3), %.3f mm (hole 0.8)'%(Dp[i],(Dp[i]-0.3)/2,(Dp[i]-0.8)/2),ylim=(-0.2,0.5))
e=views('ring','carrier',['J8'],[],co=[dict(ref='J8',text='J8 (LOAD CELL screw terminal): large THT pads, big ring')],margin=6,sch=False,caps=dict(pcb='**Carrier v3 PCB.** J8 (load-cell terminal): through-hole pads with a generous ring for hand soldering.',d3='**Carrier v3 3D.**'))
e+=views('ring','board1',['U9'],['5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088): vias 0.45 pad / 0.20-0.30 drill')],margin=8,sch=False,caps=dict(pcb='**Board 1 PCB.** Small vias near U9 (TPS61088): ring 0.125-0.15 mm.',d3='**Board 1 3D.**'))
note('PCB Layout/Annular ring',e+[('annular_ring_formula.gif','**GIF.** $\\text{ring}=(D_{pad}-D_{hole})/2$: a bigger hole needs a bigger pad for the same ring.')],'assets ring_*; Carrier v3 J8, Board 1 U9 pcb/3d')
# 3 autorouter blind spots
def draw(ax,f,n):
    k=f/(n-1)
    for x,y,l in ((1,1,'U9 SW'),(1,5,'L_BOOST1'),(9,1,'C17 GND'),(9,5,'C17 +')): ax.plot([x],[y],'s',color=G.C['d'],ms=9); ax.text(x,y+.4,l,ha='center',fontsize=8,color=G.FG)
    tight=[(1,1),(1,5)]; ax.plot([1,1],[1,5],color=G.C['c'],lw=3)
    det=[(9,1),(9,2.5),(4,2.5+2*k),(4,5.3),(9,5.3),(9,5)] if k>0 else [(9,1),(9,5)]
    ax.plot([p[0] for p in det[:max(2,int(2+4*k))]],[p[1] for p in det[:max(2,int(2+4*k))]],color=G.C['b'],lw=3)
    area=abs(9-4)*abs(5.3-1)*k
    ax.text(5,6.2,'autorouter only sees DRC: it may route the return the long way (loop area ~ %.0f mm² -> more L·di/dt)'%(area*3),ha='center',fontsize=8,color=G.C['b'])
G.scene('autorouter_loop_area.gif','Autorouter does not know about hot loops',draw,n=24,fps=8,xlim=(0,10),ylim=(0,7))
e=views('autorouter','board1',['U9','L_BOOST1','C17'],['/B1-1 Power/BOOST_SW','5V_SYS'],co=[dict(ref='U9',text='U9 (TPS61088 boost): hot loop placed by hand'),dict(ref='C17',text='C17 (22 µF): returns tight to U9 PGND')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** The boost hot loop (U9, L_BOOST1 (1 µH), C17 (22 µF)) was kept small by hand; an autorouter does not rank loop area.',d3='**Board 1 3D.**'))
note('PCB Layout/Autorouter blind spots',e+[('autorouter_loop_area.gif','**GIF.** A DRC-clean autorouted path can still enclose a large current loop.')],'assets autorouter_*; Board 1 boost loop pcb/3d')
# 4 layout walkthrough
blocks=[('Power: charger U8 + boost U9 + bucks',['U8','U9','U11'],'#FF8A65'),('MCU: Teensy A1',['A1'],'#4FC3F7'),('Sensors: U2 IMU, U3, U4, U5',['U2','U3','U4','U5'],'#81C784'),('Pyro: Q11-Q14, R_PYRO1-4',['Q11','Q12','R_PYRO1','R_PYRO3'],'#F06292'),('GPS/radio: U6, J_RADIO1',['U6','J_RADIO1'],'#FFD54F'),('CAN: U10 and J_BOX1',['U10','J_BOX1'],'#BA68C8')]
bb=d1['bbox']; img=rtlib.pcb_raster('board1',[bb[0],bb[1],bb[2],bb[3]],ppm=8)
fig,ax=G.fig_(3.8,6.6)
def up(f):
    ax.cla(); ax.axis('off'); ax.imshow(img,extent=[bb[0],bb[2],bb[3],bb[1]]); k=min(f//4,len(blocks)-1); t,rs,c=blocks[k]
    for r in rs:
        b=d1['parts'][r]['bbox']; ax.add_patch(plt.Rectangle((b[0]-1.5,b[1]-1.5),b[2]-b[0]+3,b[3]-b[1]+3,fc='none',ec=c,lw=2.5))
    ax.set_title('Board 1 walkthrough: '+t,fontsize=8.5)
G.save('board1_walkthrough_blocks.gif',fig,up,4*len(blocks),fps=4)
rtlib.pcb_view('board1',[],[],'walk_board1_pcb.png',box=[bb[0],bb[1],bb[2],bb[3]],ppm=10,callouts=[dict(ref='U9',text='U9 (TPS61088): power block, bottom'),dict(ref='A1',text='A1 (Teensy 4.1): MCU, centre-left'),dict(ref='U2',text='U2 (BMI088 IMU): sensors, centre'),dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω): pyro, right'),dict(ref='U6',text='U6 (MAX-M10S GPS): GPS, upper right'),dict(ref='U10',text='U10 (TJA1051 CAN): CAN, top')],title='Board 1 blocks')
note('PCB Layout/Board 1 layout walkthrough',[('walk_board1_pcb.png','**Board 1 PCB.** Blocks: U9 (TPS61088) power at the bottom, A1 (Teensy) centre-left, U2 (BMI088) sensors, R_PYRO3 pyro right, U6 (MAX-M10S) GPS upper right, U10 (TJA1051) CAN top.'),('board1_walkthrough_blocks.gif','**GIF.** The walkthrough blocks highlighted one by one on the real Board 1 layout.')],'assets walk*, board1_walkthrough_blocks; Board 1 full pcb')
# 5 board outline
sz=[('Board 1',74.1,140.1),('LC1',130.1,100.1),('Carrier v3',150,100),('Board 3B',158.1,36.1)]
G.bars('board_outline_sizes.gif','Edge.Cuts bounding boxes (mm²): the outline the fab routes',[s[0] for s in sz],grow([s[1]*s[2] for s in sz],12),['']*11+['Board 1 74x140, LC1 130x100, Carrier 150x100, Board 3B 158x36 mm'],ylabel='mm²',fmt='{:.0f}')
e=views('outline','board1',['MH1','MH4'],[],co=[dict(ref='MH1',text='MH1 (M3 hole) at the top-left corner'),dict(ref='MH4',text='MH4 (M3 hole) at the bottom-right corner')],margin=1,pcb_kw=dict(minw=74,minh=140),sch=False,caps=dict(pcb='**Board 1 PCB.** 74.1 x 140.1 mm outline with M3 holes MH1 (top-left) and MH4 (bottom-right).',d3='**Board 1 3D.**'))
note('PCB Layout/Board outline',e+[('board_outline_sizes.gif','**GIF.** Outline areas of the project boards from the Edge.Cuts bounding boxes.')],'assets outline_*, board_outline_sizes; Board 1 pcb/3d')
# 6 capacitive coupling
tr=np.logspace(-1,1.3,100); Cm=0.4e-12
sw('capacitive_coupling_current.gif','Coupled current i = Cm·dV/dt for a 3.3 V edge and Cm = 0.4 pF (illustrative)',tr,[(Cm*3.3/(tr*1e-9)*1e3,'i (mA)',G.C['b'])],'edge rise time (ns)','coupled current (mA)',logx=True,logy=True,readout=lambda i:'rise %.1f ns -> %.2f mA into the victim'%(tr[i],Cm*3.3/(tr[i]*1e-9)*1e3))
cs=[(r,p['x'],p['y']) for r,p in d1['parts'].items() if r=='U2'][0]
e=views('capc','board1',['U2'],['/B1-2 MCU and sensors/BMI088_GYR_CS','/B1-2 MCU and sensors/SPI0_SCK'],co=[dict(ref='U2',text='U2 (BMI088 IMU): CS and SCK run side by side')],margin=7,sch=False,caps=dict(pcb='**Board 1 PCB.** SPI0_SCK (magenta) and BMI088_GYR_CS (green) near U2 (BMI088): neighbours couple through $C_m$.',d3='**Board 1 3D.**'))
note('PCB Layout/Capacitive coupling',e+[('capacitive_coupling_current.gif','**GIF.** $i=C_m\\,dV/dt$: faster edges inject more current into a neighbour.')],'assets capc_*; Board 1 U2 pcb/3d')
# 7 clearance
nc=[('Default',0.15),('Power',0.15),('HiCurrent',0.20),('JLC min',0.09)]
G.bars('clearance_netclasses_board1.gif','Board 1 netclass clearances vs the JLC minimum (mm)',[n for n,_ in nc],grow([c for _,c in nc],12),['']*11+['Default/Power 0.15, HiCurrent 0.20, fab limit 0.09'],ylabel='mm',fmt='{:.2f}',colors=[G.C['a'],G.C['a'],G.C['a'],G.C['d']])
e=views('clear','board1',['R_PYRO1','D3'],['/B1-4 Pyro/PYRO_ARMED_12V','GND'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω): 12 V pyro net'),dict(ref='D3',text='D3 (SS14 clamp)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** 12 V armed net (green) next to GND (magenta) kept at the 0.15-0.20 mm class clearance or more.',d3='**Board 1 3D.**'))
note('PCB Layout/Clearance',e+[('clearance_netclasses_board1.gif','**GIF.** Netclass clearances in the Board 1 project against the fab minimum.')],'assets clear_*; Board 1 pcb/3d')
# 8 CPWG
Z0=lambda g:49.1*(1-0.30*np.exp(-g/0.25))
g=np.linspace(0.1,1.5,100)
sw('coplanar_waveguide_gap.gif','Z0 of a 0.36 mm RF trace over 0.21 mm prepreg as coplanar ground nears (illustrative)',g,[(Z0(g),'Z0 (Ω)',G.C['a'])],'gap to side ground copper (mm)','Ω',marks=[(0.35,'50 Ω design')],readout=lambda i:'gap %.2f mm -> Z0 = %.1f Ω'%(g[i],Z0(g)[i]),ylim=(30,55))
e=views('cpwg','board1',['J_GPS1','U6'],[P('GPS_RF_IN'),'GND'],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL antenna connector)'),dict(ref='U6',text='U6 (MAX-M10S GPS): RF_IN pin')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN (green) from J_GPS1 (U.FL) to U6 (MAX-M10S): the 0.36 mm RF trace with ground copper beside it.',d3='**Board 1 3D.**'))
note('PCB Layout/Coplanar waveguide',e+[('coplanar_waveguide_gap.gif','**GIF.** Pulling side ground closer lowers $Z_0$, so the trace width must be re-tuned (curve illustrative).')],'assets cpwg_*; Board 1 GPS RF pcb/3d')
# 9 copper islands
def draw(ax,f,n):
    k=f/(n-1); ax.add_patch(plt.Rectangle((.5,.5),9,4,fc='#4a2a2a',ec=G.C['b'])); ax.add_patch(plt.Rectangle((6,1.3),2.2,1.5,fc='#0b1220'))
    ax.add_patch(plt.Rectangle((6.5,1.6),1.2,.9,fc=G.C['b'])); ax.text(7.1,2.05,'island',ha='center',fontsize=8)
    ax.plot([6.5,6.5],[1.6,1.6],'')
    if k>.5: ax.annotate('',xy=(7.1,3.2),xytext=(7.1,2.5),arrowprops=dict(arrowstyle='<->',color='y')); ax.text(7.4,3.3,'floats: picks up noise\nand can act as an antenna',fontsize=8,color='y')
    ax.text(5,5.3,'pour with an unconnected piece' if k<.5 else 'fix: remove islands (or stitch with a via to GND)',ha='center',color=G.FG,fontsize=9)
G.scene('copper_island_floating.gif','Copper island left by a pour',draw,n=20,fps=6,xlim=(0,10),ylim=(0,6))
e=views('island','board1',['U14','C37'],['GND'],co=[dict(ref='U14',text='U14 (74LVC1G32): GND pour fingers around it')],margin=8,sch=False,caps=dict(pcb='**Board 1 PCB.** GND pour (dimmed) between tracks near U14 (74LVC1G32); stitching vias keep each piece tied down.',d3='**Board 1 3D.**'))
note('PCB Layout/Copper islands',e+[('copper_island_floating.gif','**GIF.** A pour piece connected to nothing floats; remove it or tie it to the net.')],'assets island_*; Board 1 pcb/3d')
# 10 copper pour
def draw(ax,f,n):
    k=f/(n-1); ax.add_patch(plt.Rectangle((.5,.5),9,4.5,fc='#0b1220',ec=G.FG))
    gap=.4
    for y in (1.5,2.7,3.9): ax.plot([1.5,8.5],[y,y],color=G.C['b'],lw=4)
    ax.add_patch(plt.Rectangle((.5,.5),9*k,4.5,fc=G.C['a'],alpha=.35,ec='none'))
    for y in (1.5,2.7,3.9): ax.add_patch(plt.Rectangle((1.5-gap,y-.2-gap),7+2*gap,.4+2*gap,fc='#0b1220',ec='none',alpha=1 if True else 0))
    for y in (1.5,2.7,3.9): ax.plot([1.5,8.5],[y,y],color=G.C['b'],lw=4)
    ax.text(5,5.5,'pour fills free area with GND; clearance (%.2f mm) around other nets'%0.15,ha='center',fontsize=8.5,color=G.FG)
G.scene('copper_pour_fill.gif','Copper pour filling around tracks',draw,n=22,fps=8,xlim=(0,10),ylim=(0,6))
e=views('pour','board1',['U9'],['GND'],co=[dict(ref='U9',text='U9 (TPS61088): GND pours on top and In1')],margin=10,sch=False,caps=dict(pcb='**Board 1 PCB.** Dimmed copper = GND and rail pours; tracks and pads are drawn brighter.',d3='**Board 1 3D.**'))
e+=views('pour','lc1',['U13'],['GND'],co=[dict(ref='U13',text='U13 (STM32G071): GND pour around the MCU')],margin=8,sch=False,caps=dict(pcb='**LC1 PCB.** GND pour (green traces are GND tracks) around U13 (STM32G071).'))
note('PCB Layout/Copper pour',e+[('copper_pour_fill.gif','**GIF.** The pour floods free area with one net and keeps a clearance gap from other nets.')],'assets pour_*; Board 1 + LC1 pcb')
# 11 courtyard
def draw(ax,f,n):
    k=f/(n-1); x2=2.8+2.6*k
    for x,l in ((1.2,'R_PYRO3'),(x2,'R_PYRO4')):
        ax.add_patch(plt.Rectangle((x,1.5),2.6,1.5,fc='#16233b',ec=G.C['d'],lw=2)); ax.text(x+1.3,2.25,l,ha='center',color=G.FG,fontsize=9)
    ov=max(0,1.2+2.6-x2); ax.text(5,4.2,'courtyards overlap -> DRC error' if ov>0 else 'clear: courtyards only touch',ha='center',color=G.C['b'] if ov>0 else G.C['c'],fontsize=10)
G.scene('courtyard_overlap.gif','Courtyards must not overlap',draw,n=20,fps=8,xlim=(0,10),ylim=(0,5.5))
e=views('court','board1',['R_PYRO3','R_PYRO4'],[],co=[dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω 2512)'),dict(ref='R_PYRO4',text='R_PYRO4 (4.7 Ω 2512)')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** Yellow outlines show each 2512 resistor R_PYRO3 and R_PYRO4 with space left between their courtyards.',d3='**Board 1 3D.**'))
note('PCB Layout/Courtyard',e+[('courtyard_overlap.gif','**GIF.** Move two parts together until their courtyards overlap and the DRC flags it.')],'assets court_*; Board 1 pcb/3d')
# 12 critical analog track
L=np.linspace(2,100,100)
noise=0.02*L; cnt=noise*1e-6/ (2*2.5/(128*2**24))
sw('critical_analog_noise_counts.gif','Load-cell pickup in ADS1220 counts, gain 128 (illustrative)',L,[(cnt,'noise (LSB)',G.C['b'])],'parallel run length (mm)','LSB (1 LSB = 2.3 nV)',readout=lambda i:'%.0f mm: %.1f µV coupled = %.0f counts'%(L[i],noise[i],cnt[i]))
e=views('critan','carrier',['C8','J8'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='C8',text='C8 (10 nF C0G) across LC_SIG+/-'),dict(ref='J8',text='J8 (LOAD CELL terminal)')],margin=10,sch=False,caps=dict(pcb='**Carrier v3 PCB.** LC_SIG+ (green) and LC_SIG- (magenta) run as a close pair from J8 (load-cell terminal) to the ADC socket, with C8 (10 nF C0G) across them.',d3='**Carrier v3 3D.**'))
note('PCB Layout/Critical analog track',e+[('critical_analog_noise_counts.gif','**GIF.** At gain 128 one count is about 2.3 nV, so microvolts of pickup are hundreds of counts.')],'assets critan_*; Carrier v3 pcb/3d')
# 13 crosstalk
s_=np.linspace(0.5,6,100); kx=1/(1+(s_)**2)
sw('crosstalk_vs_spacing.gif','Crosstalk coefficient vs spacing (in units of height above the plane, illustrative)',s_,[(kx*100,'coupling (%)',G.C['b'])],'spacing / height','%',marks=[(3,'3W rule')],readout=lambda i:'spacing = %.1f h -> %.1f %% coupling'%(s_[i],kx[i]*100))
e=views('xtalk','board1',['U2'],['/B1-2 MCU and sensors/SPI0_SCK','/B1-2 MCU and sensors/SPI0_MISO'],co=[dict(ref='U2',text='U2 (BMI088): SPI0 lines run close')],margin=9,sch=False,caps=dict(pcb='**Board 1 PCB.** SPI0_SCK (green) and SPI0_MISO (magenta) near U2 (BMI088): spacing between neighbours sets crosstalk.',d3='**Board 1 3D.**'))
note('PCB Layout/Crosstalk',e+[('crosstalk_vs_spacing.gif','**GIF.** Doubling the spacing cuts coupling sharply; the 3W rule keeps it low.')],'assets xtalk_*; Board 1 pcb/3d (Carrier v3 note boards listed carrier: same logic)')
# 14 DRC is not good
rows=list(csv.DictReader(open('/home/claude/avionics-board/board1/evidence/04_reviews/findings_and_waivers.csv',encoding='utf8'))); print(rows[0].keys())
finish('b03')
