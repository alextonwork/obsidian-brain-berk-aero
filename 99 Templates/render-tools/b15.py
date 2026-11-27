from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 ADS1220
G.bars('ads1220_lsb_by_gain.gif','ADS1220 LSB size vs PGA gain (24-bit, ±Vref/gain, Vref = 3.3 V assumed)',['1','4','16','64','128'],grow([2*3.3/g/2**24*1e9 for g in (1,4,16,64,128)],10),['']*9+['gain 128: ~3 nV/LSB; real resolution is set by noise'],ylabel='nV per LSB',fmt='{:.1f}')
e=views('ads','carrier',['J6','J7','J8'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='J6',text='J6 (ADS1220 #1 socket, P1: analog)'),dict(ref='J7',text='J7 (ADS1220 #1 socket, P2: SPI)'),dict(ref='J8',text='J8 (LOAD CELL)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** ADS1220 #1 module sockets J6/J7 sit 5-7 mm from J8 (load cell), AIN on F.Cu with no vias (DEC-05).',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/ADS1220',e+[('ads1220_lsb_by_gain.gif','**GIF.** $\\text{LSB}=2V_{ref}/(G\\cdot2^{24})$; ADS1220 #2 (J9/J10) reads the pressure channel.')],'assets ads_*, ads1220_lsb_by_gain; Carrier v3 pcb/3d (no Carrier schematic)')
# 2 anti-alias
f=np.logspace(1,6,300); fl=1/(2*np.pi*350*10e-9); fp=1/(2*np.pi*5e3*10e-9)
sw('anti_alias_rc_carrier.gif','Carrier RC filters: C8 load cell (350 Ω assumed), C6 pressure (5 kΩ)',f,[(20*np.log10(1/np.sqrt(1+(f/fl)**2)),'load cell, fc ≈ %.0f kHz'%(fl/1e3),G.C['a']),(20*np.log10(1/np.sqrt(1+(f/fp)**2)),'pressure, fc ≈ %.1f kHz'%(fp/1e3),G.C['b'])],'frequency (Hz)','dB',logx=True,readout=lambda i:'%.3g Hz'%f[i],ylim=(-40,2))
e=views('aa2','carrier',['C8'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='C8',text='C8 (10 nF C0G) across LC_SIG+/-')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** C8 (10 nF C0G, DEC-13) filters the load-cell pair; C6 (10 nF, elsewhere) sits on the divided pressure input at the Teensy end (DEC-07).',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Anti-alias filter',e+[('anti_alias_rc_carrier.gif','**GIF.** $f_c=1/(2\\pi RC)$; the ADS1220 digital filter does the rest of the anti-aliasing.')],'assets aa_*, anti_alias_rc_carrier; Carrier v3 pcb/3d')
# 3 barometer
p=np.linspace(70,101.325,200); h=44330*(1-(p/101.325)**(1/5.255))
sw('barometer_altitude_bmp581.gif','U4 (BMP581): altitude from pressure (standard atmosphere)',p,[(h,'altitude (m)',G.C['a'])],'pressure (kPa)','m',readout=lambda i:'%.2f kPa -> %.0f m (≈ 8.4 m per 0.1 kPa near sea level)'%(p[i],h[i]))
e=views('baro','board1',['U4'],['I2C_SDA','I2C_SCL'],co=[dict(ref='U4',text='U4 (BMP581 barometer), keepout under body')],margin=5,caps=dict(pcb='**Board 1 PCB.** U4 (BMP581) on I2C (green/magenta), with an F.Cu keepout under it (FND-026).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Sensors and measurement/Barometer',e+[('barometer_altitude_bmp581.gif','**GIF.** $h=44330\\,(1-(p/p_0)^{1/5.255})$ m.')],'assets baro_*, barometer_altitude_bmp581; Board 1 pcb/sch/3d')
# 4 Biot-Savart
r=np.linspace(2,40,200); B=4e-7*np.pi*3.8/(2*np.pi*r*1e-3)*1e6
sw('biot_savart_pyro_to_mag.gif','Field from a 3.8 A pyro track at distance r: B = µ0 I / (2π r)',r,[(B,'B (µT)',G.C['b']),(np.full_like(r,50),'Earth field ~50 µT',G.C['c'])],'distance (mm)','µT',logy=True,marks=[(10.6,'rev A limiter to U5')],readout=lambda i:'%.1f mm -> %.0f µT'%(r[i],B[i]))
e=views('biot','board1',['U5','R_PYRO1'],['/B1-4 Pyro/PYRO1_HI'],co=[dict(ref='U5',text='U5 (MMC5983MA magnetometer)'),dict(ref='R_PYRO1',text='R_PYRO1 (4.7 Ω): fire current path')],margin=6,sch=False,caps=dict(pcb='**Board 1 PCB.** FND-005: the pyro limiter sat 10.6 mm from U5 (MMC5983MA); a fire pulse there exceeds Earth\'s field.',d3='**Board 1 3D.**'))
note('Sensors and measurement/Biot-Savart law',e+[('biot_savart_pyro_to_mag.gif','**GIF.** Long straight wire: $B=\\mu_0I/(2\\pi r)$; 3.8 A at 10.6 mm ≈ 72 µT.')],'assets biot_*, biot_savart_pyro_to_mag; Board 1 pcb/3d')
# 5 CJC
Th=np.linspace(0,800,200); Tc=25
sw('cold_junction_type_k.gif','Type K: the measured voltage only sees T_hot − T_cold (~41 µV/°C, linear approx.)',Th,[(0.041*(Th-Tc),'V_tc with cold junction 25 °C (mV)',G.C['a']),(0.041*(Th-45),'cold junction 45 °C (mV)',G.C['b'])],'hot junction (°C)','mV',readout=lambda i:'%.0f °C: %.2f mV vs %.2f mV -> 20 °C error if CJ is wrong'%(Th[i],0.041*(Th[i]-25),0.041*(Th[i]-45)))
e=views('cjc2','carrier',['J14'],[],co=[dict(ref='J14',text='J14 (TC1 MAX31856 breakout)')],margin=5,caps=dict(pcb='**Carrier v3 PCB.** TC1 header J14, one of four MAX31856 breakouts (J14-J17); the carrier keeps each module\'s cold-junction sensor at an even temperature (DEC-06).',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Cold-junction compensation',e+[('cold_junction_type_k.gif','**GIF.** The chip adds back the measured cold-junction temperature, so a hot spot on the module is a direct error.')],'assets cjc_*, cold_junction_type_k; Carrier v3 pcb/3d')
# 6 delta-sigma
N=64; x=0.3; bits=[]; integ=0
for i in range(N):
    integ+=x-(1 if (bits[-1] if bits else 0) else -1); bits.append(1 if integ>0 else 0)
tt=np.arange(N); bs=np.array(bits)*2-1; avg=np.cumsum(bs)/(tt+1)
ts('delta_sigma_bitstream.gif','1-bit delta-sigma: the average of the bitstream equals the input (input = 0.30)',tt,[(bs*0.9,'bitstream (±1)',G.C['b']),(avg,'running average',G.C['c']),(np.full(N,x),'input',G.C['d'])],'modulator clock','',ylim=(-1.2,1.2))
e=views('dsig2','carrier',['J9','J10'],[],co=[dict(ref='J9',text='J9 (ADS1220 #2 P1: pressure)'),dict(ref='J10',text='J10 (ADS1220 #2 P2: SPI)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** ADS1220 #2 sockets J9/J10; #1 sits at J6/J7 by the load cell.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Delta-sigma ADC',e+[('delta_sigma_bitstream.gif','**GIF.** Oversample fast with a crude quantizer, then a digital filter averages: noise is pushed out of the band.')],'assets dsig_*, delta_sigma_bitstream; Carrier v3 pcb/3d')
# 7 hard-iron
th=np.linspace(0,2*np.pi,200)
def draw(ax,fr,n):
    k=fr/(n-1); off=np.array([18,-10])*(1-k)
    ax.plot(45*np.cos(th)+off[0],45*np.sin(th)+off[1],color=G.C['b'] if k<0.5 else G.C['c'],lw=2)
    ax.plot([off[0]],[off[1]],'+',color='y',ms=12); ax.axhline(0,color='#444'); ax.axvline(0,color='#444')
    ax.text(0,58,'raw: circle centred at (%.0f, %.0f) µT'%tuple(off) if k<0.95 else 'offset removed: centred at 0',ha='center',fontsize=9,color=G.FG)
    ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
G.scene('hard_iron_offset.gif','Hard-iron calibration: subtract the circle centre (values illustrative)',draw,n=16,fps=4,xlim=(-75,75),ylim=(-65,68))
e=views('hardiron','board1',['U5','C38'],['/B1-2 MCU and sensors/MAG_CAP'],co=[dict(ref='U5',text='U5 (MMC5983MA magnetometer)')],margin=6,caps=dict(pcb='**Board 1 PCB.** U5 (MMC5983MA): nearby steel and steady currents add a fixed offset that calibration removes.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Sensors and measurement/Hard-iron calibration',e+[('hard_iron_offset.gif','**GIF.** Rotate the board; the readings trace a sphere whose centre is the hard-iron offset.')],'assets hardiron_*, hard_iron_offset; Board 1 pcb/sch/3d')
# 8 IMU
tt=np.linspace(0,4,300); gz=200*np.sin(2*np.pi*0.5*tt); ang=np.cumsum(gz)*(tt[1]-tt[0])
ts('imu_gyro_integration.gif','U2 (BMI088): gyro rate integrates to angle; accel sees gravity (illustrative motion)',tt,[(gz/100,'gyro z (×100 °/s)',G.C['a']),(ang/100,'angle (×100 °)',G.C['b'])],'time (s)','',ylim=(-2.4,2.6))
e=views('imu','board1',['U2','U3'],[],co=[dict(ref='U2',text='U2 (BMI088 6-axis IMU)'),dict(ref='U3',text='U3 (ADXL375 ±200 g accel)')],margin=6,caps=dict(pcb='**Board 1 PCB.** U2 (BMI088) for attitude and U3 (ADXL375) for high-g events.',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Sensors and measurement/IMU',e+[('imu_gyro_integration.gif','**GIF.** $\\theta=\\int\\omega\\,dt$: any gyro bias integrates into drift, so attitude filters blend in the accelerometer.')],'assets imu_*, imu_gyro_integration; Board 1 pcb/sch/3d')
# 9 inst amp
tt=np.linspace(0,1,400); cm=1.5+0.5*np.sin(2*np.pi*5*tt); dif=0.006*np.sin(2*np.pi*1*tt)
ts('inst_amp_ina333_lc1.gif','U12 (INA333): G = 1 + 100k/RG = 100 with RG 1.01k; the common mode drops out',tt,[(cm+dif/2,'IN+ (V)',G.C['a']),(cm-dif/2,'IN- (V)',G.C['d']),(100*dif+1.65,'OUT (V)',G.C['c'])],'time (s)','V',ylim=(0.5,2.6))
e=views('ina','lc1',['U12'],['INA_INP','INA_INN','LOOP_ADC'],co=[dict(ref='U12',text='U12 (INA333AIDGKR, G = 100)')],margin=6,caps=dict(pcb='**LC1 PCB.** U12 (INA333) reads the igniter loop through 100 kΩ input resistors (spec D26).',sch='**LC1 schematic.** RG on INA_RG1/RG2.'))
note('Sensors and measurement/Instrumentation amplifier',e+[('inst_amp_ina333_lc1.gif','**GIF.** Only $V_+-V_-$ is amplified; the volts of common-mode are rejected.')],'assets ina_*, inst_amp_ina333_lc1; LC1 pcb/sch')
# 10 load cell
F=np.linspace(0,100,100)
sw('load_cell_output.gif','Load cell output at 2 mV/V (assumed) vs AVDD_SEL excitation',F,[(2*3.3*F/100,'3.3 V excitation (mV)',G.C['a']),(2*5.0*F/100,'5 V excitation (mV)',G.C['b'])],'load (% of capacity)','mV',readout=lambda i:'%.0f %%: %.2f mV (3.3 V) / %.2f mV (5 V)'%(F[i],6.6*F[i]/100,10*F[i]/100))
e=views('lcell','carrier',['J8','J4'],['/LC_SIG+','/LC_SIG-','/AVDD_SEL'],co=[dict(ref='J8',text='J8 (LOAD CELL: EXC, SIG±, SHIELD)'),dict(ref='J4',text='J4 (AVDD 3V3/5V select)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** J8 (load cell) gets AVDD_SEL as excitation; J4 picks 3.3 V or +5VA.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Load cell',e+[('load_cell_output.gif','**GIF.** Output is mV per volt of excitation; full scale is only millivolts, hence gain 128.')],'assets lcell_*, load_cell_output; Carrier v3 pcb/3d')
# 11 MAX31856
tt=np.linspace(0,8,800)
cs=[np.where(((tt>=2*i+0.2)&(tt<2*i+1.6)),0,1) for i in range(4)]
ts('max31856_cs_sequence.gif','Shared SPI0: the Teensy pulls one CS low at a time to read TC1..TC4',tt,[(cs[i]*0.7+3-i,'CS_TC%d'%(i+1),[G.C['a'],G.C['b'],G.C['c'],G.C['d']][i]) for i in range(4)],'time (ms, illustrative)','',ylim=(-0.3,3.9))
e=views('max','carrier',['J14','J15'],['/SCK0','/MISO0'],co=[dict(ref='J14',text='J14 (TC1 MAX31856 breakout)'),dict(ref='J15',text='J15 (TC2)')],margin=5,caps=dict(pcb='**Carrier v3 PCB.** MAX31856 breakouts share SCK0/MISO0 (green/magenta) with separate chip selects.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/MAX31856',e+[('max31856_cs_sequence.gif','**GIF.** Four MAX31856 share SCK0/MISO0/MOSI0; only the selected one drives MISO. Each digitises one thermocouple with built-in cold-junction compensation.')],'assets max_*, max31856_carrier_tc; Carrier v3 pcb/3d')
finish('b15')
