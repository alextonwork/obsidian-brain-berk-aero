import math, sys
h,t,er=0.2104,0.035,4.4
def agmK(k):
    a,b=1.0,math.sqrt(1-k*k)
    for _ in range(30): a,b=(a+b)/2,math.sqrt(a*b)
    return math.pi/2/a
def ms(w):
    u=w/h; du=(t/h/math.pi)*math.log(1+4*math.e/(t/h*(1/math.tanh(math.sqrt(6.517*u)))**2)); ur=u+0.5*(1+1/math.cosh(math.sqrt(er-1)))*du
    f=6+(2*math.pi-6)*math.exp(-(30.666/ur)**0.7528); z=60*math.log(f/ur+math.sqrt(1+4/ur/ur))
    a=1+math.log((ur**4+(ur/52)**2)/(ur**4+0.432))/49+math.log(1+(ur/18.1)**3)/18.7; bb=0.564*((er-0.9)/(er+3))**0.053
    e=(er+1)/2+(er-1)/2*(1+10/ur)**(-a*bb); return z/math.sqrt(e)
def cpwg(w,s):
    k=w/(w+2*s); k3=math.tanh(math.pi*w/4/h)/math.tanh(math.pi*(w+2*s)/4/h)
    r=lambda k: agmK(k)/agmK(math.sqrt(1-k*k))
    e=(1+er*r(k3)/r(k))/(1+r(k3)/r(k)); return 60*math.pi/math.sqrt(e)/(r(k)+r(k3))
