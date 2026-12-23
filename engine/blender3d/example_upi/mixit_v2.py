MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,9)];S={};t=0;shots=[]
for n in names:S[n]=round(t,4);shots.append({'n':n,'f':round(T[n]['D']*30)});t+=T[n]['D']
DUR=t;N=int(round(DUR*SR));cuts=[S[n] for n in names[1:]]
V=[('hA0',0,.96,.08,'Kya tumhe *PATA hai'),('hA0',1.0,2.16,1.10,'UPI mein'),('hA0',2.2,3.12,2.32,''),('hB1',0,.58,3.42,'Aao'),('hB1',.82,2.36,3.95,''),
('nl1b',0,1.38,5.68,'Tumne *QR scan kiya'),('nl1b',1.54,2.52,7.14,'Aur *RACE shuru'),('nl2a',0,.88,8.28,''),('nl2a',1.0,1.84,9.08,'Aur *NIKAL pada'),
('nl3a',0,.94,11.04,'Seedha pahuncha'),('nl3a',1.0,1.92,12.02,''),('nl3a',2.12,3.86,12.92,'Poore India ka'),
('nl4b',0,1.34,14.95,'Tumhare bank ko *ORDER'),('nl4b',1.44,2.3,16.48,'*BEES *KAATO'),('nl4b',2.48,3.98,17.40,'Dukaan ke bank ko *ORDER'),('nl4b',4.08,5.05,18.90,'*BEES *JODO'),
('nl5a',0,1.22,20.22,'Note kahin nahi gaya'),('nl5a',1.32,2.72,21.50,'Sirf *DO *NUMBER badle'),('nl6a',0,1.3,22.90,'Bank aapas mein'),('nl6a',1.56,2.46,24.22,''),
('nl7b',0,.96,25.60,'Aur ye hota hai'),('nl7b',1.14,2.0,26.62,''),('nl7b',2.18,3.54,27.48,''),('l8',.38,2.12,29.36,''),('nq0',0,.88,31.32,''),('nq0',2.6,3.3,32.17,''),('nq0',3.31,4.24,32.85,'')]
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
FS=json.load(open('vo/fstart.json'))
if MODE=='F':V=[(f,a,b,FS[i],w) for i,(f,a,b,s,w) in enumerate(V)]
for i,(f,a,b,s,w) in enumerate(V):
    x=load(f,a,b);p=int(s*SR);voice[p:p+len(x)]+=x;d=len(x)/SR;nx=V[i+1][3] if i+1<len(V) else DUR
    if s+d>nx+.03:print('OVERLAP',f,s,round(s+d,2),nx)
    if f=='nl3a' and a==2.12:d=.95
    if w:
        ws=[(q.lstrip('*'),q[0]=='*') for q in w.split()];L=[len(q[0])+1.5 for q in ws];c=np.cumsum([0]+L[:-1])/sum(L);sh=[S[n]+T[n]['D'] for n in names if S[n]<=s+.1][-1]
        e=min(nx if d!=.95 else s+1.0,s+d+.4,sh);y=1610 if 3.3<s<5 else 1560 if 7.9<s<9.9 or 14.8<s<19.9 else 1500
        if f in('nl5a','nl6a'):y=1480
        caps.append({'s':s,'e':e,'t':[round(s+d*q*.94,3) for q in c],'w':ws,'y':y})
# aur nikal pada
caps.append({'s':4.72,'e':5.55,'t':[4.72,4.86,5.1],'w':[('mein',False),('batata',False),('hoon',False)],'y':1670});caps.sort(key=lambda c:c['s'])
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
for s,g in((.40,1.),(2.62,1.),(3.98,1.),(12.1,1.),(16.52,.8),(19.0,.8),(27.4,1.)):put(braam(),s,.75*g);sx('impact',s,.75)
put(down(),0.4,.45);sx('glitch',0.14,.8)
for k in range(8):put(tick(),.62+.25*k,.10)
for s in(.75,1.0,1.5,1.75):put(heart(),s,.55)
for c in cuts:sx('whoosh',c,.85)
for c in(5.6,10.4,14.9,25.5):sx('riser',c,.35)
for s in(5.9,6.15,6.4):sx('blip',s,.5)
sx('zip',6.600,.7);sx('whoosh',7.250,.6);sx('swish',7.650,.7)
for k in range(4):sx('click',8.320+.13*k,.6)
for k in range(8):sx('tick',8.320+.09*k,.5)
sx('impact',8.950,.9);sx('thud',8.950,.8);sx('swish',10.000,.7);put(warp(),10.400,.5);sx('impact',11.750,.8);sx('swish',13.750,.7);sx('thud',13.800,.6)
sx('whoosh',17.520,.9);sx('thud',16.620,.7);sx('cash',19.100,.6);sx('thud',21.760,.8);sx('thud',22.180,.8);sx('whoosh',23.100,.9)
for k in range(9):sx('swish',23.050+.11*k,.28)
sx('thud',23.450,.7);sx('thud',23.750,.6);put(warp(1.5),25.600,.32)
for k in range(5):sx('tick',27.050+.09*k,.8)
sx('thud',27.500,.7);put(chime(),29.200,.42);sx('swish',31.350,.6);sx('pop',32.220,.9);sx('pop',32.840,.9);sx('sting',33.900,.5)
for s in(4.48,4.88,5.22):sx('tick',s,1.);put(tick(),s,.3)
sx('thud',4.38,.7);sx('riser',5.6,.3)
# music: quiet bullet time, full from the second scene
M_=M.music(DUR,3.96,[(5.35,5.6),(14.65,14.9),(20.1,21.45),(25.2,25.5),(29.1,31.25)]);m=M_/np.abs(M_).max()
n0=int(3.96*SR);m[:n0]*=.35
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.74*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
sd=np.convolve(1-.66*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')
hk=np.ones(N);hk[int(.62*SR):int(5.4*SR)]=.6;hk=np.convolve(hk,np.ones(4800)/4800,'same');fx[:N]*=hk
mix=np.stack([voice[:N]+fx[:N]*.36*sd+m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
json.dump({'shots':shots,'caps':caps,'flash':[[.40,.5],[2.62,.3],[3.98,.5],[8.95,.4],[11.75,.5],[16.55,.22],[19.0,.22],[27.4,.45]],'ca':[.14,.40,2.3,2.62,3.98,4.48,4.88,5.22,8.95,11.75,12.1,16.55,19.0,21.6,23.45,27.4,32.2,32.82],'cuts':cuts},open('plan.json','w'));print(DUR,cuts)
