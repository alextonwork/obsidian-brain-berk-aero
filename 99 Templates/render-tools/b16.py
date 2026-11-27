from batchlib import *
import math, rtlib
d1=db('board1'); dl=db('lc1'); dc=db('carrier')
sw=G.sweep; ts=G.timeseries
# 1 MEMS stress
G.bars('mems_stress_fnd025.gif','U2 (BMI088) no-go area: copper under the body before/after CHG-008 (FND-025)',['vias under body','tracks under body','F.Cu keepout areas'],[ [3*min(1,k/5),1*min(1,k/5),0] if k<10 else [0,0,1] for k in range(14)],['rev before r36']*10+['r36: vias moved to the pad row, MISO link moved out, keepout added']*4,ylabel='count',fmt='{:.0f}')
e=views('mems','board1',['U2'],['/B1-2 MCU and sensors/SPI0_SCK','/B1-2 MCU and sensors/SPI0_MISO'],co=[dict(ref='U2',text='U2 (BMI088): keepout keep_U2_BMI088 under the body')],margin=4,caps=dict(pcb='**Board 1 PCB.** U2 (BMI088): SCK/MISO vias now sit at the east body edge, outside the keepout (FND-025 residual).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Sensors and measurement/MEMS package stress',e+[('mems_stress_fnd025.gif','**GIF.** Copper and vias under an LGA MEMS part stress the die and shift its offset; the datasheet marks the area as a wiring no-go.')],'assets mems_*, mems_stress_fnd025; Board 1 pcb/sch/3d')
# 2 magnetometer
def draw(ax,fr,n):
    a=2*np.pi*fr/n; ax.add_patch(plt.Circle((0,0),1,fc='none',ec='#555'))
    ax.annotate('',xy=(0,1.1),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=G.C['c'],lw=2)); ax.text(0,1.2,'N (Earth field)',ha='center',fontsize=8,color=G.C['c'])
    ax.annotate('',xy=(math.sin(a),math.cos(a)),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=G.C['b'],lw=3))
    ax.text(0,-1.35,'board heading %.0f°: Bx = %.2f, By = %.2f (normalised)'%(math.degrees(a)%360,math.sin(-a),math.cos(a)),ha='center',fontsize=8.5,color=G.FG)
    ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
G.scene('magnetometer_heading.gif','U5 (MMC5983MA): heading = atan2(By, Bx) of the horizontal field',draw,n=24,fps=6,xlim=(-1.6,1.6),ylim=(-1.6,1.45))
e=views('mag','board1',['U5'],['/B1-2 MCU and sensors/MAG_CAP'],co=[dict(ref='U5',text='U5 (MMC5983MA 3-axis magnetometer)')],margin=5,caps=dict(pcb='**Board 1 PCB.** U5 (MMC5983MA) with its MAG_CAP set/reset capacitor (green), kept away from pyro current (FND-005).',sch='**Board 1 schematic.**',d3='**Board 1 3D.**'))
note('Sensors and measurement/Magnetometer',e+[('magnetometer_heading.gif','**GIF.** Heading comes from the field direction in the board frame (after hard/soft-iron calibration).')],'assets mag_*, magnetometer_heading; Board 1 pcb/sch/3d')
# 3 pressure transducer
P=np.linspace(0,100,100); Vo=0.5+4.0*P/100
sw('pressure_transducer_divider.gif','Pressure sender 0.5-4.5 V (assumed) and the R1/R2 (7.5k/15k) divider to Teensy A0',P,[(Vo,'sender out (V)',G.C['a']),(Vo*15/22.5,'PRESS_A0 (V)',G.C['c'])],'pressure (% of range)','V',readout=lambda i:'%.0f %%: %.2f V -> A0 %.2f V'%(P[i],Vo[i],Vo[i]*2/3))
e=views('press2','carrier',['J11','J13'],['/PRESS_SIG','/PRESS_A0'],co=[dict(ref='J11',text='J11 (PRESSURE sender)'),dict(ref='J13',text='J13 (route: A0 divider or ADC)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** PRESS_SIG (green) from J11 to J13, which sends it to the A0 divider or to ADS1220 #2.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Pressure transducer',e+[('pressure_transducer_divider.gif','**GIF.** The divider scales 4.5 V to 3.0 V for the 3.3 V Teensy input; the dividers sit at the Teensy end (DEC-07).')],'assets press_*, pressure_transducer_divider; Carrier v3 pcb/3d')
# 4 PGA
G.bars('pga_range_vs_gain.gif','ADS1220 input range ±Vref/G (Vref 3.3 V) vs a 6.6 mV full-scale load cell',['G=1','G=8','G=32','G=64','G=128'],grow([3300/g for g in (1,8,32,64,128)],10),['']*9+['G=128: ±25.8 mV range; the 6.6 mV signal uses ~13 %'],ylabel='± mV',fmt='{:.1f}')
e=views('pga','carrier',['J6'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='J6',text='J6 (ADS1220 #1: PGA at the AIN pins)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** The load-cell pair enters ADS1220 #1 (J6), whose PGA sets the gain.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Programmable gain amplifier',e+[('pga_range_vs_gain.gif','**GIF.** Gain shrinks the input range so a mV signal spans more codes, until noise or headroom limits it.')],'assets pga_*, pga_range_vs_gain; Carrier v3 pcb/3d')
# 5 ratiometric
tt=np.linspace(0,10,300); av=3.3+0.15*np.sin(2*np.pi*0.3*tt); sig=2e-3*av*0.5
ts('ratiometric_load_cell.gif','Excitation and reference from the same AVDD: drift cancels in the ratio',tt,[(av,'AVDD_SEL (V)',G.C['d']),(sig*500,'bridge out (mV × 0.5)',G.C['b']),(np.full_like(tt,2.4),'code ∝ out/ref (constant)',G.C['c'])],'time (s)','',ylim=(1.3,3.7))
e=views('ratio','carrier',['J4','J8'],['/AVDD_SEL'],co=[dict(ref='J4',text='J4 (AVDD 3V3/5V select)'),dict(ref='J8',text='J8 (LOAD CELL): EXC = AVDD_SEL')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** AVDD_SEL (green) is both the load-cell excitation on J8 and the ADC supply chosen on J4.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Ratiometric measurement',e+[('ratiometric_load_cell.gif','**GIF.** $\\text{code}\\propto V_{out}/V_{ref}=k$: supply ripple shows up in both and divides out (when the ADC reference is AVDD).')],'assets ratio_*, ratiometric_load_cell; Carrier v3 pcb/3d')
# 6 self-heating
G.bars('self_heating_bridge.gif','Power in a 350 Ω load-cell bridge (assumed) vs excitation choice on J4',['3.3 V','5.0 V'],grow([3.3**2/350*1e3,5**2/350*1e3],10),['']*9+['5 V doubles the heat for 1.5× the signal'],ylabel='mW',fmt='{:.0f}')
e=views('selfheat','carrier',['J4'],['/AVDD_SEL'],co=[dict(ref='J4',text='J4 (AVDD 3V3/5V)')],margin=8,caps=dict(pcb='**Carrier v3 PCB.** J4 picks the excitation, which sets the bridge self-heating.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Sensor self-heating',e+[('self_heating_bridge.gif','**GIF.** $P=V^2/R$: higher excitation means more signal but more heat in the gauges.')],'assets selfheat_*, self_heating_bridge; Carrier v3 pcb/3d')
# 7 strain gauge
eps=np.linspace(0,1500,100)
sw('strain_gauge_gf.gif','Strain gauge: ΔR/R = GF·ε (GF = 2, R = 350 Ω)',eps,[(350*2*eps*1e-6*1000,'ΔR (mΩ)',G.C['a'])],'strain (µε)','mΩ',readout=lambda i:'%.0f µε -> ΔR = %.0f mΩ (%.3f %%)'%(eps[i],350*2*eps[i]*1e-3,2*eps[i]*1e-4))
e=views('strain','carrier',['J8'],['/LC_SIG+','/LC_SIG-'],co=[dict(ref='J8',text='J8 (LOAD CELL: 4 gauges inside)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** The strain gauges sit inside the load cell wired to J8.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Strain gauge',e+[('strain_gauge_gf.gif','**GIF.** Resistance changes are tiny (fractions of an ohm), so a bridge and high gain are needed.')],'assets strain_*, strain_gauge_gf; Carrier v3 pcb/3d')
# 8 tare
tt=np.linspace(0,10,300); raw=1250+np.where(tt>5,800,0)+np.random.default_rng(1).normal(0,8,300)
ts('tare_load_cell.gif','Tare: average the empty reading, then subtract (counts illustrative)',tt,[(raw,'raw counts',G.C['b']),(raw-1250,'after tare',G.C['c'])],'time (s)','counts',ylim=(-100,2200))
e=views('tare','carrier',['J8','J6'],['/LC_SIG+'],co=[dict(ref='J8',text='J8 (LOAD CELL)'),dict(ref='J6',text='J6 (ADS1220 #1)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** Load cell to ADS1220 #1: tare removes the cell and stand offset before a static fire.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Tare and calibration',e+[('tare_load_cell.gif','**GIF.** $F=k\\,(c-c_0)$: tare finds $c_0$, a known mass finds $k$.')],'assets tare_*, tare_load_cell; Carrier v3 pcb/3d')
# 9 thermocouple
T=np.linspace(0,1000,200); Vk=0.0405*T+3e-6*T**2-2e-9*T**3
sw('thermocouple_type_k.gif','Type K EMF vs temperature (cold junction 0 °C; polynomial approximation)',T,[(Vk,'EMF (mV)',G.C['a'])],'hot junction (°C)','mV',readout=lambda i:'%.0f °C -> %.2f mV'%(T[i],Vk[i]))
e=views('tc','carrier',['J14'],['/SCK0'],co=[dict(ref='J14',text='J14 (TC1: thermocouple on a MAX31856 breakout)')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** TC1 header J14; the probe wires land on the breakout, not on the carrier.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Thermocouple',e+[('thermocouple_type_k.gif','**GIF.** About 41 µV/°C: the two metals make the voltage, set by the temperature difference along the wire.')],'assets tc_*, thermocouple_type_k; Carrier v3 pcb/3d')
# 10 divider
Rb=np.linspace(5e3,30e3,100)
sw('voltage_divider_carrier.gif','Vout = Vin · R2/(R1+R2); carrier R1 7.5k over R2 15k, Vin 4.5 V',Rb/1e3,[(4.5*Rb/(7.5e3+Rb),'Vout (V)',G.C['a'])],'R2 (kΩ)','V',marks=[(15,'R2 = 15k -> 3.0 V')],readout=lambda i:'R2 %.1fk -> %.2f V, source R = %.1f kΩ'%(Rb[i]/1e3,4.5*Rb[i]/(7.5e3+Rb[i]),7.5*Rb[i]/1e3/(7.5+Rb[i]/1e3)))
e=views('div','carrier',['R1','R2','R3','R4'],['/PRESS_A0','/RAIL5V_A1'],co=[dict(ref='R1',text='R1 (7.5k) / R2 (15k): pressure'),dict(ref='R3',text='R3 (15k) / R4 (7.5k): 5 V rail monitor')],margin=5,caps=dict(pcb='**Carrier v3 PCB.** Two dividers at the Teensy end: R1/R2 for PRESS_A0 (green), R3/R4 for the +5 V monitor on A1 (magenta, 5 V → 1.67 V).',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Voltage divider',e+[('voltage_divider_carrier.gif','**GIF.** Ratio sets the scale; the parallel resistance sets the source impedance the ADC sees.')],'assets div_*, voltage_divider_carrier; Carrier v3 pcb/3d')
# 11 Wheatstone
d=np.linspace(-1,1,100)
sw('wheatstone_bridge_output.gif','Full bridge (4 active gauges): Vout = Vexc · ΔR/R (Vexc 3.3 V)',d,[(3.3*d/100*1000,'Vout (mV)',G.C['a'])],'ΔR/R (%)','mV',readout=lambda i:'ΔR/R %.2f %% -> %.2f mV'%(d[i],33*d[i]))
e=views('bridge','carrier',['J8','C8'],['/LC_SIG+','/LC_SIG-','/AVDD_SEL'],co=[dict(ref='J8',text='J8 (LOAD CELL bridge: EXC, SIG+, SIG-)'),dict(ref='C8',text='C8 (10 nF C0G) across the outputs')],margin=6,caps=dict(pcb='**Carrier v3 PCB.** Bridge excitation AVDD_SEL and outputs LC_SIG± at J8.',d3='**Carrier v3 3D.**'))
note('Sensors and measurement/Wheatstone bridge',e+[('wheatstone_bridge_output.gif','**GIF.** The balanced bridge reads 0 V at no load; only the imbalance shows, doubling as temperature compensation.')],'assets bridge_*, wheatstone_bridge_output; Carrier v3 pcb/3d')
finish('b16')
