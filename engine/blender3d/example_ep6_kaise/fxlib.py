import numpy as np,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X,music as M
SR=48000
fx=np.zeros(70*SR)
rg=np.random.default_rng(9);tt=lambda d:np.arange(int(d*SR))/SR;F=M.f_
def braam(f=36.7,d=1.5):
    t=tt(d);x=sum(((f*m*t*(1+dd)+ph)%1)*2-1 for m,ph in((1,0),(2,.3),(3,.6),(4,.1)) for dd in(-.004,.0,.005));e=np.minimum(1,t/.03)*np.exp(-t*2.1);lo=F(x,'low',220);hi=F(x,'low',1400);return np.tanh((lo+hi*np.exp(-t*3.2))*.45)*e
def tick():t=tt(.05);return (np.sin(2*np.pi*3100*t)+.6*np.sin(2*np.pi*4700*t))*np.exp(-t*130)
def heart():t=tt(.4);return np.sin(2*np.pi*np.cumsum(52+30*np.exp(-t*30))/SR)*np.exp(-t*11)
def down(d=.55):t=tt(d);return np.sin(2*np.pi*np.cumsum(520*(1-t/d)**1.8+30)/SR)*np.exp(-t*2)*.8
def chime():t=tt(.9);return sum((np.sin(2*np.pi*f*(t-o))+.35*np.sin(4*np.pi*f*(t-o)))*np.exp(-(t-o)*7)*(t>=o) for f,o in((988,0),(1319,.12)))*.5
def warp(d=1.3):t=tt(d);n=rg.standard_normal(len(t));y=F(n,'band',[300,2600]);return y*(t/d)**2.4*.9+np.sin(2*np.pi*np.cumsum(60+500*(t/d)**2)/SR)*(t/d)**2*.35
def put(x,s,g):p=max(0,int(s*SR));x=x[:len(fx)-p];fx[p:p+len(x)]+=x*g
def sx(k,s,g):
    r=X.render(k)
    if r is None:print('missing',k);return
    x,a,_=r;o=int((s-a)*SR);x=x[max(0,-o):];put(x*g,max(0,o)/SR,1)
def pop3():return chime()[:int(.3*SR)]
def buzz(d=.24):t=tt(d);return np.tanh(np.sin(2*np.pi*172*t)*2+.5*np.sin(2*np.pi*344*t))*np.minimum(1,np.minimum(t/.01,(d-t)/.02))*.5
def amb(d,lo,hi):t=tt(d);x=F(rg.standard_normal(len(t)),'band',[lo,hi]);return x*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def keys(a,d,g=.8,seed=3):
    r=np.random.default_rng(seed);t=a
    while t<a+d:sx('click',t,g*r.uniform(.45,1));t+=r.uniform(.07,.17)
def squelch(d=.35,seed=1):
    r=np.random.default_rng(seed);t=tt(d);f=180+260*np.abs(np.sin(2*np.pi*(5+2*r.random())*t));return F(np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*31*t))+.35*r.standard_normal(len(t)),'band',[150,1500])*np.sin(np.pi*t/d)**.7
def crowd(d,seed=2):t=tt(d);r=np.random.default_rng(seed);x=F(r.standard_normal(len(t)),'band',[380,1900]);return x*(.8+.2*np.sin(2*np.pi*.9*t))*np.minimum(1,np.minimum(t/.1,(d-t)/.12))
def snore(d=.8):t=tt(d);return F(np.random.default_rng(4).standard_normal(len(t)),'band',[90,700])*(.5+.5*np.sign(np.sin(2*np.pi*27*t)))*np.sin(np.pi*t/d)
def wail(d=1.25,seed=5):
    """a cartoon baby's cry, made from scratch"""
    t=tt(d);o=np.zeros(len(t))
    for a,l in((0,.62),(.70,.52)):
        u=np.clip((t-a)/l,0,1);on=(t>=a)&(t<a+l);f=(470+190*np.sin(np.pi*u**.7))*(1+.025*np.sin(2*np.pi*7.5*t));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(k*p)/k**.9 for k in range(1,12));x=np.tanh(x*1.2);x=F(x,'band',[900,1500])*1.0+F(x,'band',[2500,3600])*.6+x*.22;o+=x*on*np.sin(np.pi*u)**.45
    return o/np.abs(o).max()
def box(f,d=1.1):t=tt(d);return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*2*f*t)*np.exp(-t*6)+.18*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*18))*np.exp(-t*4.2)
def boing(d=.5):t=tt(d);return np.sin(2*np.pi*np.cumsum(180+150*np.sin(2*np.pi*9*t)*np.exp(-t*5))/SR)*np.exp(-t*7)
hush=lambda d:amb(d,120,700)
def crack(g=1.):t=tt(.35);return (F(rg.standard_normal(len(t)),'band',[900,6500])*np.exp(-t*95)*1.4+np.sin(2*np.pi*610*t)*np.exp(-t*48)+.7*np.sin(2*np.pi*1180*t)*np.exp(-t*70)+.6*np.sin(2*np.pi*150*t)*np.exp(-t*30))*g
def roar(d,seed=2,r0=.35):t=tt(d);r=np.random.default_rng(seed);x=F(r.standard_normal(len(t)),'band',[320,2400]);y=F(r.standard_normal(len(t)),'band',[1800,4200])*.35;return (x+y)*np.minimum(1,t/r0)*np.minimum(1,(d-t)/.35)
def swish(d=.3):t=tt(d);return F(rg.standard_normal(len(t)),'band',[500,3200])*np.sin(np.pi*t/d)**3