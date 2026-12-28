MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03
SEG=[('h1','fast_chase',68,40),('h2','fast_front',74,33),('n1','duo_c',20,54),('m1','map',0,82),('c1','veg_intro',100,32),('c2','par2_chase',10,24),('c3','lon_drone',40,24),('c4','duos_b',30,40),('w1','story',0,112),('j1','jq_low',0,44),('j2','jq_top',0,60),('j3','jq_low',42,76),('t1','tyre_a',5,66),('t2','fly_wheel',10,42),('r1','duos_a',60,48),('r2','parr2_chase',20,20),('r3','drift_a',20,34),('e1','lic',110,46),('e2','lic2',228,42),('f1','stack',0,72),('x1','veg_orbit',42,42),('x2','parr2_chase',45,62),('x3','duos_a',10,70)]
T={};S={};t=0;shots=[];names=[q[0] for q in SEG]
for n,c,o,f in SEG:S[n]=round(t,4);shots.append({'n':c,'f':f,'o':o});T[n]={'D':f/30};t+=f/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
V=[('l0b',.07,1.40,A('h1',.03),'Bangalore mein |*100 ki *SPEED?'),('l0b',1.51,2.52,A('h2',.0),'Sirf mere |*GAME mein'),
('l1a',0,.62,A('n1',.05),'Naam hai'),('l1a',.86,1.62,A('n1',.80),''),('l1a',1.86,2.50,A('m1',.08),'*ASLI map se'),('l1a',2.70,3.66,A('m1',.82),'*BANE'),('l1a',3.82,4.45,A('m1',1.90),'asli *RAASTE'),
('l2b',0,.98,A('c1',.04),''),('l2b',1.14,1.70,A('c2',.04),''),('l2b',1.76,2.34,A('c3',.04),''),('l2b',2.48,3.56,A('c4',.04),'Aur apna *BANGALORE'),
('l3a',.04,.88,A('w1',.06),'Banaya *KISNE?'),('l3a',1.02,1.50,A('w1',1.02),'*MAINE'),('l3a',1.64,2.55,A('w1',1.56),'aur *CLAUDE *CODE ne'),('l3a',2.58,3.28,A('w1',2.66),'*PAANCH din mein'),
('l4c',0,1.06,A('j1',.05),'Testing mein |ek gaadi'),('l4c',1.50,3.30,A('j2',.03),'*DAS *MINUTE tak |signal pe *ATKI rahi'),
('l5c',.05,.56,A('j3',.04),'*BUG tha'),('l5c',.84,2.60,A('j3',.66),'Par feel ekdam |*ASLI *BANGALORE'),
('l6a',0,.80,A('t1',.05),'Phir pata chala'),('l6a',1.24,2.42,A('t1',.92),'saare tyre |*ULTE lage the'),('l6a',2.88,4.06,A('t2',.05),'Release se |*EK *DIN pehle'),
('l7a',0,1.58,A('r1',.03),'Ab isme |*METRO se *RACE hai'),('l7a',1.74,2.36,A('r2',.02),''),('l7a',2.36,3.20,A('r3',.0),''),
('l8a',0,1.32,A('e1',.04),'Aur ek *EXAMINER'),('l8a',1.50,2.76,A('e2',-.06),'jo har *GALTI |pakadta hai'),
('l9a',0,2.10,A('f1',.05),'Abhi *ANDROID pe |closed testing *CHAL rahi hai'),
('l10a',.05,1.36,A('x1',.04),'*LAUNCH se *PEHLE |khelna hai?'),('l10a',1.56,3.60,A('x2',.0),'Comment mein |*TEST likho'),('l10a',4.03,6.06,A('x3',.0),'aur *EMAIL |*DM karo')]
voice=np.zeros(N+SR);caps=[]
CL="aresample=48000,highpass=f=82,equalizer=f=280:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1:g=1.8,equalizer=f=10000:t=q:w=.8:g=3,deesser=i=0.25,acompressor=threshold=0.12:ratio=2.6:attack=8:release=120:makeup=1.5"
def load(f,a,b):
    global I
    I+=1
    if f=='l8':af='highpass=f=300,lowpass=f=6500,volume=2'
    else:af=CL
    if MODE=='F' and f!='l8':src=f'vo/f{I:02d}.wav';cut=[]
    else:
        src=f'vo/{f}.wav';cut=['-ss',str(a),'-to',str(b)]
        if f!='l8':af='aresample=48000,afftdn=nr=8:nf=-50,atempo='+str(TP)+','+af
    subprocess.run(['ffmpeg','-y','-v','error',*cut,'-i',src,'-af',af,'-ar',str(SR),'-ac','1','/tmp/v.wav'],check=True);x=sf.read('/tmp/v.wav')[0]
    k=int(.008*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);r=np.sqrt(np.mean(x[np.abs(x)>.02]**2));return x*((.12 if f=='l8' else .185)/r)
I=-1
for i,(f,a,b,s,w) in enumerate(V):
    x=load(f,a,b);p=int(s*SR);voice[p:p+len(x)]+=x;d=len(x)/SR;nx=V[i+1][3] if i+1<len(V) else DUR
    if s+d>nx+.03:print('OVERLAP',f,s,round(s+d,2),nx)
    if w:
        P_=[p.split() for p in w.split('|')];tl=[len(q.lstrip('*'))+1.5 for p in P_ for q in p];cs=np.cumsum([0]+tl)/sum(tl);sh=[S[n]+T[n]['D'] for n in names if S[n]<=s+.1][-1];k=0;st=[]
        for p in P_:st.append(s+d*cs[k]*.96);k+=len(p)
        k=0
        for u,p in enumerate(P_):
            e=st[u+1] if u+1<len(P_) else min(nx,s+d+.4,sh);caps.append({'s':st[u],'e':e,'t':[round(s+d*cs[k+z]*.96,3) for z in range(len(p))],'w':[(q.lstrip('*'),q[0]=='*') for q in p],'y':1490});k+=len(p)
rg=np.random.default_rng(9);tt=lambda d:np.arange(int(d*SR))/SR;F=M.f_
def braam(f=36.7,d=1.5):
    t=tt(d);x=sum(((f*m*t*(1+dd)+ph)%1)*2-1 for m,ph in((1,0),(2,.3),(3,.6),(4,.1)) for dd in(-.004,.0,.005));e=np.minimum(1,t/.03)*np.exp(-t*2.1);lo=F(x,'low',220);hi=F(x,'low',1400);return np.tanh((lo+hi*np.exp(-t*3.2))*.45)*e
def tick():t=tt(.05);return (np.sin(2*np.pi*3100*t)+.6*np.sin(2*np.pi*4700*t))*np.exp(-t*130)
def heart():t=tt(.4);return np.sin(2*np.pi*np.cumsum(52+30*np.exp(-t*30))/SR)*np.exp(-t*11)
def down(d=.55):t=tt(d);return np.sin(2*np.pi*np.cumsum(520*(1-t/d)**1.8+30)/SR)*np.exp(-t*2)*.8
def chime():t=tt(.9);return sum((np.sin(2*np.pi*f*(t-o))+.35*np.sin(4*np.pi*f*(t-o)))*np.exp(-(t-o)*7)*(t>=o) for f,o in((988,0),(1319,.12)))*.5
def warp(d=1.3):t=tt(d);n=rg.standard_normal(len(t));y=F(n,'band',[300,2600]);return y*(t/d)**2.4*.9+np.sin(2*np.pi*np.cumsum(60+500*(t/d)**2)/SR)*(t/d)**2*.35
fx=np.zeros(N+2*SR)
def put(x,s,g):p=max(0,int(s*SR));x=x[:len(fx)-p];fx[p:p+len(x)]+=x*g
def sx(k,s,g):
    r=X.render(k)
    if r is None:print('missing',k);return
    x,a,_=r;o=int((s-a)*SR);x=x[max(0,-o):];put(x*g,max(0,o)/SR,1)
def pop3():return chime()[:int(.3*SR)]
for c in cuts:sx('whoosh',c,.55)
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
spd=[[float(q) for q in l.split()[1:]] for l in open('out/speed.txt') if l.startswith('fast_chase')]
def engine(d,f0,f1,g=1.):
    t=tt(d);f=f0+(f1-f0)*(t/d);f=f*(1+.012*np.sin(2*np.pi*6*t));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(k*p+k*k*.3)/k**.8 for k in(1,1.5,2,3,4,6));x=np.tanh(x*1.3)+.25*F(rg.standard_normal(len(t)),'band',[300,2200]);return x*np.minimum(1,np.minimum(t/.04,(d-t)/.08))*g*.5
def horn(f=410,d=.28):t=tt(d);return np.tanh(sum(np.sin(2*np.pi*f*r*t)+.5*np.sin(4*np.pi*f*r*t) for r in(1,1.26)))*np.minimum(1,np.minimum(t/.008,(d-t)/.03))*.4
def skid(d=.9):t=tt(d);x=F(rg.standard_normal(len(t)),'band',[900,2600]);f=np.sin(2*np.pi*np.cumsum(1050+60*np.sin(2*np.pi*13*t))/SR);return (x*.8+f*.35)*np.sin(np.pi*np.minimum(1,t/d))**.5
def rail(d):t=tt(d);x=F(rg.standard_normal(len(t)),'low',420);k=(np.exp(-((t*2.6)%1)*9)+np.exp(-((t*2.6+.8)%1)*9));return x*(.5+1.2*k)*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
put(engine(1.33,95,175),0,.62);put(engine(1.1,150,190),S['h2'],.5);sx('impact',.03,.55);sx('impact',S['h2'],.45)
put(rail(1.8),S['n1'],.5);sx('impact',S['n1']+.80,.6);put(down(),S['n1']+.8,.3)
s=S['m1'];keys(s+.05,.5,.35);put(warp(.7),s+1.0,.35);sx('ding',s+1.75,.5)
for k in('c1','c2','c3','c4'):sx('pop',S[k]+.03,.6);sx('impact',S[k],.3)
s=S['w1'];keys(s+.1,.8,.5,5);sx('pop',s+.08,.6);sx('pop',s+1.02,.6);keys(s+1.5,1.0,.5,7);sx('impact',s+2.66,.6);put(chime(),s+2.7,.4)
s=S['j1'];put(horn(),s+.15,.35);put(horn(520,.16),s+.75,.3);put(horn(520,.2),s+.98,.3);put(hush(6),s,.12)
s=S['j2'];put(horn(360,.6),s+.3,.3);[sx('tick',s+.12*k,.35) for k in range(16)];put(horn(470,.18),s+1.5,.3);put(horn(470,.3),s+1.72,.3)
s=S['j3'];put(buzz(),s+.05,.5);put(horn(410,.18),s+1.3,.22);put(horn(610,.14),s+1.9,.22);sx('impact',s+1.30,.4)
s=S['t1'];put(boing(),s+1.3,.5);put(down(),s+1.62,.35);s=S['t2'];sx('zip',s+.1,.5);put(chime(),s+.35,.4)
s=S['r1'];put(rail(1.6),s,.6);put(engine(1.6,105,140),s,.4);put(amb(.67,900,9000),S['r2'],.35);put(skid(1.1),S['r3']+.05,.5);put(engine(1.1,160,120),S['r3'],.35)
s=S['e1'];put(engine(1.2,90,100),s,.25);put(buzz(.3),s+.42,.6);sx('impact',S['e2']+.02,.7);put(down(),S['e2']+.1,.35)
s=S['f1'];[sx('pop',s+.35+.22*k,.6) for k in range(3)];put(chime(),s+1.1,.4)
s=S['x1'];put(engine(1.4,70,90),s,.3);s=S['x2'];sx('pop',s+.1,.6);keys(s+.75,.5,.8);sx('ding',s+1.45,.7);s=S['x3'];sx('pop',s+.1,.6);keys(s+.4,.9,.7,9);sx('swish',s+1.5,.6);sx('ding',s+1.7,.6)
M_=M.music(DUR,S['h2'],[(S['j1'],S['j3']+.5),(S['t1'],S['t2'])])
m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()*.68
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.88*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.50*sd+(0 if MODE=='N' else 1)*m[:N,c]*.62*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
Y=(1,.80,.12);WH=(1,1,1);RD=(1,.36,.32);GN=(.43,1,.8);e=S
sp=[float(q) for q in np.interp(np.arange(120),[0,20,40,60,80,100],[69,77,74,86,97,101])];sf_=[float(q) for q in np.interp(np.arange(120),[0,20,40,60,80,100],[77,71,82,94,102,94])]
ti=[(e['n1']+.80,e['m1'],'DRIVE LIKE',128,WH,235),(e['n1']+.95,e['m1'],'A LOCAL',150,Y,370),(e['c1'],e['c2'],'LAS VEGAS',150,Y,250),(e['c2'],e['c3'],'PARIS',200,Y,250),(e['c3'],e['c4'],'LONDON',180,Y,250),(e['c4'],e['w1'],'BANGALORE',145,Y,250),
(e['t1']+1.1,e['t2'],'ULTE TYRE',160,RD,250),(e['t2']+.15,e['r1'],'FIXED',200,GN,250),(e['r2'],e['r3'],'BAARISH',170,WH,250),(e['r3'],e['e1'],'DRIFT',200,Y,250)]
if MODE=='V':json.dump({'shots':shots,'caps':caps,'titles':ti,'speed':[[0,e['h2'],sp[68:]],[e['h2'],e['n1'],sf_[74:]]],'timer':[e['j1']+.3,e['j2']+1.75,e['j3']],'S':S,'ct':e['f1']+.2,
'small':[(e['m1'],e['c1'],'Map data © OpenStreetMap contributors'),(e['j1'],e['j3'],'Bug recreated for this video'),(e['t1'],e['t2'],'Bug recreated for this video'),(e['f1'],e['x1'],'Map data © OpenStreetMap contributors')],'flash':[[e['h2'],.25],[e['n1']+.8,.3],[e['w1']+2.66,.35]],'ca':[0.,e['n1']+.8,e['e2']],'cuts':cuts},open('plan.json','w'))
print(MODE,DUR,S)
pk=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for i,(f,a,b,s0,w) in enumerate(V):print(f,round(pk(voice[:N],s0,s0+(b-a)/TP)-pk(mix[:,0]-voice[:N],s0,s0+(b-a)/TP),1),end=' ')
