MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s1','s2','s3','s4','s5','s6','dB','s7','s8','s9'];S={};t=0;shots=[];FR={'dB':62}
for n in names:
    f=FR.get(n) or round(T[n]['D']*30);S[n]=round(t,4);shots.append({'n':n,'f':f});T.setdefault(n,{'D':f/30});t+=f/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
V=[('l0b',0,1.42,A('s1',.10),'Mere *CRICKET *GAME mein'),('l0b',1.48,2.36,A('s1',1.50),'batter ke *HAATH'),('l0b',2.66,3.62,A('s1',2.40),''),
('l1b',0,1.62,A('s2',.03),'*CHHAKKA maara? |Haath *BAT *PE'),('l1b',1.70,2.36,A('s3',.08),'*OUT hua?'),('l1b',2.44,2.98,A('s3',.78),'Phir bhi'),('l1b',3.02,3.80,A('s3',1.34),'haath *BAT *PE'),
('l2b',0,.86,A('s4',.05),'Ab socho'),('l2b',.94,2.34,A('s4',.90),'ye *GHAR kaise jaayega?'),
('l3a',0,.48,A('s5',.05),'*CHAI?'),('l3a',.50,1.18,A('s5',.62),'Bat se'),('l3a',1.20,1.78,A('s6',.06),'*NEEND?'),('l3a',1.94,2.66,A('s6',.76),'Bat ke saath'),
('l4a',0,2.12,A('dB',.02),'3 din mein maine |*54 *BAAR game badla'),('l4a',2.32,3.46,A('s7',.03),'Tab jaake |haath *KHULE'),
('l5a',0,1.16,A('s8',.05),'Aur haath *KHULTE hi'),('l5a',1.28,2.44,A('s8',1.18),'pehla kaam |kya kiya?'),('l5a',2.64,3.42,A('s8',2.32),'*PHONE uthaya'),
('l6a',0,.98,A('s9',.05),'Game ban raha hai'),('l6a',1.30,1.84,A('s9',1.08),'Bas'),('l6a',1.92,2.88,A('s9',1.62),'*NAAM nahi hai'),('l6a',2.98,3.58,A('s9',2.66),'Naam'),('l6a',3.66,4.24,A('s9',3.26),'*TUM rakho')]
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
    sx('whoosh',c,.35 if c in(S['dB'],S['s6'],S['s9']) else .6)
sx('riser',S['s7']+.75,.5)
def buzz(d=.24):t=tt(d);return np.tanh(np.sin(2*np.pi*172*t)*2+.5*np.sin(2*np.pi*344*t))*np.minimum(1,np.minimum(t/.01,(d-t)/.02))*.5
def amb(d,lo,hi):t=tt(d);x=F(rg.standard_normal(len(t)),'band',[lo,hi]);return x*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def keys(a,d,g=.8,seed=3):
    r=np.random.default_rng(seed);t=a
    while t<a+d:sx('click',t,g*r.uniform(.45,1));t+=r.uniform(.07,.17)
def squelch(d=.35,seed=1):
    r=np.random.default_rng(seed);t=tt(d);f=180+260*np.abs(np.sin(2*np.pi*(5+2*r.random())*t));return F(np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*31*t))+.35*r.standard_normal(len(t)),'band',[150,1500])*np.sin(np.pi*t/d)**.7
def crowd(d,seed=2):t=tt(d);r=np.random.default_rng(seed);x=F(r.standard_normal(len(t)),'band',[380,1900]);return x*(.8+.2*np.sin(2*np.pi*.9*t))*np.minimum(1,np.minimum(t/.1,(d-t)/.12))
def snore(d=.8):t=tt(d);return F(np.random.default_rng(4).standard_normal(len(t)),'band',[90,700])*(.5+.5*np.sign(np.sin(2*np.pi*27*t)))*np.sin(np.pi*t/d)
s=S['s1'];put(crowd(3.35),s,.05)
for k in range(6):put(squelch(.3,k),s+.05+.42*k,.75 if k==0 else .4)
sx('impact',s+.02,.35);sx('impact',s+2.6,.7);put(braam(),s+2.6,.55);sx('pop',s+2.6,.7);sx('pop',s+2.76,.7);put(squelch(.5,9),s+2.7,.6)
s=S['s2'];put(crowd(1.7,3),s,.18);sx('crack',s+.0,1.);put(chime(),s+.12,.3);put(squelch(.3,11),s+.95,.5)
s=S['s3'];put(crowd(2.1,4)*np.linspace(1,.3,len(crowd(2.1,4))),s,.08);sx('crack',s+.2,.9);sx('thud',s+.22,.8);put(down(.6),s+.55,.4);put(squelch(.3,12),s+1.5,.5)
s=S['s4']
for k in range(5):sx('thud',s+.10+.46*k,.55);sx('thud',s+.22+.46*k,.4)
put(amb(2.35,90,420),s,.16);sx('swish',s+.75,.4)
s=S['s5'];put(amb(2.,300,1800),s,.035);sx('swish',s+.8,.4);sx('zip',s+1.15,.5);sx('pop',s+1.45,.9);sx('thud',s+1.47,.8);put(squelch(.4,14),s+1.47,.5)
s=S['s6'];cr_=tt(1.75);put(np.sin(2*np.pi*4300*cr_)*(np.sin(2*np.pi*14*cr_)>.2)*.5,s,.035);put(snore(.75),s+.95,.35);[put(tick(),s+.1+.5*k,.22) for k in range(4)]
keys(S['dB'],1.5,.8,5);put(warp(.62),S['dB']+1.40,.6);[put(tick(),S['dB']+.45+.05*k,.18) for k in range(16)];sx('pop',S['dB']+1.28,.7)
s=S['s7'];put(squelch(.7,20),s+.02,.55);sx('pop',s+.75,.9);sx('impact',s+.75,.4);put(braam(),s+.80,.25);put(crowd(1.0,6),s+.76,.16);put(chime(),s+.85,.35)
s=S['s8'];cr_=tt(3.6);put(np.sin(2*np.pi*4300*cr_)*(np.sin(2*np.pi*14*cr_)>.2)*.5,s,.03);sx('swish',s+2.12,.6);put(chime(),s+2.3,.4);sx('swish',s+2.95,.5);sx('thud',s+3.1,1.3);sx('crack',s+3.1,.6);sx('pop',s+3.12,.7)
s=S['s9'];put(crowd(1.0,7),s,.05);[put(tick(),s+k,.3) for k in(.8,1.6,2.4)];sx('swish',s+1.45,.4);sx('impact',s+2.0,.55);put(braam(),s+2.0,.4);sx('pop',s+2.02,.6);put(chime(),s+3.75,.4)
M_=M.music(DUR,.02,[(S['s3']+.3,S['s4']),(S['s6'],S['dB']),(S['s8'],S['s8']+3.1)]);m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.88*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.36*sd+(0 if MODE=='N' else 1)*m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
E=[S['s1']+2.6,S['s3']+.2,S['s5']+1.45,S['s7']+.75,S['s8']+3.1,S['s9']+2.0]
if MODE=='V':json.dump({'shots':shots,'caps':caps,'count':[[0,'0']],'tag':[-1,-1],'n54':[S['dB'],S['s7']],'soft':[[S['s5'],S['s6']],[S['s9'],99]],'flash':[[S['s1']+2.6,.25],[S['s7']+.75,.6]],'ca':[.02]+E,'cuts':cuts},open('plan.json','w'))
print(MODE,DUR,S)
pk=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for i,(f,a,b,s0,w) in enumerate(V):print(f,round(pk(voice[:N],s0,s0+(b-a)/TP)-pk(mix[:,0]-voice[:N],s0,s0+(b-a)/TP),1),end=' ')
