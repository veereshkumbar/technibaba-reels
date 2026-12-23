import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.12;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,9)];S={};t=0;shots=[]
for n in names:S[n]=round(t,4);shots.append({'n':n,'f':round(T[n]['D']*30)});t+=T[n]['D']
DUR=t;N=int(round(DUR*SR));cuts=[S[n] for n in names[1:]]
V=[('l0a',0,.52,.38,'*RUKO!'),('l0a',.68,2.34,.90,'Tumhara UPI ka'),('l0a',2.5,3.52,2.38,''),
('l1a',0,1.58,3.76,'Tumne *QR scan kiya'),('l1a',1.84,2.92,5.24,'Aur *RACE shuru'),('l2a',0,1.58,6.36,''),
('l3a',0,.86,9.15,'Seedha pahuncha'),('l3a',.96,1.9,10.12,''),('l3a',2.1,3.98,11.02,'Poore India ka'),
('l4a',0,1.66,13.04,'Tumhare bank ko *ORDER'),('l4a',1.74,2.64,14.58,'*BEES *KAATO'),('l4a',2.86,4.42,15.52,'Dukaan ke bank ko *ORDER'),('l4a',4.62,5.52,17.0,'*BEES *JODO'),
('l5a',0,1.3,18.32,'Note kahin nahi gaya'),('l5a',1.46,2.86,19.62,'Sirf *DO *NUMBER badle'),('l6b',0,1.42,21.0,'Bank aapas mein'),('l6b',1.5,2.7,22.32,''),
('l7a',0,1.1,23.68,'Aur ye hota hai'),('l7a',1.18,2.12,24.72,''),('l7a',2.14,3.46,25.6,''),('l8',.38,2.12,27.46,''),('l9a',0,.8,29.42,''),('l9a',1.22,2.74,30.2,'')]
voice=np.zeros(N+SR);caps=[]
def load(f,a,b):
    box=f=='l8';af='highpass=f=420,lowpass=f=4200,acrusher=bits=9:mix=0.25,volume=2' if box else f'highpass=f=85,atempo={TP},equalizer=f=3200:t=q:w=1.1:g=3.5,equalizer=f=250:t=q:w=1:g=-1.5,acompressor=threshold=0.09:ratio=4:attack=4:release=80:makeup=2'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-to',str(b),'-i',f'vo/{f}.wav','-af',af,'-ar',str(SR),'-ac','1','/tmp/v.wav'],check=True);x=sf.read('/tmp/v.wav')[0]
    k=int(.012*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);r=np.sqrt(np.mean(x[np.abs(x)>.02]**2));return x*(.165/r)
for i,(f,a,b,s,w) in enumerate(V):
    x=load(f,a,b);p=int(s*SR);voice[p:p+len(x)]+=x;d=len(x)/SR;nx=V[i+1][3] if i+1<len(V) else DUR
    if s+d>nx+.03:print('OVERLAP',f,s,round(s+d,2),nx)
    if f=='l3a' and a==2.1:d=.95
    if w:
        ws=[(q.lstrip('*'),q[0]=='*') for q in w.split()];L=[len(q[0])+1.5 for q in ws];c=np.cumsum([0]+L[:-1])/sum(L);sh=[S[n]+T[n]['D'] for n in names if S[n]<=s+.1][-1]
        e=min(nx if d!=.95 else s+1.0,s+d+.4,sh);y=1500 if s<12.9 or s>18 else 1560
        if f=='l5a' or f=='l6b':y=1480
        caps.append({'s':s,'e':e,'t':[round(s+d*q*.94,3) for q in c],'w':ws,'y':y})
# aur nikal pada
caps.append({'s':7.12,'e':8.05,'t':[7.12,7.3,7.55],'w':[('Aur',False),('NIKAL',True),('pada',False)],'y':1560});caps.sort(key=lambda c:c['s'])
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
for s,g in((.40,1.),(2.72,1.),(10.2,1.),(14.62,.8),(17.1,.8),(25.5,1.)):put(braam(),s,.75*g);sx('impact',s,.75)
put(down(),.40,.45);sx('glitch',.14,.8)
for k in range(8):put(tick(),.62+.25*k,.10)
for s in(.75,1.0,1.5,1.75):put(heart(),s,.55)
for c in cuts:sx('whoosh',c,.85)
for c in(3.7,8.5,13.0,23.6):sx('riser',c,.35)
for s in(4.0,4.25,4.5):sx('blip',s,.5)
sx('zip',4.7,.7);sx('whoosh',5.35,.6);sx('swish',5.75,.7)
for k in range(4):sx('click',6.42+.13*k,.6)
for k in range(8):sx('tick',6.42+.09*k,.5)
sx('impact',7.05,.9);sx('thud',7.05,.8);sx('swish',8.1,.7);put(warp(),8.5,.5);sx('impact',9.85,.8);sx('swish',11.85,.7);sx('thud',11.9,.6)
sx('whoosh',15.62,.9);sx('thud',14.72,.7);sx('cash',17.2,.6);sx('thud',19.86,.8);sx('thud',20.28,.8);sx('whoosh',21.2,.9)
for k in range(9):sx('swish',21.15+.11*k,.28)
sx('thud',21.55,.7);sx('thud',21.85,.6);put(warp(1.5),23.7,.32)
for k in range(5):sx('tick',25.15+.09*k,.8)
sx('thud',25.6,.7);put(chime(),27.3,.42);sx('swish',29.45,.6);sx('pop',30.32,.9);sx('pop',30.94,.9);sx('sting',32.0,.5)
# music: quiet bullet time, full from the second scene
M_=M.music(DUR,2.72,[(12.75,13.0),(18.2,19.55),(23.3,23.6),(27.2,29.35)]);m=M_/np.abs(M_).max()
n0=int(2.72*SR);m[:n0]*=.35
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.58*np.clip(ev*14,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
sd=1-.35*np.clip(ev*14,0,1)
mix=np.stack([voice[:N]+fx[:N]*.40*sd+m[:N,c]*.52*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run('ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix.wav',shell=True,check=True)
json.dump({'shots':shots,'caps':caps,'flash':[[.40,.5],[2.72,.3],[7.05,.4],[9.85,.5],[14.65,.22],[17.1,.22],[25.5,.45]],'ca':[.14,.40,2.45,2.72,7.05,9.85,10.2,14.65,17.1,19.7,21.55,25.5,30.3,30.92],'cuts':cuts},open('plan.json','w'));print(DUR,cuts)
