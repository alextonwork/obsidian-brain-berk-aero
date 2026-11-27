from batchlib import *
import math, rtlib, zlib, struct
d1=db('board1'); dl=db('lc1'); dc=db('carrier'); d3=db('board3b')
sw=G.sweep; ts=G.timeseries
CH='/B1-5 CAN and interconnect/CAN_H'; CL='/B1-5 CAN and interconnect/CAN_L'
# 1 CAN termination
tt=np.linspace(0,1.5,600)
def edge(refl): 
    v=np.where(tt>0.1,2.0,0.0)
    for k in range(1,6): v=v+np.where(tt>0.1+0.2*k,2.0*refl**k*(-1)**(k*0),0)
    return v
ts('can_termination_reflection.gif','Bus edge with matched 120 Ω ends vs an unterminated end (illustrative)',tt,[(edge(0.6)*0.6+0.2,'no termination: ringing steps',G.C['b']),(np.where(tt>0.1,2.0,0),'terminated: clean edge',G.C['c'])],'time (µs)','V diff',ylim=(-0.2,3.4))
e=views('canterm2','board3b',['R19','R20'],['CAN_MID'],co=[dict(ref='R19',text='R19 (60.4 Ω)'),dict(ref='R20',text='R20 (60.4 Ω)')],margin=5,caps=dict(pcb='**Board 3B PCB.** Split termination: R19 + R20 (60.4 Ω each = 121 Ω) with C46 (4.7 nF) from CAN_MID to GND at this bus end.',sch='**Board 3B schematic.**'))
note('Signals and isolation/CAN bus termination',e+[('can_termination_reflection.gif','**GIF.** Board 1 is mid-bus with no 120 Ω (CAN-001); Boards 2/3 terminate the ends.')],'assets canterm_*, can_termination_reflection; Board 3B pcb/sch (Board 1 has none by design)')
# 2 CAN bus
bits=[1,0,0,1,0,1,1,0,1,0]; tt=np.linspace(0,10,500); b=np.array([bits[min(9,int(t))] for t in tt])
ts('can_bus_dominant_recessive.gif','CAN levels: dominant (0) drives 3.5/1.5 V, recessive (1) lets both float to 2.5 V',tt,[(np.where(b==0,3.5,2.5),'CAN_H',G.C['b']),(np.where(b==0,1.5,2.5),'CAN_L',G.C['a']),(np.where(b==0,2,0)-1.2,'difference − 1.2 (V)',G.C['c'])],'bit','V',ylim=(-1.4,4))
e=views('can','board1',['U10','J_SIG1'],[CH,CL],co=[dict(ref='U10',text='U10 (TJA1051T/3 CAN transceiver)'),dict(ref='J_SIG1',text='J_SIG1 (JST-GH 8p to Board 2)')],margin=6,caps=dict(pcb='**Board 1 PCB.** CAN_H (green) and CAN_L (magenta) from U10 (TJA1051T/3) to J_SIG1 (Board 2) and J_SIG2 (Board 3).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/CAN bus',e+[('can_bus_dominant_recessive.gif','**GIF.** A dominant 0 always wins arbitration, so the lowest ID wins without corrupting the frame.')],'assets can_*, can_bus_dominant_recessive; Board 1 pcb/sch/3d')
# 3 CRC32
msg=bytearray(b'STB1'+bytes(24)+struct.pack('<IiiHH',123456,1520,830,7,0))
good=zlib.crc32(msg)
def draw(ax,fr,n):
    k=fr//(n//2); m=bytearray(msg)
    if k==1: m[30]^=0x04
    c=zlib.crc32(m)
    ax.text(5,4.2,'box datagram (header + 1 record): %d bytes'%len(m),ha='center',fontsize=9,color=G.FG)
    ax.text(5,3.3,' '.join('%02X'%x for x in m[28:44]),ha='center',fontsize=9,family='monospace',color=G.C['b'] if k==1 else G.FG)
    ax.text(5,2.3,'CRC32 sent  0x%08X'%good,ha='center',fontsize=10,family='monospace',color=G.FG)
    ax.text(5,1.6,'CRC32 recomputed 0x%08X'%c,ha='center',fontsize=10,family='monospace',color=G.C['c'] if c==good else G.C['b'])
    ax.text(5,0.7,'match: accept' if c==good else 'one bit flipped -> mismatch -> LC1 drops the datagram',ha='center',fontsize=9,color=G.C['c'] if c==good else G.C['b'])
G.scene('crc32_bitflip.gif','CRC32 on an LC1 UDP datagram (record values made up)',draw,n=12,fps=2,xlim=(0,10),ylim=(0.3,4.6))
e=views('crc','lc1',['J14'],['SPI_MOSI','SPI_MISO'],co=[dict(ref='J14',text='J14 (ETHERNET W5500 module)')],margin=6,caps=dict(pcb='**LC1 PCB.** J14: datagrams arrive through the W5500 module; firmware checks magic, version and CRC32.',sch='**LC1 schematic.**'))
note('Signals and isolation/CRC32',e+[('crc32_bitflip.gif','**GIF.** zlib CRC32 (poly 0xEDB88320) of a test datagram; one flipped bit changes the whole remainder.')],'assets crc_*, crc32_bitflip; LC1 pcb/sch')
# 4 chassis bond
def draw(ax,fr,n):
    k=fr//(n//2)
    ax.add_patch(plt.Rectangle((0.5,0.5),9,3.5,fc='none',ec='#888',lw=3)); ax.text(5,4.2,'metal tray / Pelican chassis',ha='center',fontsize=8,color='#aaa')
    ax.add_patch(plt.Rectangle((2,1.5),4,1.5,fc='#16233b',ec=G.FG)); ax.text(4,2.25,'carrier GND',ha='center',fontsize=8,color=G.FG)
    ax.plot([7.5,7.5],[2.6,1.0],color=G.C['d'],lw=2); ax.text(7.6,2.7,'load-cell shield',fontsize=8,color=G.C['d'])
    if k==0: ax.plot([6,7.5],[2.25,2.25],color=G.C['c'],lw=2); ax.text(6.6,1.8,'J20 1-2: to GND',fontsize=8,color=G.C['c'])
    else: ax.plot([7.5,7.5],[1.0,0.5],color=G.C['c'],lw=2); ax.text(7.7,0.8,'J20 2-3: to tray via H3',fontsize=8,color=G.C['c'])
G.scene('chassis_bond_j20.gif','Carrier J20: where the load-cell shield goes (DEC-04)',draw,n=12,fps=2,xlim=(0,10),ylim=(0.2,4.5))
e=views('chassis','carrier',['J20','H3'],['/SHIELD','/CHASSIS'],co=[dict(ref='J20',text='J20 (SHIELD: 1-2 GND / 2-3 TRAY)'),dict(ref='H3',text='H3 (TRAY BOND plated hole)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** SHIELD (green) and CHASSIS (magenta): J20 bonds the shield to GND or to the tray through H3.',d3='**Carrier v3 3D.**'))
note('Signals and isolation/Chassis bond',e+[('chassis_bond_j20.gif','**GIF.** The jumper lets the shield drain to the enclosure without forcing a second ground path.')],'assets chassis_*, chassis_bond_j20; Carrier v3 pcb/3d')
# 5 chip select
tt=np.linspace(0,6,600); clk=((tt*8)%1<0.5)&(((tt>0.5)&(tt<2.5))|((tt>3.5)&(tt<5.5)))
ts('spi_chip_select_board1.gif','Board 1 SPI0: one CS low per transfer (BMI088 accel, then ADXL375)',tt,[(clk*0.7+3,'SPI0_SCK',G.C['d']),(np.where((tt>0.4)&(tt<2.6),0,1)*0.7+1.8,'BMI088_ACC_CS',G.C['a']),(np.where((tt>3.4)&(tt<5.6),0,1)*0.7+0.6,'ADXL375_CS',G.C['b'])],'time (µs, illustrative)','',ylim=(0.3,4))
e=views('cs','board1',['U2','U3'],['/B1-2 MCU and sensors/BMI088_ACC_CS','/B1-2 MCU and sensors/ADXL375_CS'],co=[dict(ref='U2',text='U2 (BMI088): ACC_CS, GYR_CS'),dict(ref='U3',text='U3 (ADXL375): its own CS')],margin=6,caps=dict(pcb='**Board 1 PCB.** Separate CS lines (green/magenta) for U2 (BMI088) and U3 (ADXL375) on the shared SPI0.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/Chip select',e+[('spi_chip_select_board1.gif','**GIF.** Clock runs to everyone; only the device whose CS is low listens and drives MISO.')],'assets cs_*, spi_chip_select_board1; Board 1 pcb/sch/3d')
# 6 common impedance
Rs=np.linspace(0,3,100)
sw('common_impedance_shunt.gif','LC1 shunt R33 10 mΩ at 4.8 A: error from shared copper in the sense path',Rs,[(4.8*Rs,'error (mV)',G.C['b']),(np.full_like(Rs,48),'true shunt drop 48 mV',G.C['c'])],'shared copper (mΩ)','mV',readout=lambda i:'%.1f mΩ shared -> %.1f mV error (%.0f %%)'%(Rs[i],4.8*Rs[i],10*Rs[i]))
e=views('cic','lc1',['R33','R34'],['SHUNT_P','SHUNT_ADC'],co=[dict(ref='R33',text='R33 (0.01 Ω shunt)'),dict(ref='R34',text='R34 (1k): Kelvin tap at R33 pad 1')],margin=5,caps=dict(pcb='**LC1 PCB.** DEC-027: R34 taps R33 pad 1 by its own 0.2 mm track, so no fire current shares the sense copper.',sch='**LC1 schematic.**'))
note('Signals and isolation/Common impedance coupling',e+[('common_impedance_shunt.gif','**GIF.** $V_{err}=I\\,R_{shared}$: 1 mΩ of shared copper is already a 10 % error on a 10 mΩ shunt.')],'assets cic_*, common_impedance_shunt; LC1 pcb/sch')
# 7 common-mode
tt=np.linspace(0,10,400); off=2*np.sin(2*np.pi*0.2*tt)
ts('common_mode_can.gif','Ground offset between boards shifts both CAN wires: V_CM moves, V_diff stays',tt,[(3.5+off,'CAN_H',G.C['b']),(1.5+off,'CAN_L',G.C['a']),(2.5+off,'V_CM',G.C['d']),(np.full_like(tt,2.0)-4,'V_diff − 4',G.C['c'])],'time (s)','V',ylim=(-2.4,6))
e=views('cm','board1',['U10'],[CH,CL],co=[dict(ref='U10',text='U10 (TJA1051T/3): CM range −12..+12 V (datasheet)')],margin=6,caps=dict(pcb='**Board 1 PCB.** U10 (TJA1051T/3) reads only $V_H-V_L$ within its common-mode range.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/Common-mode voltage',e+[('common_mode_can.gif','**GIF.** $V_{CM}=(V_++V_-)/2$ can wander with ground offset; the receiver ignores it within range.')],'assets cm_*, common_mode_can; Board 1 pcb/sch/3d')
# 8 dial
pos=list(range(1,13)); v=[3.3*k/7 if k<=6 else 0 for k in pos]
G.bars('countdown_dial_ladder.gif','LC1 J12 dial: positions 1-6 = 10-60 s (ladder taps idealised)',[str(p) for p in pos],grow(v,10),['']*9+['positions 7-12 and an open wiper read INVALID (DEC-008)'],ylabel='DIAL_ADC (V)',fmt='{:.2f}')
e=views('dial','lc1',['J12'],['DIAL_ADC','DIAL_COM'],co=[dict(ref='J12',text='J12 (COUNTDOWN DIAL, 12-position)')],margin=6,caps=dict(pcb='**LC1 PCB.** J12 brings the dial wiper and taps to DIAL_ADC.',sch='**LC1 schematic.**'))
note('Signals and isolation/Countdown dial',e+[('countdown_dial_ladder.gif','**GIF.** One ADC pin reads 12 positions; out-of-range voltages are refused, not guessed.')],'assets dial_*, countdown_dial_ladder; LC1 pcb/sch')
# 9 Ethernet
def draw(ax,fr,n):
    k=fr/(n-1)
    for x,l in ((1.5,'LC1\nW5500 (J14)'),(8.5,'static test box')): ax.add_patch(plt.Rectangle((x-1.1,1.6),2.2,1.2,fc='#16233b',ec=G.FG)); ax.text(x,2.2,l,ha='center',va='center',fontsize=8,color=G.FG)
    for x in (3.0,7.0): ax.add_patch(plt.Rectangle((x-.25,1.7),.5,1,fc=G.C['d'])); ax.text(x,1.4,'magnetics',ha='center',fontsize=7,color=G.C['d'])
    ax.plot([3.25,6.75],[2.35,2.35],color=G.C['a'],lw=2); ax.plot([3.25,6.75],[2.05,2.05],color=G.C['a'],lw=2)
    p=3.3+3.4*((k*3)%1); ax.plot([p],[2.2],'o',color=G.C['b'],ms=8)
    ax.text(5,3.4,'transformers at both ends: the link is galvanically isolated',ha='center',fontsize=9,color=G.FG)
G.scene('ethernet_magnetics_link.gif','Ethernet between LC1 and the box',draw,n=18,fps=6,xlim=(0,10),ylim=(1,3.8))
e=views('eth','lc1',['J14'],['ETH_CS','ETH_INT'],co=[dict(ref='J14',text='J14 (ETHERNET: WIZ850io on JST-XH)')],margin=6,caps=dict(pcb='**LC1 PCB.** J14 cables to a WIZ850io (W5500) module, which carries its own magnetics (DEC-006).',sch='**LC1 schematic.**'))
note('Signals and isolation/Ethernet',e+[('ethernet_magnetics_link.gif','**GIF.** The pulse transformers pass the signal but block DC, so the two grounds stay separate.')],'assets eth_*, ethernet_magnetics_link; LC1 pcb/sch')
# 10 floating input
tt=np.linspace(0,2,400); rng=np.random.default_rng(3); fl=np.clip(1.6+np.cumsum(rng.normal(0,0.08,400)),0,3.3)
ts('floating_input_drift.gif','Floating input vs one with a 100 kΩ pull-down (floating trace illustrative)',tt,[(fl,'floating',G.C['b']),(np.zeros_like(tt)+0.02,'100k pull-down',G.C['c']),(np.full_like(tt,1.65),'logic threshold',G.C['d'])],'time (s)','V',ylim=(-0.2,3.5))
e=views('float','board1',['R55'],['SYNC_MCU'],co=[dict(ref='R55',text='R55 (100k): SYNC_MCU pull-down')],margin=6,caps=dict(pcb='**Board 1 PCB.** R55 (100 kΩ) holds SYNC_MCU low while the Teensy pin is still an input.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/Floating input',e+[('floating_input_drift.gif','**GIF.** With nothing driving it, the pin wanders across the threshold; a pull resistor fixes the level. LC1 puts 100 kΩ pull-downs on every ARM-domain gate.')],'assets float_*, floating_input_drift; Board 1 pcb/sch/3d')
# 11 GPS feed
f=np.logspace(6,10,300); XL=2*np.pi*f*27e-9
sw('gps_bias_tee_l3.gif','L3 (27 nH) bias tee: DC passes to the antenna, RF sees a high impedance',f,[(XL,'|X_L| (Ω)',G.C['a']),(np.full_like(f,50),'50 Ω line',G.C['c'])],'frequency (Hz)','Ω',logx=True,logy=True,marks=[(1.57542e9,'GPS L1')],readout=lambda i:'%.3g Hz: X_L = %.1f Ω'%(f[i],XL[i]))
e=views('gpsfeed','board1',['J_GPS1','L3','R32','C45'],['/B1-3 GPS and radio/GPS_RF_IN','/B1-3 GPS and radio/GPS_BIAS'],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL, active patch)'),dict(ref='L3',text='L3 (27 nH bias choke)'),dict(ref='R32',text='R32 (10 Ω)'),dict(ref='C45',text='C45 (10 nF)')],margin=5,caps=dict(pcb='**Board 1 PCB.** GPS_RF_IN (green, 0.36 mm, 6.1 mm) and the bias network L3/R32/C45 feeding antenna DC (magenta).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/GPS antenna feed',e+[('gps_bias_tee_l3.gif','**GIF.** $X_L=2\\pi fL\\approx267$ Ω at 1.575 GHz: high next to 50 Ω, so little RF leaks into the bias path.')],'assets gpsfeed_*, gps_bias_tee_l3; Board 1 pcb/sch/3d')
# 12 galvanic isolation
Vg=np.linspace(-5,5,100)
sw('galvanic_isolation_offset.gif','Ground offset between Board 1 and the box: current with a wire vs through U2 (PC817C)',Vg,[(np.abs(Vg)/0.1,'shared wire (0.1 Ω loop, A)',G.C['b']),(np.zeros_like(Vg)+0.001,'opto: no DC path',G.C['c'])],'ground offset (V)','A',readout=lambda i:'%.1f V offset -> %.0f A in a shared ground vs ~0 through the opto'%(Vg[i],abs(Vg[i])/0.1))
e=views('galv','carrier',['U2','J19'],['/B1_GND','/SYNC_BOX'],co=[dict(ref='U2',text='U2 (PC817C)'),dict(ref='J19',text='J19 (SYNC IN from Board 1)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** J19 brings SYNC_BOX and B1_GND (magenta) only to the LED side of U2 (PC817C).',d3='**Carrier v3 3D.**'))
note('Signals and isolation/Galvanic isolation',e+[('galvanic_isolation_offset.gif','**GIF.** With no conductor between the grounds, an offset makes no current; only light crosses.')],'assets galv_*, galvanic_isolation_offset; Carrier v3 pcb/3d')
# 13 ground loop
A=np.linspace(0,0.5,100); dBdt=2*np.pi*60*10e-6
sw('ground_loop_emf.gif','EMF in a ground loop: V = A · dB/dt (60 Hz, 10 µT stray field assumed)',A*1e4,[(A*dBdt*1e3,'V (mV)',G.C['b'])],'loop area (cm²)','mV',readout=lambda i:'%.0f cm² -> %.2f mV, vs ~3 nV/LSB at gain 128'%(A[i]*1e4,A[i]*dBdt*1e3))
e=views('gloop','carrier',['J8','J20'],['/SHIELD'],co=[dict(ref='J8',text='J8 (LOAD CELL with shield)'),dict(ref='J20',text='J20 (shield jumper)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** Bonding the shield at one point (J20) avoids a second ground path through the load-cell cable.',d3='**Carrier v3 3D.**'))
note('Signals and isolation/Ground loop',e+[('ground_loop_emf.gif','**GIF.** Faraday: a loop of area A in a changing field sees $V=A\\,dB/dt$; break the loop or shrink it.')],'assets gloop_*, ground_loop_emf; Carrier v3 pcb/3d')
finish('b17')
