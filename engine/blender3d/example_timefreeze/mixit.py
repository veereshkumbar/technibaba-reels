MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,5)];S={};t=0;shots=[]
for n in names:S[n]=round(t,4);shots.append({'n':n,'f':round(T[n]['D']*30)});t+=T[n]['D']
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
V=[('d0b',0,1.2,.08,''),('d0b',1.26,2.2,1.46,''),
('d1b',0,1.26,2.66,'Baarish *hawa mein ruki hai'),('d1b',1.34,2.54,3.92,'Matka hawa mein *TOOTA hai'),('d1b',2.64,3.76,5.12,'Aur *camera ghoom raha hai'),
('d2a',0,.62,7.45,'Ab dekho'),('d2a',.76,2.6,8.35,'Ye poori gali meri *TABLE pe rakhi hai'),
('f0a',0,.98,10.85,''),('f0a',1.16,2.14,12.05,'*CLAUDE ne code likha'),('f0a',2.32,3.62,13.18,'Aur *BLENDER ne video bana diya'),
('f1b',0,.74,14.86,'Kya tum bhi'),('f1b',.84,2.66,15.58,'Aise video banana *SEEKHNA chahte ho?'),
('d5a',0,.9,17.38,'Toh *FOLLOW karo'),('d5a',1.02,2.7,18.24,'Aur *COMMENT karo'),('c0',0,1.14,19.9,'Phir main tumhe *sikhaunga'),('c0',1.28,2.2,21.04,'*STEP by *STEP')]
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
        e=min(nx,s+d+.4,sh);y=1560 if s>S['s4']-.1 else 1500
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
S2,S3,S4=cuts;H=1.32;RS=6.25;HT=S4+2.75
for s,g in((H,1.1),(RS+.02,.9),(S2+1.0,.8),(S3+.25,.8),(S3+2.75,.8),(HT,1.)):put(braam(),s,.75*g);sx('impact',s,.7*g)
sx('whoosh',.04,.6);sx('zip',.16,.5);sx('swish',.4,.6);sx('riser',H,.6);sx('crack',H,1.);sx('thud',H,.9)
put(down(.7),H+.18,.7)
for s in(2.0,2.9,3.8,4.7,5.5):put(heart(),s,.55)
for k in range(26):put(tick(),1.9+.165*k,.05+.03*(k%3==0))
put(warp(1.2),RS-1.2,.55);sx('whoosh',2.9,.5);sx('whoosh',4.3,.5);sx('crack',RS+.05,.6)
for k in range(9):sx('thud' if k%2 else 'click',RS+.28+.07*k,.2)
rn=F(rg.standard_normal(int(DUR*SR)),'band',[900,7000]);tt_=np.arange(len(rn))/SR;g=np.interp(tt_,[0,H,H+.2,RS,RS+.15,S2+.6,S2+1.3,S3,S3+.1],[.11,.11,.006,.006,.12,.10,.02,.006,0]);fx[:len(rn)]+=rn*g
for c in cuts:sx('whoosh',c,.8);sx('riser',c,.3)
put(warp(1.0),S2+.05,.4);sx('whoosh',S2+1.0,.9);sx('whoosh',S2+1.5,.5);sx('impact',S2+1.95,.5)
sx('glitch',S3+.2,.7);sx('whoosh',S3+1.2,.8);sx('whoosh',S3+2.6,.9);put(chime(),S3+3.1,.4)
for i in range(7):
    for k in range(4):sx('tick',S3+1.22+.15*i+.045*k,.45)
for s in(.22,.62,1.02):sx('pop',S4+s,.6);put(chime()[:int(.3*SR)],S4+s,.18)
sx('whoosh',S4+2.1,.6);sx('zip',S4+2.2,.5);sx('thud',HT,1.);sx('pop',HT+.02,.9);put(chime(),HT+.04,.5);sx('pop',S4+3.4,.8)
for k in range(11):sx('click',S4+3.82+.065*k,.5)
sx('sting',DUR-.75,.4)
M_=M.music(DUR,.02,[(H+.15,RS),(S2+.2,S2+1.),(HT-.4,HT)]);m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.36*sd+m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
json.dump({'shots':shots,'caps':caps,'flash':[[H,.7],[RS+.02,.25],[S2+1.0,.2],[HT,.35]],'ca':[H,H+.15,RS+.03,S2+1.,S3+.25,S3+2.75,HT],'cuts':cuts,'tilt':[S2+1.3,S2+2.0,S3+1.2]},open('plan.json','w'));print(DUR,cuts)
