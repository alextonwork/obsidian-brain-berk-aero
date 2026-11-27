from batchlib import *
import math, rtlib, zmod
d1=db('board1')
P=lambda n:'/B1-3 GPS and radio/'+n
sw=G.sweep
# 1 return current path
def draw(ax,f,n):
    k=f/(n-1); fr=10**(1+5*k)
    ax.add_patch(plt.Rectangle((0.5,0.5),9,4,fc=G.C['a'],alpha=.15)); ax.text(5,4.7,'In1 GND plane (top view)',ha='center',fontsize=8,color=G.FG)
    xs=np.linspace(1.5,8.5,50); ax.plot(xs,np.full(50,3.5),color=G.C['b'],lw=3); ax.plot([1.5,8.5],[3.5,1.2],color=G.C['b'],lw=0)
    w=max(0.02,1-k)
    yy=[3.5-(3.5-1.5)*w*math.sin(math.pi*(x-1.5)/7) for x in xs]
    ax.plot(xs,yy,color='y',lw=2,ls='--'); ax.text(5,0.15,'%.0f Hz: return takes the %s path'%(fr,'lowest-R (wide)' if k<.4 else 'lowest-L (right under the track)'),ha='center',fontsize=8.5,color='y')
G.scene('return_path_frequency.gif','Return current: spreads at DC, hugs the track at high frequency',draw,n=20,fps=4,xlim=(0,10),ylim=(0,5.1))
e=views('retpath','board1',['J_GPS1','U6'],[P('GPS_RF_IN'),'GND'],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL): RF return runs in In1 under the trace'),dict(ref='U6',text='U6 (MAX-M10S GPS)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN (green) over solid In1 GND: its 1.575 GHz return flows in the plane directly below.',d3='**Board 1 3D.**'))
note('PCB Layout/Return current path',e+[('return_path_frequency.gif','**GIF.** Above a few kHz the return current follows the path of least inductance, right under the signal.')],'assets retpath_*, return_path_frequency; Board 1 pcb/3d')
# 2 same-net via to pad
G.bars('samenet_via_pad_fnd020.gif','FND-020/031: same-net via-to-pad gaps flagged by JLC DFM (mm)',['r34 worst','r34 best of flagged','r36 still flagged','0.0 = via in pad'],grow([0.025,0.09,0.02,0.0],10),['']*9+['CHG-006 moved 15 vias; 7 boxed-in vias left, tented'],ylabel='mm',fmt='{:.3f}')
e=views('svpad2','board1',['C28'],['GND'],co=[dict(ref='C28',text='C28: GND via beside pad 2 (residual, tented)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Residual same-net via from CHG-006: GND at C28 pad 2. It and the other 6 residuals (e.g. CHG_SW at C2) are tented so solder cannot wick in.',d3='**Board 1 3D.**'))
note('PCB Layout/Same-net via to pad spacing',e+[('samenet_via_pad_fnd020.gif','**GIF.** DRC allows a same-net via touching its pad; JLC DFM flags gaps under ~0.1 mm because solder can wick down the hole.')],'assets svpad_*, samenet_via_pad_fnd020; Board 1 pcb/3d')
# 3 silkscreen
G.bars('silkscreen_fnd020_fixes.gif','Board 1 silkscreen clean-up (FND-020, CHG-006, FND-029)',['labels moved','labels hidden (kept on F.Fab)','r36 silk-to-hole flags'],grow([43,16,50],10),['']*9+['FND-029 also added battery and pyro polarity text'],ylabel='count',fmt='{:.0f}')
e=views('silk','board1',['R_PYRO3','R_PYRO4'],[],co=[dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω): label and "PYRO: DUMMY LOAD ONLY" text'),dict(ref='R_PYRO4',text='R_PYRO4 (4.7 Ω)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** Silk (yellow) near R_PYRO3/R_PYRO4 (4.7 Ω): ref labels plus the board-level warning text added for FND-029.',d3='**Board 1 3D.** The same silk as white ink.'))
note('PCB Layout/Silkscreen',e+[('silkscreen_fnd020_fixes.gif','**GIF.** Counts from FND-020 and FND-031: labels were moved off pads; the remaining silk-to-hole flags are the logo and labels near NPTH.')],'assets silk_*, silkscreen_fnd020_fixes; Board 1 pcb/3d')
# 4 slivers
def draw(ax,f,n):
    k=f/(n-1); g=0.9-0.8*k
    ax.add_patch(plt.Rectangle((.5,.5),9,4,fc=G.C['b'],alpha=.6))
    ax.add_patch(plt.Rectangle((2,1.5),2.5,2,fc='#0b1220')); ax.add_patch(plt.Rectangle((4.5+g,1.5),2.5,2,fc='#0b1220'))
    ax.text(4.5+g/2,3.9,'copper web %.2f mm'%(g*0.25),ha='center',fontsize=9,color='y' if g*0.25>0.1 else G.C['b'])
    ax.text(5,0.15,'OK' if g*0.25>0.1 else 'sliver: can lift or flake off in etching',ha='center',fontsize=9,color=G.FG)
G.scene('copper_sliver.gif','Two clearance cut-outs squeeze the pour into a sliver',draw,n=16,fps=4,xlim=(0,10),ylim=(0,4.4))
note('PCB Layout/Slivers',[('copper_sliver.gif','**GIF.** A thin copper neck between two clearances is a sliver. The pour minimum width removes the thinnest ones.')]+views('sliver','board1',['U9'],['GND'],co=[dict(ref='U9',text='U9 (TPS61088): pour fingers between pads')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** Narrow pour fingers around U9 (TPS61088). The r36 JLC DFM danger list (FND-031) had no copper-sliver rows.',d3='**Board 1 3D.**')),'assets sliver_*, copper_sliver; Board 1 pcb/3d')
# 5 mask dam
pitch=np.linspace(0.3,1.0,100); dam=pitch-0.25-2*0.05
sw('solder_mask_dam_pitch.gif','Mask dam vs pitch (0.25 mm pads, 0.05 mm mask expansion each side)',pitch,[(dam,'dam (mm)',G.C['a'])],'pad pitch (mm)','mm',marks=[(0.5,'U2 (BMI088) 0.5 mm pitch')],readout=lambda i:'pitch %.2f -> dam %.2f mm %s'%(pitch[i],dam[i],'(below JLC 0.10)' if dam[i]<0.1 else ''),ylim=(-0.1,0.7))
e=views('dam','board1',['U2'],[],co=[dict(ref='U2',text='U2 (BMI088): 0.25 mm pads at 0.5 mm pitch')],margin=3,sch=False,caps=dict(pcb='**Board 1 PCB.** U2 (BMI088) pads leave 0.25 mm between them; the mask dam is that gap minus the mask expansion. The r36 DFM flagged 3 mask bridges at 0.01 mm elsewhere (FND-031).',d3='**Board 1 3D.**'))
note('PCB Layout/Solder mask dam',e+[('solder_mask_dam_pitch.gif','**GIF.** Fine pitch shrinks the dam; below the fab minimum (0.10 mm at JLC) the dam is dropped and pads may bridge.')],'assets dam_*, solder_mask_dam_pitch; Board 1 pcb/3d')
# 6 solder mask
def draw(ax,f,n):
    k=f/(n-1)
    ax.add_patch(plt.Rectangle((.5,1),9,.5,fc='#9c8a4a'))
    for x in (1.5,5.5): ax.add_patch(plt.Rectangle((x,1.5),2,.2,fc=G.C['b']))
    ax.add_patch(plt.Rectangle((4,1.5),.8,.12,fc=G.C['b']))
    if k>.3:
        for a,b in ((.5,1.4),(3.6,5.4),(7.6,9.5)): ax.add_patch(plt.Rectangle((a,1.5),b-a,.35,fc='#2e7d32',alpha=.9))
    if k>.6:
        for x in (1.5,5.5): ax.add_patch(__import__('matplotlib.patches').patches.Ellipse((x+1,1.85),1.8,.4,fc='#cfd8dc'))
    ax.text(5,3,['bare copper on laminate','mask covers all but the pads (green)','solder only wets the openings'][min(2,int(k*3))],ha='center',color=G.FG,fontsize=9)
G.scene('solder_mask_openings.gif','Solder mask: covers copper, opens over pads',draw,n=15,fps=3,xlim=(0,10),ylim=(0.5,3.5))
e=views('mask','board1',['C17','C18'],[],co=[dict(ref='C17',text='C17 (22 µF): pads open, track covered'),dict(ref='C18',text='C18 (22 µF)')],margin=4,sch=False,caps=dict(pcb='**Board 1 PCB.** Pads of C17/C18 (22 µF) are mask openings; tracks and tented vias stay under mask.',d3='**Board 1 3D.** Green mask with silver pads.'))
note('PCB Layout/Solder mask',e+[('solder_mask_openings.gif','**GIF.** Mask keeps solder on the pads and protects the rest of the copper.')],'assets mask_*, solder_mask_openings; Board 1 pcb/3d')
# 7 solid ground plane
Ls=np.linspace(5,60,100)
sw('solid_plane_loop_inductance.gif','Loop inductance: return in a solid plane vs a ground track 5 mm away (illustrative)',Ls,[(0.2*Ls*np.log(2*0.2104/0.36+1)*0.6,'solid plane under track',G.C['c']),(0.2*Ls*np.log(2*5/0.36),'separate GND track 5 mm away',G.C['b'])],'trace length (mm)','nH',readout=lambda i:'%.0f mm: plane %.1f nH vs track %.1f nH'%(Ls[i],0.2*Ls[i]*np.log(2*0.2104/0.36+1)*0.6,0.2*Ls[i]*np.log(2*5/0.36)))
note('PCB Layout/Solid ground plane',[('solid_plane_loop_inductance.gif','**GIF.** A plane right under the trace keeps the loop small. Rough $L\\approx0.2\\,\\ell\\,\\ln(2s/w)$ nH/mm; the numbers are illustrative.')]+views('gndplane','board1',['U2'],['GND'],co=[dict(ref='U2',text='U2 (BMI088): sits over the unbroken In1 GND plane')],margin=10,sch=False,caps=dict(pcb='**Board 1 PCB.** Magenta = GND on the outer layers; In1 under everything is a solid GND plane (DEC-004 stackup).',d3='**Board 1 3D.**')),'assets gndplane_*, solid_plane_loop_inductance; Board 1 pcb/3d')
# 8 stackup
lay=[('F.Cu: signals, GPS feed, power pours',G.C['b']),('prepreg 0.2104 mm',None),('In1: solid GND',G.C['a']),('core',None),('In2: CHG_SW, 3V3_D, 5V_SYS, signals',G.C['d']),('prepreg 0.2104 mm',None),('B.Cu: signals, 5V_SYS, VSYS, GND',G.C['b'])]
def draw(ax,f,n):
    k=min(len(lay),f//2+1); y=5.6
    for i,(nm,c) in enumerate(lay[:k]):
        hgt=0.25 if c else (1.4 if nm=='core' else .5); y-=hgt
        ax.add_patch(plt.Rectangle((0.5,y),4,hgt,fc=c or '#6b5d33',ec='k')); ax.text(4.8,y+hgt/2,nm,va='center',fontsize=8,color=G.FG)
G.scene('board1_stackup_roles.gif','Board 1 stackup: what each layer carries',draw,n=17,fps=4,xlim=(0,10),ylim=(0,5.8))
note('PCB Layout/Stackup',[('board1_stackup_roles.gif','**GIF.** Board 1 4-layer stack (JLC04161H-7628, DEC-004): signal / GND / power / signal. Layer roles come from the pour nets in the PCB file.')]+views('stackup','board1',['U8'],['/B1-1 Power/CHG_SW'],co=[dict(ref='U8',text='U8 (BQ25622 charger): SW node moved to In2 (DEC-006)')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** CHG_SW (green) around U8 (BQ25622) partly runs on In2 so the PMID cap GND can stay on F.Cu (DEC-006).',d3='**Board 1 3D.**')),'assets stackup_*, board1_stackup_roles; Board 1 pcb/3d')
# 9 starved thermal
def draw(ax,f,n):
    k=f//(n//3)
    ax.add_patch(plt.Rectangle((.5,.5),9,5,fc=G.C['a'],alpha=.4))
    ax.add_patch(plt.Circle((5,3),1.2,fc='#0b1220')); ax.add_patch(plt.Circle((5,3),.7,fc=G.C['b']))
    sp=[(0,1),(1,0),(0,-1),(-1,0)]; blocked=[0,2,3][min(k,2)]
    for i,(dx,dy) in enumerate(sp):
        ok=i>=blocked
        ax.plot([5+dx*.7,5+dx*1.2],[3+dy*.7,3+dy*1.2],color=G.C['a'] if ok else '#555',lw=6)
        if not ok: ax.add_patch(plt.Rectangle((5+dx*1.3-.4,3+dy*1.3-.4),.8,.8,fc='#0b1220'))
    ax.text(5,5.7,'%d of 4 spokes connect %s'%(4-blocked,'(OK, Board 1 needs >= 2)' if 4-blocked>=2 else '-> starved thermal (DRC: min_resolved_spokes 2)'),ha='center',fontsize=8.5,color=G.FG)
G.scene('starved_thermal_spokes.gif','Starved thermal relief',draw,n=12,fps=2,xlim=(0,10),ylim=(0,6.1))
note('PCB Layout/Starved thermal relief',[('starved_thermal_spokes.gif','**GIF.** Neighbouring copper cuts off spokes; with fewer than 2 left, Board 1 DRC (min_resolved_spokes = 2) reports a starved thermal.')]+views('starved','carrier',['J8'],[],co=[dict(ref='J8',text='J8 (load-cell terminal): THT pins')],margin=5,sch=False,caps=dict(pcb='**Carrier v3 PCB.** THT pins of J8 (load-cell terminal): where a pour meets them, spokes carry the connection. The repo CLAUDE.md notes `min_resolved_spokes 1` syntax in the .kicad_dru.',d3='**Carrier v3 3D.**')),'assets starved_*, starved_thermal_spokes; Carrier v3 pcb/3d')
finish('b06')
