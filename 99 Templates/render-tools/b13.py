from batchlib import *
import math, json, rtlib
d1=db('board1'); dl=db('lc1')
sw=G.sweep; ts=G.timeseries
MC=json.load(open('/home/claude/berk-launch-controller/analysis/mc_timers.json'))
RES=json.load(open('/home/claude/berk-launch-controller/analysis/model/results.json'))
FSM=json.load(open('/home/claude/berk-launch-controller/analysis/model/fsm_graph.json'))
# 0 re-do dummy-load GIF with the 1.0 Ω e-match in series (corrects the earlier version)
V=np.linspace(10,13,100); Ip=V/(2.35+1.0); Is=V/(2.2+1.0)
sw('dummy_load_pulse_power2.gif','Board 1 limiter, e-match 1.0 Ω in series: watts per resistor',V,[(Ip**2*4.7/4,'each 4.7 Ω of the pair (W)',G.C['c']),(Is**2*2.2,'old single 2.2 Ω (W)',G.C['b'])],'pyro rail (V)','W',marks=[(12.6,'12.6 V')],readout=lambda i:'%.1f V: %.1f W each (pair) vs %.1f W (single)'%(V[i],Ip[i]**2*4.7/4,Is[i]**2*2.2))
e=views('dummy','board1',['R_PYRO1','R_PYRO3'],['/B1-4 Pyro/PYRO1_HI'],co=[dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω 2512)'),dict(ref='R_PYRO3',text='R_PYRO3 (4.7 Ω 2512): parallel with R_PYRO1')],margin=5,caps=dict(pcb='**Board 1 PCB.** Silk: "PYRO: DUMMY LOAD ONLY UNTIL REVIEWED"; the channel is bench-tested with a dummy resistor instead of an e-match.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Pyro and launch safety/Dummy load',e+[('dummy_load_pulse_power2.gif','**GIF.** At 12.6 V: ~16.6 W per part in the pair vs ~34 W in the old single 2.2 Ω (DEC-001). The board stays dummy-only until the pyro review (FND-016).')],'assets dummy_*, dummy_load_pulse_power2; Board 1 pcb/sch/3d')
# 1 flyback
tt=np.linspace(0,20,600); L=1e-6; I0=3.76
il=np.where(tt<5,I0,I0*np.exp(-(tt-5)/2.0)); vno=np.where(tt<5,0.5,np.where(tt<5.3,12.6+60*np.exp(-(tt-5)/0.1),12.6)); vcl=np.where(tt<5,0.5,np.minimum(12.6+0.45,12.6+0.45))
ts('flyback_clamp_pyro.gif','FET turn-off with ~1 µH leads: spike vs SS14 clamp (illustrative)',tt,[(np.minimum(vno,40),'no clamp: V_drain',G.C['b']),(vcl,'D3 (SS14) clamp',G.C['c'])],'time (µs)','V',ylim=(0,42))
e=views('flyback','board1',['D3','D4'],['/B1-4 Pyro/PYRO1_LO','/B1-4 Pyro/PYRO_ARMED_12V'],co=[dict(ref='D3',text='D3 (SS14): PYRO1_LO to 12 V rail'),dict(ref='D4',text='D4 (SS14): PYRO2_LO to 12 V rail')],margin=6,caps=dict(pcb='**Board 1 PCB.** D3/D4 (SS14 flyback clamps) return lead energy from the low-side node to PYRO_ARMED_12V (FND-009).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
e+=views('flyback','lc1',['D22'],['FIRE_P'],co=[dict(ref='D22',text='D22 (PMEG4030ER): FIRE_P to GND')],margin=5,caps=dict(pcb='**LC1 PCB.** D22 (PMEG4030ER, 40 V 3 A Schottky) stops FIRE_P swinging below GND at U5 OUT (DEC-026).',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Flyback diode',e+[('flyback_clamp_pyro.gif','**GIF.** $V=L\\,di/dt$: without a path the lead inductance drives the node far past the rail; the diode gives the current a loop.')],'assets flyback_*, flyback_clamp_pyro; Board 1 + LC1')
# 2 formal model
sc=RES['state_counts']['fault_free_correct_firmware']['by_fsm_state']
G.bars('formal_model_states_lc1.gif','LC1 model: %d states, %.1f M transitions explored (fault-free, correct firmware)'%(RES['state_counts']['fault_free_correct_firmware']['states'],RES['state_counts']['fault_free_correct_firmware']['transitions']/1e6),[{'POWER_UP':'PWR_UP','ABORTED':'ABORT','COUNTDOWN':'CDOWN','LOCKOUT':'LOCK'}.get(k,k) for k in sc],grow(list(sc.values()),10),['']*9+['P1-P7 and "no unintended launch" PASS, also with an adversarial MCU'],ylabel='reachable states',fmt='{:.0f}')
e=views('formal','lc1',['U9','U10','U7'],['HS_EN_G','LS_GATE','USED'],co=[dict(ref='U9',text='U9 (SN74LV21A): HS_EN'),dict(ref='U10',text='U10 (SN74LV21A): LS_GATE'),dict(ref='U7',text='U7 (74LVC1G74): USED latch')],margin=6,caps=dict(pcb='**LC1 PCB.** The gates the model checks: HS_EN needs USED, NOT_EXPIRED, COUNT_OK and WDOG_OK (property P1).',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Formal model checking',e+[('formal_model_states_lc1.gif','**GIF.** Exhaustive search over hardware + firmware states (analysis/model/fsm.py, results.json): property checks are proofs over the model, not over the real board.')],'assets formal_*, formal_model_states_lc1; LC1 pcb/sch')
# 3 hardware sequencer
tt=np.linspace(0,16,800)
pr=((tt>1)&(tt<15)).astype(float); cok=((tt>=1+10.4)&(tt<15)).astype(float); req=(tt>=14.2).astype(float)
used=((tt>=14.2)).astype(float); ne=np.where(tt<14.2,1,np.where(tt<14.2+1.49,1,0)).astype(float)
hs=used*ne*cok
ts('hardware_sequencer_lc1.gif','LC1 sequencer: HS_EN = USED · NOT_EXPIRED · COUNT_OK · WDOG_OK',tt,[(pr+6.6,'PRESSED',G.C['d']),(cok+5.2,'COUNT_OK (U6)',G.C['a']),(used+3.8,'USED (U7)',G.C['e']),(ne+2.4,'NOT_EXPIRED (U8)',G.C['f']),(hs+1.0,'HS_EN (U9)',G.C['b'])],'time from press (s)','',ylim=(0.6,7.9))
e=views('hwseq','lc1',['U6','U7','U8','U9'],['COUNT_OK','USED','NOT_EXPIRED'],co=[dict(ref='U6',text='U6 (74HC4060 counter)'),dict(ref='U7',text='U7 (74LVC1G74 flip-flop)'),dict(ref='U8',text='U8 (TLV7031 comparator)'),dict(ref='U9',text='U9 (SN74LV21A AND)')],margin=5,caps=dict(pcb='**LC1 PCB.** The ARM-domain sequencer cluster: U6, U7, U8, U9.',sch='**LC1 schematic.** "BLOCK: sequencer".'))
note('Pyro and launch safety/Hardware sequencer',e+[('hardware_sequencer_lc1.gif','**GIF.** Logic without software decides when the high side may close: only after ~10.4 s of continuous press, once, for ~1.5 s.')],'assets hwseq_*, hardware_sequencer_lc1; LC1 pcb/sch')
# 4 key & abort
rows=[('key SAFE, ABORT released','dead'),('key ARM, ABORT released','VINT live'),('key ARM, ABORT pressed','dead'),('key SAFE, ABORT pressed','dead')]
def draw(ax,fr,n):
    k=min(3,fr//(n//4))
    for i,(c,r) in enumerate(rows):
        col=G.C['c'] if r!='dead' else '#555'
        ax.add_patch(plt.Rectangle((0.5,3.2-i*0.8),9,0.6,fc=col if i==k else '#16233b',ec=G.FG))
        ax.text(1,3.5-i*0.8,c,fontsize=9,color=G.FG,va='center'); ax.text(8.7,3.5-i*0.8,r,fontsize=9,color=G.FG,va='center',ha='right')
    ax.text(5,4.2,'J5 KEY (NO) in series with J6 ABORT (NC); J10 gives the opposite contacts for cross-check',ha='center',fontsize=8,color=G.FG)
G.scene('key_abort_truth_table.gif','LC1 key switch and ABORT button',draw,n=16,fps=2,xlim=(0,10),ylim=(0.6,4.5))
e=views('keyabort2','lc1',['J5','J6'],['KEY_SENSE','VINT'],co=[dict(ref='J5',text='J5 (KEY NO)'),dict(ref='J6',text='J6 (ABORT NC)')],margin=6,caps=dict(pcb='**LC1 PCB.** J5 and J6 carry the fire supply; J10 (elsewhere on the board) brings the spare contacts so firmware can check that each switch agrees with itself.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Key switch and ABORT',e+[('key_abort_truth_table.gif','**GIF.** Only key ARM with ABORT released connects the bus; contact disagreement is a FAULT.')],'assets keyabort_*, key_abort_truth_table; LC1 pcb/sch')
# 5 state machine
pos={'POWER_UP':(1,4),'SAFE':(3,4),'ARMED':(5,4),'READY':(7,4),'HOLD':(9,4),'COUNTDOWN':(9,2),'FIRE':(7,2),'LOCKOUT':(5,2),'ABORTED':(3,2),'FAULT':(1,2)}
path=['POWER_UP','SAFE','ARMED','READY','HOLD','COUNTDOWN','FIRE','LOCKOUT','SAFE']
def draw(ax,fr,n):
    k=min(len(path)-1,fr//2); cur=path[k]
    for t in FSM['transitions']:
        a,b=t['from'],t['to']
        if a==b or b=='POWER_UP' or b=='FAULT' or a=='FAULT': continue
        (x1,y1),(x2,y2)=pos[a],pos[b]; ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color='#555',lw=1,shrinkA=18,shrinkB=18))
    for s,(x,y) in pos.items():
        ax.add_patch(plt.Rectangle((x-.85,y-.3),1.7,.6,fc=G.C['b'] if s==cur else '#16233b',ec=G.FG)); ax.text(x,y,s,ha='center',va='center',fontsize=7,color=G.FG)
    ax.text(5,5,'normal attempt: now in %s'%cur,ha='center',fontsize=9,color=G.FG)
    ax.text(5,0.9,'any state -> ABORTED (abort, key out, charger) or FAULT (check fails); reset -> POWER_UP',ha='center',fontsize=7.5,color='#aaa')
G.scene('lc1_state_machine.gif','LC1 firmware state machine (analysis/model/fsm_graph.json)',draw,n=2*len(path)+2,fps=2,xlim=(0,10),ylim=(0.6,5.4))
e=views('fsm','lc1',['U13'],[],co=[dict(ref='U13',text='U13 (STM32G071): runs the state machine')],margin=8,caps=dict(pcb='**LC1 PCB.** U13 (STM32G071) and the lamp drivers that show the current state.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Launch controller state machine',e+[('lc1_state_machine.gif','**GIF.** The 10 states and a normal launch path; FIRE needs HOLD 3 s, COUNTDOWN 10 s and COUNT_OK from hardware.')],'assets fsm_*, lc1_state_machine; LC1 pcb/sch')
# 6 Monte Carlo
h=MC['hist']; ce=np.array(h['count_edges']); cc=np.array(h['count'])
fig,ax=G.fig_(6.4,3.4)
def up(f):
    ax.cla(); k=max(1,int(len(cc)*(f+1)/20)); ax.bar((ce[:-1]+ce[1:])/2,np.where(np.arange(len(cc))<k,cc,0),width=ce[1]-ce[0],color=G.C['a'])
    for x,l in ((8,'8 s earliest allowed'),(13,'13 s firmware fire')): ax.axvline(x,color=G.C['b'],ls='--'); ax.text(x,max(cc)*0.9,l,color=G.C['b'],fontsize=7,rotation=90,va='top')
    ax.set_xlim(7.5,13.5); ax.set_xlabel('COUNT_OK time (s)'); ax.set_ylabel('runs'); ax.set_title('Monte Carlo, 10 000 runs: U6 count time %.2f-%.2f s'%(MC['count']['min'],MC['count']['max']),fontsize=9)
G.save('monte_carlo_count_time.gif',fig,up,24,fps=6)
e=views('mc','lc1',['U6'],['OSC_RT','OSC_CT'],co=[dict(ref='U6',text='U6 (74HC4060): RC oscillator sets the count time')],margin=6,caps=dict(pcb='**LC1 PCB.** U6 (74HC4060) oscillator parts: their tolerances drive the spread.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Monte Carlo tolerance analysis',e+[('monte_carlo_count_time.gif','**GIF.** Random R, C, k and threshold draws (analysis/mc_timers.py): all 10 000 count times land between 8 s and 13 s.')],'assets mc_*, monte_carlo_count_time; LC1 pcb/sch')
# 7 Ioff
def draw(ax,fr,n):
    k=fr//(n//2)
    ax.add_patch(plt.Rectangle((1,1.5),2.5,1.5,fc='#16233b',ec=G.FG)); ax.text(2.25,2.25,'U13 MCU\n(MAIN, on)',ha='center',va='center',fontsize=8,color=G.FG)
    ax.add_patch(plt.Rectangle((6.5,1.5),2.5,1.5,fc='#16233b',ec=G.FG)); ax.text(7.75,2.25,'U7/U9/U10\n(ARM, OFF)',ha='center',va='center',fontsize=8,color=G.FG)
    ax.plot([3.5,6.5],[2.25,2.25],color=G.C['a'],lw=2); ax.text(5,2.5,'1 kΩ',ha='center',fontsize=8,color=G.FG)
    if k==0: ax.annotate('',xy=(9.5,3.6),xytext=(7.75,3.0),arrowprops=dict(arrowstyle='->',color=G.C['b'])); ax.text(5,0.8,'ordinary CMOS: input clamp diode back-powers the ARM rail',ha='center',fontsize=9,color=G.C['b'])
    else: ax.text(5,0.8,'Ioff part: input stays high-impedance when unpowered',ha='center',fontsize=9,color=G.C['c'])
G.scene('ioff_partial_powerdown.gif','Partial power-down: MCU signals into an unpowered ARM domain',draw,n=12,fps=2,xlim=(0,10),ylim=(0.4,4))
e=views('ioff','lc1',['U7','U10'],['FIRE_REQ_A','FIRE_CMD_A'],co=[dict(ref='U7',text='U7 (74LVC1G74): FIRE_REQ input'),dict(ref='U10',text='U10 (SN74LV21A): FIRE_CMD input')],margin=6,caps=dict(pcb='**LC1 PCB.** FIRE_REQ_A/FIRE_CMD_A enter LVC/LV-A parts with Ioff, through 1 kΩ series resistors.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Partial power-down Ioff',e+[('ioff_partial_powerdown.gif','**GIF.** Without Ioff, a high MCU pin could half-power the ARM logic through its protection diodes.')],'assets ioff_*, ioff_partial_powerdown; LC1 pcb/sch')
# 8 POR
tt=np.linspace(0,0.6,400); por=3.3*(1-np.exp(-tt/0.1))
ts('por_rc_lc1.gif','POR_N: R57 100k, C26 1 µF from the ARM rail (τ = 0.1 s); holds USED cleared',tt*1e3,[(np.full_like(tt,3.3),'ARM rail',G.C['d']),(por,'POR_N',G.C['a']),(np.full_like(tt,1.65),'~logic threshold',G.C['b'])],'time after ARM power-up (ms)','V',ylim=(0,3.6))
e=views('por','lc1',['C26','R57','D9','U7'],['POR_N'],co=[dict(ref='C26',text='C26 (1 µF)'),dict(ref='R57',text='R57 (100k)'),dict(ref='D9',text='D9 (1N4148W): fast discharge'),dict(ref='U7',text='U7 (74LVC1G74): CLR')],margin=4,caps=dict(pcb='**LC1 PCB.** POR_N (green) RC on U7 (74LVC1G74) clear.',sch='**LC1 schematic.**'))
note('Pyro and launch safety/Power-on reset',e+[('por_rc_lc1.gif','**GIF.** ~70 ms below threshold after power-up, so USED always starts cleared; D9 empties C26 when ARM drops.')],'assets por_*, por_rc_lc1; LC1 pcb/sch')
# 9 pulse power
t=np.logspace(-3,1,100); Pr=2*(t/1)**-0.5
sw('pulse_power_rating.gif','Pulse power vs pulse length (typical curve shape, illustrative)',t*1e3,[(Pr*8,'allowed single pulse (relative W)',G.C['a'])],'pulse length (ms)','W (illustrative)',logx=True,logy=True,marks=[(50,'Board 1 50 ms fire')],readout=lambda i:'%.3g ms'%(t[i]*1e3))
e=views('pulse','board1',['R_PYRO2','R_PYRO4'],['/B1-4 Pyro/PYRO2_HI'],co=[dict(ref='R_PYRO2',text='R_PYRO2 (4.7 Ω CRM2512)'),dict(ref='R_PYRO4',text='R_PYRO4 (4.7 Ω CRM2512)')],margin=5,caps=dict(pcb='**Board 1 PCB.** Channel 2 limiter pair: ~16.8 W each for 50 ms, ~2.3× margin (DEC-001).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Pyro and launch safety/Pulse power rating',e+[('pulse_power_rating.gif','**GIF.** Short pulses may exceed the continuous rating by a lot; the allowed power falls as the pulse gets longer.')],'assets pulse_*, pulse_power_rating; Board 1 pcb/sch/3d')
# 10 pyro channel
def draw(ax,fr,n):
    k=fr//(n//3)
    blocks=[('12 V armed',0.8),('R_PYRO1||R_PYRO3\n2.35 Ω',2.7),('e-match\n(J_PYRO1)',4.6),('Q11 ARM',6.5),('Q12 FIRE',8.4)]
    q11=k>=1; q12=k>=2; flow=q11 and q12
    for i,(l,x) in enumerate(blocks):
        on=(i<3 and flow) or (i==3 and q11) or (i==4 and q12) or i==0
        ax.add_patch(plt.Rectangle((x-.8,1.6),1.6,1,fc=G.C['b'] if on else '#16233b',ec=G.FG)); ax.text(x,2.1,l,ha='center',va='center',fontsize=7.5,color=G.FG)
    ax.text(5,3.3,['both FETs off: no current','ARM FET on: still no path','ARM + FIRE on: ~3.8 A through the e-match'][k],ha='center',fontsize=9,color=G.FG)
G.scene('pyro_channel_board1.gif','Board 1 pyro channel 1: limiter, e-match, two low-side FETs in series',draw,n=15,fps=2,xlim=(-0.2,9.4),ylim=(1.2,3.7))
e=views('pchan','board1',['Q11','Q12','J_PYRO1'],['/B1-4 Pyro/PYRO1_LO','/B1-4 Pyro/PYRO1_FETMID'],co=[dict(ref='Q11',text='Q11 (AO3400A, ARM)'),dict(ref='Q12',text='Q12 (AO3400A, FIRE)'),dict(ref='J_PYRO1',text='J_PYRO1 (e-match ch1)')],margin=5,caps=dict(pcb='**Board 1 PCB.** PYRO1_LO (green) and PYRO1_FETMID (magenta): both Q11 and Q12 (AO3400A) must be on to fire.',sch='**Board 1 schematic.** e-match → Q_ARM → Q_FIRE → GND.',d3='**Board 1 3D.**'))
note('Pyro and launch safety/Pyro channel',e+[('pyro_channel_board1.gif','**GIF.** $I=12.6/(2.35+1.0)\\approx3.8$ A with a 1.0 Ω e-match; two series FETs need two separate commands.')],'assets pchan_*, pyro_channel_board1; Board 1 pcb/sch/3d')
finish('b13')
