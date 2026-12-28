MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03
SEG=[('p1a','p1',0,71),('s1','s1',0,46),('p1b','p1',71,54),('s2','s2',0,75),('p2a','p2',0,66),('s3','s3',0,52),('p2b','p2',66,33),('p1c','p1',125,66),('p2c','p2',99,57),('s5','s5',0,60),('s6','s6',0,126),('s7','s7',0,87)]
T={};S={};t=0;shots=[];names=[q[0] for q in SEG]
for n,c,o,f in SEG:S[n]=round(t,4);shots.append({'n':c,'f':f,'o':o});T[n]={'D':f/30};t+=f/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
V=[('l0a',0,.64,A('p1a',.06),''),('l0a',.88,2.22,A('p1a',.92),'apne *NEWBORN ki *NAZAR *SE'),
('l1b',0,1.36,A('s1',.06),'Papa ne |poora *POSE maara'),('l1b',1.55,2.62,A('p1b',.04),'Baby ko |kya dikha?'),('l1b',2.75,3.22,A('p1b',1.22),''),
('l2a',0,.60,A('s2',.10),'*PAAS aao'),('l2a',1.10,2.60,A('s2',.92),''),
('l3a',0,2.12,A('p2a',.03),'Bas itni *DOOR tak hi |*SAAF dikhta hai'),('l3a',2.30,3.80,A('s3',.08),'jitni door |*GOD mein hota hai'),
('l4a',0,.96,A('p2b',.04),'Phir har *MAHINE'),('l4a',1.20,2.22,A('p1c',.03),'thoda aur *SAAF'),('l4a',2.56,3.52,A('p1c',1.16),'thode aur *RANG'),
('l5a',0,1.86,A('p2c',.03),'Aur jis din |papa *POORE saaf dikhe'),('l5a',2.08,2.68,A('s5',.62),'*RO diya'),
('l6a',0,1.66,A('s6',.05),'Isi pe maine |*APP banayi thi'),('l6a',1.80,2.78,A('s6',1.82),'Abhi *LIVE nahi hai'),('l6a',3.00,3.96,A('s6',2.98),'*WAPAS la raha hoon'),
('l7a',0,.88,A('s7',.05),'Tab tak |ye video'),('l7a',1.18,2.48,A('s7',1.05),'ek *NAYE *PAPA ko bhejo')]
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
            e=st[u+1] if u+1<len(P_) else min(nx,s+d+.4,sh);caps.append({'s':st[u],'e':e,'t':[round(s+d*cs[k+z]*.96,3) for z in range(len(p))],'w':[(q.lstrip('*'),q[0]=='*') for q in p],'y':1500});k+=len(p)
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
for c in cuts:sx('whoosh',c,.4 if c in(S['s3'],S['p2b'],S['p2c'],S['s7']) else .6)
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
sx('pop',.05,.8);sx('swish',.12,.5);put(chime(),.05,.3);put(warp(.45),.45,.4);sx('impact',.92,.7);put(down(.6),.94,.35);put(hush(1.4),.95,.12);put(heart(),1.25,.5);put(heart(),1.85,.4)
s=S['s1'];put(chime(),s+.05,.35);sx('swish',s+.15,.6);sx('swish',s+.62,.5);put(boing(),s+.9,.25)
s=S['p1b'];put(hush(1.8),s,.10);put(heart(),s+.4,.4);sx('thud',s+1.22,1.);put(down(.45),s+1.25,.35)
s=S['s2'];[sx('thud',s+.12+.30*k,.4) for k in range(3)];sx('zip',s+.80,.5);sx('pop',s+.95,.7);sx('swish',s+.3,.4)
s=S['p2a'];put(hush(2.2),s,.07);put(chime(),s+.2,.25)
s=S['s3'];put(chime(),s+.1,.3)
for k in range(7):sx('pop',[S['p2b']+.02,S['p2b']+.55,S['p1c']+.0,S['p1c']+.55,S['p1c']+1.1,S['p1c']+1.65,S['p2c']][k],.5);put(box(523*2**([0,2,4,5,7,9,11][k]/12),.6),[S['p2b']+.02,S['p2b']+.55,S['p1c']+.0,S['p1c']+.55,S['p1c']+1.1,S['p1c']+1.65,S['p2c']][k],.35)
put(chime(),S['p2c']+.02,.5);sx('riser',S['p2c']+1.88,.4)
s=S['s5'];sx('impact',s+.42,.4);sx('pop',s+.42,.6);put(wail(),s+.44,.62)
s=S['s6'];sx('swish',s+.1,.4);sx('pop',s+.35,.6);put(down(.5),s+1.85,.3);sx('zip',s+2.95,.5);put(chime(),s+3.2,.4)
s=S['s7'];put(chime(),s+.1,.3);sx('swish',s+1.0,.5);sx('pop',s+1.75,.6)
M_=M.music(DUR,S['s1'],[(S['p1b'],S['s2']),(S['p2a'],S['p1c']),(S['p2c'],S['s6'])])
m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()*.62
# lullaby on a music box, our own tune, in the gaps the drums leave
lu=np.zeros(len(m)+2*SR);tune=[74,78,81,78,79,76,73,76,74,78,81,86,85,81,79,76]
for k in range(int(DUR/.25)):
    x=box(440*2**((tune[k%16]-69)/12),1.);p=int(k*.25*SR);lu[p:p+len(x)]+=x*(.9 if k%4==0 else .55)
lu=lu[:len(m)]/np.abs(lu).max();m=m+np.stack([lu*.40,lu*.34],1)
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.88*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.36*sd+(0 if MODE=='N' else 1)*m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
Y=(1,.80,.12);WH=(1,1,1)
mo=[(S['p2b'],0),(S['p2b']+.55,1),(S['p1c'],2),(S['p1c']+.55,3),(S['p1c']+1.1,4),(S['p1c']+1.65,5),(S['p2c'],6)]
ti=[(.04,S['s1'],'YE TUM HO',170,Y,250),(S['p1b']+1.22,S['s2'],'DHABBA',215,Y,250),(S['s2']+.92,S['p2a'],'20-30 CM',190,Y,250),(S['s7']+1.75,99,'BHEJO',215,Y,250)]
for (a,k),(b,_) in zip(mo,mo[1:]+[(S['s5'],0)]):ti.append((a,b,f'MAHINA {k}',150,WH if k<6 else Y,250))
P0=S['p2b'];eyes=[[0,S['s1'],[[.84,0,1.,1.],[.98,60,.10,.62],[2.36,50,.10,.66]]],[S['p1b'],S['s2'],[[S['p1b'],64,.08,.60],[S['s2'],64,.08,.60]]],[S['p2a'],S['s3'],[[S['p2a'],50,.12,.62],[S['p2a']+.7,15,.22,.74],[S['s3'],15,.22,.74]]],
[S['p2b'],S['p1c'],[[P0,15,.22,.74],[S['p1c'],11,.40,.82]]],[S['p1c'],S['p2c'],[[S['p1c'],22,.40,.82],[S['p2c'],5,.92,.97]]],[S['p2c'],S['s5'],[[S['p2c'],4,.95,1.],[S['p2c']+.35,0,1.,1.]]]]
if MODE=='V':json.dump({'shots':shots,'caps':caps,'count':[[0,'0']],'tag':[-1,-1],'titles':ti,'eye':eyes,'night':[S['s3'],S['p2b']],'small':[(S['s2']+.92,S['p2b'],'Source: American Academy of Pediatrics'),(S['p2b'],S['p2c'],'Simulation. Har baby alag hota hai.')],'soft':[[0,99]],'flash':[[.90,.5],[S['s5']+.42,.35]],'ca':[.92,S['s5']+.42],'cuts':cuts},open('plan.json','w'))
print(MODE,DUR,S)
pk=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for i,(f,a,b,s0,w) in enumerate(V):print(f,round(pk(voice[:N],s0,s0+(b-a)/TP)-pk(mix[:,0]-voice[:N],s0,s0+(b-a)/TP),1),end=' ')
