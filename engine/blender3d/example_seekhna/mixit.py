MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,6)];S={};t=0;shots=[]
for n in names:S[n]=round(t,4);shots.append({'n':n,'f':round(T[n]['D']*30)});t+=T[n]['D']
DUR=t;N=int(round(DUR*SR));cuts=[S[n] for n in names[1:]]
V=[('a0a',0,1.72,.06,'Log *CLAUDE se ye sab bana rahe hain'),('a0a',2.16,2.68,2.12,''),('a0a',2.72,3.34,2.78,'*Peeche reh gaye?'),
('a1a',0,1.62,3.72,'Superhero wali ye *SWING'),('a1a',1.84,3.54,5.36,'Camera ke saath *kaise ghoomti hai?'),
('a2a',0,1.06,7.16,'Hawa mein *UDTI *CAR'),('a2a',1.12,2.26,8.30,'Asli *PHYSICS ke saath'),('a2a',2.36,3.04,10.2,'Kaise bani?'),
('a3a',0,.82,11.03,''),('a3a',.86,1.50,11.93,''),('a3a',1.52,2.28,12.66,''),
('a4a',0,1.92,13.62,'Ye sab *CLAUDE ne code likh ke banaya hai'),
('a5a',0,1.38,16.45,'Tum bhi *SEEKHNA chahte ho?'),('a6a',0,1.02,17.88,'Toh *FOLLOW karo'),('a6a',1.08,1.94,18.92,'Aur *COMMENT karo'),('a6a',1.96,2.7,19.78,''),('c0',0,1.14,20.52,'Phir main tumhe *sikhaunga'),('c0',1.28,2.2,21.66,'*STEP by *STEP')]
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
        ws=[(q.lstrip('*'),q[0]=='*') for q in w.split()];L=[len(q[0])+1.5 for q in ws];c=np.cumsum([0]+L[:-1])/sum(L);sh=[S[n]+T[n]['D'] for n in names if S[n]<=s+.1][-1]
        e=min(nx,s+d+.4,sh);y=1500
        caps.append({'s':s,'e':e,'t':[round(s+d*q*.94,3) for q in c],'w':ws,'y':y})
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
# scene starts: s1 0, s2 7.1, s3 11.0, s4 13.5, s5 15.9
S2,S3,S4,S5=cuts
for s,g in((.02,.8),(2.36,1.),(S2+2.77,1.),(S3+.28,.9),(S3+1.1,.8),(S3+1.8,.9),(S4+1.42,.9),(S5+.30,1.1),(S5+2.34,.8)):put(braam(),s,.75*g);sx('impact',s,.7*g)
sx('whoosh',.05,.8);sx('zip',.95,.5);sx('swish',.72,.7);put(down(),1.85,.5)
for s in(2.2,2.7,3.2):put(heart(),s,.6)
put(warp(1.1),2.75,.35);sx('whoosh',3.75,1.);sx('zip',3.95,.6);sx('whoosh',4.7,.8);sx('zip',5.55,.6);sx('whoosh',5.6,.7);sx('swish',6.1,.7);sx('zip',6.35,.5)
for c in cuts:sx('whoosh',c,.85)
for c in cuts:sx('riser',c,.35)
sx('whoosh',S2+.62,1.);put(warp(.62),S2+.02,.5);sx('whoosh',S2+1.6,.6);put(down(),S2+.75,.35);sx('thud',S2+2.58,1.);sx('impact',S2+2.58,.8)
for k in range(14):sx('thud' if k%3 else 'click',S2+2.80+.055*k+.02*(k%4),.26-.01*k)
sx('glitch',S3+.22,.8);put(warp(.7),S3+.25,.4);sx('swish',S3+.8,.6);sx('whoosh',S3+1.5,.7)
for i in range(7):
    for k in range(4):sx('tick',S4+.05+.125*i+.04*k,.6)
sx('riser',S4+1.4,.6);sx('whoosh',S4+1.25,.9);put(chime(),S4+1.75,.3)
sx('thud',S5+.30,1.);sx('glitch',S5+.33,.35);sx('swish',S5+.75,.4);sx('whoosh',S5+1.62,.6);sx('thud',S5+1.98,.6);sx('pop',S5+2.34,1.);put(chime(),S5+2.36,.55);sx('swish',S5+2.95,.6);sx('pop',S5+3.05,.9)
for k in range(11):sx('click',S5+3.47+.065*k,.6)
sx('sting',S5+6.35,.45)
M_=M.music(DUR,.02,[(1.95,3.62),(S2+2.05,S2+2.72),(S3-.1,S3+1.8),(S5-.25,S5+.3)]);m=M_/np.abs(M_).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')
hk=np.ones(N);hk[int(.1*SR):int(1.8*SR)]=.65;hk=np.convolve(hk,np.ones(4800)/4800,'same');fx[:N]*=hk
mix=np.stack([voice[:N]+fx[:N]*.36*sd+m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
json.dump({'shots':shots,'caps':caps,'flash':[[2.36,.3],[S2+2.58,.3],[S2+2.77,.45],[S3+.22,.35],[S4+1.42,.3],[S5+.30,.6],[S5+2.34,.4]],'ca':[.02,.62,2.36,3.75,S2+.6,S2+2.58,S2+2.77,S3+.25,S3+1.1,S3+1.8,S4+1.42,S4+1.6,S5+.3,S5+2.34,S5+3.05],'cuts':cuts},open('plan.json','w'));print(DUR,cuts)
