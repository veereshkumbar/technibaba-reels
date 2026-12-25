MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s1','s2','s3','s4','s5','s6','s7','dA','dB','s9','s10'];S={};t=0;shots=[];FR={'dA':40,'dB':53}
for n in names:
    f=FR.get(n) or round(T[n]['D']*30);S[n]=round(t,4);shots.append({'n':n,'f':f});T.setdefault(n,{'D':f/30});t+=f/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
V=[('l0a',0,.92,A('s1',.12),'Ek *EMAIL aaya'),('l0a',1.20,2.62,A('s1',1.12),'Aur meri |*saari *apps'),
('l1b',0,.98,A('s2',.05),'September ki baat hai'),('l1b',1.38,2.82,A('s2',1.08),'App Store pe |meri *DO *APPS thi'),
('l2a',0,.80,A('s3',.05),'Apple ne bola'),('l2a',1.16,2.12,A('s3',.92),'app mein *PROBLEM hai'),('l2a',2.50,2.98,A('s3',2.02),''),
('l3a',0,.78,A('s4',.05),'Maine kya kiya?'),('l3a',1.06,1.60,A('s4',.92),'*WAHI *APP'),('l3a',1.78,2.68,A('s4',1.50),'*DOBARA bhej di'),('l3a',2.82,3.60,A('s4',2.48),'bina *theek kiye'),
('l4b',.02,1.44,A('s5',.05),'Jaise homework *galat ho'),('l4b',1.68,2.56,A('s5',1.50),'aur *wahi *copy'),('l4b',2.72,3.58,A('s5',2.42),'phir se jama kar do'),
('l5b',0,.92,A('s6',.05),'Bas is baar'),('l5b',1.02,2.22,A('s6',1.02),'*SCHOOL se hi |nikaal diya'),
('l6a',0,.74,A('s7',.15),'*APPEAL daali hai'),('l6a',.90,2.16,A('s7',1.02),'Jawab abhi tak |*nahi aaya'),
('l7a',.04,.58,A('dA',.05),'Tab tak?'),('l7a',.70,1.58,A('dA',.66),'*ZERO se shuru'),('l7a',1.90,2.96,A('dB',.28),'Is baar |*PLAY *STORE pe'),('l7a',3.18,4.36,A('s9',.02),''),
('l8b',0,.54,A('s10',.10),'Batao'),('l8b',.88,2.46,A('s10',.74),'tumhari sabse *mehngi |*galti kya thi?')]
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
for c in cuts:
    if abs(c-S['dB'])>.01:sx('whoosh',c,.35 if c==S['s10'] else .7)
sx('riser',S['s6'],.3);sx('riser',S['s9'],.5)
def buzz(d=.24):t=tt(d);return np.tanh(np.sin(2*np.pi*172*t)*2+.5*np.sin(2*np.pi*344*t))*np.minimum(1,np.minimum(t/.01,(d-t)/.02))*.5
def amb(d,lo,hi):t=tt(d);x=F(rg.standard_normal(len(t)),'band',[lo,hi]);return x*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def keys(a,d,g=.8,seed=3):
    r=np.random.default_rng(seed);t=a
    while t<a+d:sx('click',t,g*r.uniform(.45,1));t+=r.uniform(.07,.17)
s=S['s1'];g=T['s1']['g'];h=T['s1']['h']
for k in(0,.42,.84):put(buzz(),s+.01+k,.75)
sx('impact',s+.02,.45);put(chime(),s+.03,.45);sx('swish',s+.62,.6);sx('pop',s+h,.7);sx('pop',s+h+.1,.7);sx('whoosh',s+h-.1,.4)
for k in(0,.14):sx('crack',s+g+k,.55);sx('pop',s+g+k,.9);sx('impact',s+g+k,.5)
put(braam(),s+g+.02,.75);put(down(.6),s+g+.2,.45)
s=S['s2'];put(amb(2.7,300,1800),s,.035);put(chime(),s+.1,.25)
for k in(1.55,1.87):sx('thud',s+k,1.);sx('pop',s+k,.6);put(chime()[:int(.4*SR)],s+k+.02,.3)
s=S['s3'];put(amb(2.75,300,1800),s,.03)
for k in range(16):put(tick(),s+.15+.085*k,.22)
sx('pop',s+1.15,.7);put(down(.35),s+1.18,.35);sx('swish',s+1.45,.6);sx('whoosh',s+1.9,.5);sx('impact',s+2.05,.9);sx('thud',s+2.05,1.2);put(braam(d=.7),s+2.05,.45)
s=S['s4'];put(amb(3.45,300,1800),s,.03)
for k in range(4):sx('thud',s+.05+.24*k,.4)
sx('whoosh',s+1.65,.6);sx('thud',s+1.95,1.1);put(chime(),s+1.97,.6);sx('pop',s+1.97,.6)
for k in range(9):put(tick(),s+2.6+.085*k,.2)
s=S['s5'];sx('swish',s+.02,.6);sx('zip',s+.95,.5);sx('thud',s+.95,.5);sx('whoosh',s+1.38,.6);sx('whoosh',s+1.95,.6);sx('thud',s+2.2,.7);sx('zip',s+2.9,.4);sx('impact',s+2.95,.42);sx('thud',s+2.95,.5);put(braam(d=.7),s+3.02,.18)
s=S['s6'];put(down(1.2)*.7,s+.05,.5);sx('whoosh',s+.1,1.);sx('impact',s+1.35,.9);sx('thud',s+1.35,1.2);sx('crack',s+1.65,.7);sx('impact',s+1.65,.8);put(braam(d=.7),s+1.65,.45);sx('swish',s+1.8,.5);sx('thud',s+2.07,1.);sx('pop',s+2.07,.8)
s=S['s7'];cr_=tt(2.9);put(np.sin(2*np.pi*4300*cr_)*(np.sin(2*np.pi*14*cr_)>.2)*(np.sin(2*np.pi*.9*cr_)>-.2)*.5,s,.05);put(amb(2.9,120,500),s,.06);put(heart(),s+1.75,.7);put(heart(),s+2.35,.7)
keys(S['dA'],1.3,.9);keys(S['dB'],1.0,.7,5);put(warp(.62),S['dB']+1.15,.7)
s=S['s9'];put(crowd(2.0) if 'crowd' in globals() else amb(2.0,350,2200),s,.18);sx('crack',s+.62,1.2);sx('impact',s+.62,.8);put(braam(),s+.66,.7);sx('thud',s+.65,.6)
s=S['s10'];sx('swish',s+1.0,.6);sx('impact',s+1.35,.75);put(braam(),s+1.35,.55);sx('pop',s+1.37,.7);put(chime(),s+2.2,.4)
M_=M.music(DUR,.02,[(S['s1']+2.0,S['s2']),(S['s3']+1.9,S['s4']),(S['s6']+1.3,S['s7']+2.6)]);m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.88*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.36*sd+(0 if MODE=='N' else 1)*m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
E=[S['s1']+2.0,S['s3']+2.05,S['s5']+2.95,S['s6']+1.35,S['s9']+.62,S['s10']+1.35]
g=S['s1']+2.0;CN=[[0,'2'],[g,'1'],[g+.14,'0'],[S['s2'],'2'],[S['s6']+1.65,'0']]
[c.update(e=min(c['e'],S['s1']+2.0)) for c in caps if c['s']<S['s1']+2.0<c['e']]
if MODE=='V':json.dump({'shots':shots,'caps':caps,'count':CN,'tag':[S['s2'],S['s2']+1.15],'soft':[[S['s5'],S['s6']],[S['s10'],99]],'flash':[[S['s1']+2.0,.3],[S['s5']+2.95,.15],[S['s9'],.6]],'ca':[.02]+E,'cuts':[c for c in cuts if abs(c-S['dB'])>.01]},open('plan.json','w'))
print(MODE,DUR,S)
pk=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for i,(f,a,b,s0,w) in enumerate(V):print(f,round(pk(voice[:N],s0,s0+(b-a)/TP)-pk(mix[:,0]-voice[:N],s0,s0+(b-a)/TP),1),end=' ')
