from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 I2C
Rp=np.linspace(1e3,10e3,100); Cb=50e-12
sw('i2c_pullup_rise_time.gif','I2C rise time t_r ≈ 0.847 R C (bus C = 50 pF assumed); Board 1 uses 2.2k',Rp/1e3,[(0.847*Rp*Cb*1e9,'t_r (ns)',G.C['a']),(np.full_like(Rp,300),'400 kHz limit 300 ns',G.C['b'])],'pull-up (kΩ)','ns',marks=[(2.2,'R25/R26 2.2k')],readout=lambda i:'%.1fk -> %.0f ns'%(Rp[i]/1e3,0.847*Rp[i]*Cb*1e9))
e=views('i2c2','board1',['R25','R26'],['I2C_SDA','I2C_SCL'],co=[dict(ref='R25',text='R25 (2.2k SDA pull-up)'),dict(ref='R26',text='R26 (2.2k SCL pull-up)')],margin=5,caps=dict(pcb='**Board 1 PCB.** R25/R26 (2.2 kΩ) pull up I2C_SDA/SCL near A1 (Teensy 4.1); the bus runs to U4 (BMP581), U5 (MMC5983MA) and U8 (BQ25622).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/I2C',e+[('i2c_pullup_rise_time.gif','**GIF.** Open-drain lines rise only through the pull-up: smaller R = faster edge, more sink current.')],'assets i2c_*, i2c_pullup_rise_time; Board 1 pcb/sch/3d')
# 2 UDP link
N=np.arange(1,61)
sw('lc1_udp_datagram_size.gif','Box datagram: 28-byte header + N × 16-byte records + 4-byte CRC32',N,[(28+16*N+4,'bytes',G.C['a']),(np.full(len(N),1472),'one UDP payload in 1500 MTU',G.C['b'])],'records per datagram','bytes',readout=lambda i:'N = %d -> %d bytes'%(N[i],28+16*N[i]+4))
e=views('udp2','lc1',['J14'],['ETH_CS','ETH_INT'],co=[dict(ref='J14',text='J14 (ETHERNET module)')],margin=6,caps=dict(pcb='**LC1 PCB.** Box data arrives on UDP 9000 via J14; LC1 sends log-only FIRE events on UDP 9001 (DEC-007).',sch='**LC1 schematic.**'))
note('Signals and isolation/LC1 UDP link',e+[('lc1_udp_datagram_size.gif','**GIF.** Layout from protocol draft v0.2; LC1 shows NO DATA after 0.5 s of silence.')],'assets udp_*, lc1_udp_datagram_size; LC1 pcb/sch')
# 3 LoRa
SF=np.arange(7,13); toa=[(2**sf/125e3)*(8+4.25+ max(math.ceil((8*20-4*sf+28+16)/(4*sf)),0)*5)*1e3 for sf in SF]
G.bars('lora_time_on_air.gif','RFM96W (SX1276) time on air for a 20-byte packet, 125 kHz, CR 4/5 (approx.)',['SF%d'%s for s in SF],grow(toa,10),['']*9+['higher SF: longer range, fewer packets per second'],ylabel='ms',fmt='{:.0f}')
e=views('lora','board1',['J_RADIO1'],['RADIO_SCK','RADIO_NSS'],co=[dict(ref='J_RADIO1',text='J_RADIO1 (RFM96W breakout, 433 MHz)')],margin=6,caps=dict(pcb='**Board 1 PCB.** J_RADIO1 (RFM96W breakout) on SPI1: RADIO_SCK and RADIO_NSS highlighted.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/LoRa radio link',e+[('lora_time_on_air.gif','**GIF.** LoRa trades data rate for sensitivity: each SF step roughly doubles the time on air.')],'assets lora_*, lora_time_on_air; Board 1 pcb/sch/3d')
# 4 memory LCD
G.bars('memory_lcd_power.gif','LC1 display current by phase (spec/loads.yaml, Sharp memory LCD)',['safe/armed (1 Hz)','sequence/peak'],grow([0.015,0.04],10),['']*9+['tens of µA: no backlight, pixels hold their state'],ylabel='mA',fmt='{:.3f}')
e=views('mlcd','lc1',['J13'],['DISP_CS','DISP_EXTCOM'],co=[dict(ref='J13',text='J13 (DISPLAY: Adafruit 4694 Sharp 2.7 in)')],margin=6,caps=dict(pcb='**LC1 PCB.** J13 (JST-XH) cables to the Sharp memory LCD: SPI plus DISP_CS and DISP_EXTCOM (DEC-006).',sch='**LC1 schematic.**'))
note('Signals and isolation/Memory LCD',e+[('memory_lcd_power.gif','**GIF.** EXTCOM toggles the liquid-crystal polarity about once a second; nothing else draws power while static.')],'assets mlcd_*, memory_lcd_power; LC1 pcb/sch')
# 5 optocoupler
If=np.linspace(0,10,100); Ic=np.minimum(If*2.0,3.3/10)
sw('optocoupler_ctr_sync.gif','SYNC opto: Ic = CTR·If vs the 0.33 mA R9 needs (CTR 2 assumed)',If,[(If*2.0,'available Ic = CTR·If (mA)',G.C['a']),(np.full_like(If,0.33),'needed: 3.3 V / 10k = 0.33 mA',G.C['b'])],'LED current If (mA)','mA',marks=[(2.1,'(3.3-1.2)/1k ≈ 2.1 mA')],readout=lambda i:'If %.1f mA -> up to %.1f mA (saturated if > 0.33)'%(If[i],If[i]*2))
e=views('opto','carrier',['U2','R9'],['/SYNC_IN','/SYNC_BOX'],co=[dict(ref='U2',text='U2 (PC817C optocoupler)'),dict(ref='R9',text='R9 (10k pull-up to 3V3)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** U2 (PC817C): LED side from J19 (SYNC_BOX), transistor pulls SYNC_IN (green) low against R9 (10 kΩ).',d3='**Carrier v3 3D.**'))
note('Signals and isolation/Optocoupler',e+[('optocoupler_ctr_sync.gif','**GIF.** With ~6× more transistor current than needed, the output saturates cleanly even as CTR ages.')],'assets opto_*, optocoupler_ctr_sync; Carrier v3 pcb/3d')
# 6 pull-up
tt=np.linspace(0,4,400); C=50e-12
def rc(R): return 3.3*(1-np.exp(-np.mod(tt,2)*1e-6/(R*C)))*(np.mod(tt,2)>0)*(np.floor(tt)%2==0)+0
ts('pullup_rise_compare.gif','Open-drain release: line rises through the pull-up (50 pF assumed)',tt,[(np.where(np.floor(tt)%2==0,3.3*(1-np.exp(-(tt%1)*1e-6/(2.2e3*C))),0),'2.2k',G.C['c']),(np.where(np.floor(tt)%2==0,3.3*(1-np.exp(-(tt%1)*1e-6/(10e3*C))),0),'10k',G.C['a']),(np.where(np.floor(tt)%2==0,3.3*(1-np.exp(-(tt%1)*1e-6/(47e3*C))),0),'47k',G.C['b'])],'time (µs)','V',ylim=(-0.2,3.6))
e=views('pullup','carrier',['R9'],['/SYNC_IN'],co=[dict(ref='R9',text='R9 (10k): SYNC_IN pull-up')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** R9 (10 kΩ) sets SYNC_IN high until the opto pulls it low.',d3='**Carrier v3 3D.**'))
note('Signals and isolation/Pull-up resistor',e+[('pullup_rise_compare.gif','**GIF.** $\\tau=RC$: the pull-up value is a trade between edge speed and current. Board 1 I2C uses 2.2k (R25/R26).')],'assets pullup_*, pullup_rise_compare; Carrier v3 pcb/3d')
# 7 encoder
tt=np.linspace(0,8,800); ph=np.where(tt<4,tt,8-tt)
A=(np.floor(ph*2)%2==0).astype(float); B=(np.floor(ph*2+0.5)%2==0).astype(float)
ts('quadrature_encoder_ab.gif','Encoder A/B 90° apart: A leads B = clockwise, B leads A = counter-clockwise',tt,[(A*0.8+1.2,'A',G.C['a']),(B*0.8,'B',G.C['b'])],'time (turning CW, then CCW)','',ylim=(-0.2,2.3))
e=views('enc','lc1',['J11'],['ENC_A_RAW','ENC_B_RAW'],co=[dict(ref='J11',text='J11 (VIEW KNOB: A, B, push)')],margin=6,caps=dict(pcb='**LC1 PCB.** J11 view-knob encoder with 10 kΩ pull-ups (DEC-009).',sch='**LC1 schematic.**'))
note('Signals and isolation/Quadrature encoder',e+[('quadrature_encoder_ab.gif','**GIF.** Read the other channel on each edge of one: the sign gives direction.')],'assets enc_*, quadrature_encoder_ab; LC1 pcb/sch')
# 8 reflection
ZL=np.linspace(20,120,200); G_=(ZL-50)/(ZL+50)
sw('reflection_coefficient.gif','Γ = (Z_L − Z0)/(Z_L + Z0) with Z0 = 50 Ω',ZL,[(G_,'Γ',G.C['a'])],'load / line impedance (Ω)','Γ',marks=[(51,'REV-B feed 51 Ω'),(68,'rev A 68 Ω')],readout=lambda i:'%.0f Ω -> Γ = %.3f (%.1f %% power reflected)'%(ZL[i],G_[i],100*G_[i]**2))
e=views('refl','board1',['J_GPS1','U6'],['/B1-3 GPS and radio/GPS_RF_IN'],co=[dict(ref='J_GPS1',text='J_GPS1 (U.FL)'),dict(ref='U6',text='U6 (MAX-M10S)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-007: the GPS feed went from 18 mm at ~68 Ω to 6.1 mm at 51 Ω.',d3='**Board 1 3D.**'))
note('Signals and isolation/Reflection',e+[('reflection_coefficient.gif','**GIF.** 68 Ω on a 50 Ω system reflects ~2.3 % of the power; 51 Ω is ~0.01 %.')],'assets refl_*, reflection_coefficient; Board 1 pcb/3d')
# 9 SPI
tt=np.linspace(0,8,800); clk=((tt%1)<0.5).astype(float); data=[1,0,1,1,0,0,1,0]; mosi=np.array([data[min(7,int(t))] for t in tt])
ts('spi_mode0_byte.gif','SPI mode 0: MOSI changes on falling SCK, sampled on rising (byte 0xB2)',tt,[(clk*0.8+2.2,'SCK',G.C['d']),(mosi*0.8+1.1,'MOSI',G.C['a']),(np.zeros_like(tt),'CS (low = selected)',G.C['b'])],'bit','',ylim=(-0.3,3.2))
e=views('spi2','board1',['U2','U3'],['/B1-2 MCU and sensors/SPI0_SCK','/B1-2 MCU and sensors/SPI0_MOSI'],co=[dict(ref='U2',text='U2 (BMI088)'),dict(ref='U3',text='U3 (ADXL375)')],margin=5,sch=False,caps=dict(pcb='**Board 1 PCB.** SPI0 SCK/MOSI from A1 (Teensy 4.1) to U2 (BMI088) and U3 (ADXL375); the radio uses SPI1.',d3='**Board 1 3D.**'))
note('Signals and isolation/SPI',e+[('spi_mode0_byte.gif','**GIF.** Full duplex: one bit out on MOSI and one in on MISO per clock.')],'assets spi_*, spi_mode0_byte; Board 1 pcb/3d')
# 10 SYNC
tt=np.linspace(0,40,800); b1=np.where((tt>10)&(tt<20),3.3,0); box=np.where((tt>10.02)&(tt<20.03),0,3.3)
ts('sync_pulse_timeline.gif','Board 1 SYNC ~10 ms pulse; box sees a falling edge via the opto',tt,[(b1+0.1,'Board 1 SYNC_BOX',G.C['a']),(box-4,'box SYNC_IN (offset −4 V)',G.C['c'])],'time (ms)','V',ylim=(-4.5,4))
e=views('sync','board1',['J_BOX1','R56','R55'],['SYNC_BOX','SYNC_MCU'],co=[dict(ref='J_BOX1',text='J_BOX1 (JST-GH 2p to the box opto)'),dict(ref='R56',text='R56 (1k): LED current'),dict(ref='R55',text='R55 (100k pull-down)')],margin=5,caps=dict(pcb='**Board 1 PCB.** SYNC_MCU through R56 (1 kΩ) to J_BOX1; R55 (100 kΩ) keeps it low at reset.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Signals and isolation/SYNC link Board 1 to box',e+[('sync_pulse_timeline.gif','**GIF.** One edge timestamps ignition in the box log without joining the grounds (opto U2 on the carrier).')],'assets sync_*, sync_pulse_timeline; Board 1 pcb/sch/3d')
# 11 static IP
def draw(ax,fr,n):
    k=min(2,fr//(n//3))
    ax.text(5,3.6,'subnet 192.168.50.0/24, netmask 255.255.255.0, no router, no DHCP',ha='center',fontsize=9,color=G.FG)
    for i,(nm,ip) in enumerate([('LC1','192.168.50.30'),('static test box','192.168.50.x'),('laptop','192.168.50.x')]):
        ax.add_patch(plt.Rectangle((0.5+i*3.2,1.5),2.8,1.2,fc=G.C['b'] if i==k else '#16233b',ec=G.FG)); ax.text(1.9+i*3.2,2.1,'%s\n%s'%(nm,ip),ha='center',va='center',fontsize=8,color=G.FG)
G.scene('static_ip_subnet.gif','Static addressing on the test stand',draw,n=12,fps=2,xlim=(0,10),ylim=(1,4))
e=views('sip','lc1',['J14'],[],co=[dict(ref='J14',text='J14 (Ethernet): LC1 = 192.168.50.30')],margin=6,caps=dict(pcb='**LC1 PCB.** Its address is fixed in firmware (DEC-007).',sch='**LC1 schematic.**'))
note('Signals and isolation/Static IP addressing',e+[('static_ip_subnet.gif','**GIF.** Every device has a hand-set address in one /24, so the link works with no infrastructure.')],'assets sip_*, static_ip_subnet; LC1 pcb/sch')
# 12 status lamps
names=['POWER','CHG','ARMED','HOT','SAFE','CONT g','CONT r','READY','HOLD','CDOWN','ABORT','FAULT']
seq=[{'POWER','SAFE'},{'POWER','ARMED','CONT r'},{'POWER','ARMED','CONT g','READY'},{'POWER','ARMED','CONT g','HOLD'},{'POWER','ARMED','CONT g','CDOWN'},{'POWER','ARMED','HOT','CDOWN'}]
labs=['SAFE','ARMED (no continuity)','READY','HOLD','COUNTDOWN','FIRE (HOT lamp from HS_EN)']
cols={'POWER':G.C['c'],'CHG':G.C['d'],'ARMED':G.C['b'],'HOT':G.C['b'],'SAFE':G.C['c'],'CONT g':G.C['c'],'CONT r':G.C['b'],'READY':G.C['c'],'HOLD':G.C['d'],'CDOWN':G.C['d'],'ABORT':G.C['b'],'FAULT':G.C['b']}
def draw(ax,fr,n):
    k=min(5,fr//3)
    for i,nm in enumerate(names):
        on=nm in seq[k]; ax.add_patch(plt.Circle((0.6+i*0.8,2),0.28,fc=cols[nm] if on else '#222',ec=G.FG)); ax.text(0.6+i*0.8,1.4,nm,ha='center',fontsize=6.5,color=G.FG,rotation=45)
    ax.text(5,3,'state: '+labs[k],ha='center',fontsize=10,color=G.FG)
G.scene('lc1_status_lamps.gif','LC1 front-panel lamp row through a normal attempt (illustrative pattern)',draw,n=20,fps=3,xlim=(0,10),ylim=(0.8,3.4))
e=views('lamps','lc1',['D5','D13','D16'],[],co=[dict(ref='D5',text='D5 (ARMED red)'),dict(ref='D13',text='D13 (SAFE green)'),dict(ref='D16',text='D16 (READY green)')],margin=5,caps=dict(pcb='**LC1 PCB.** The 12 lamps sit in one row on the board edge for light pipes (DEC-016).',sch='**LC1 schematic.**'))
note('Signals and isolation/Status lamps',e+[('lc1_status_lamps.gif','**GIF.** ARMED and HOT are driven by hardware (ARM rail, HS_EN), so they tell the truth even if firmware hangs.')],'assets lamps_*, lc1_status_lamps; LC1 pcb/sch')
finish('b18')
