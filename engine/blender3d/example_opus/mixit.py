import json,numpy as np,soundfile as sf,subprocess,sys,os
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
from music import music
SR=48000;TP=1.1;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,9)];S={};t=0;shots=[]
for n in names:S[n]=t;shots.append({'n':n,'f':round(T[n]['D']*30)});t+=T[n]['D']
DUR=t;N=int(DUR*SR)
# file, src a, src b, start, words (*kw)  ('' = 3D text already says it)
V=[('l0',0,.86,.04,'Ye video'),('l0',1.0,2.5,.88,''),('l1',0,1.06,3.03,'Ye banayi hai'),('l1',1.36,3.08,3.92,''),
('l2',0,1.3,6.12,'Wo sirf *CODE likhta hai'),('l2',1.58,3.72,7.5,'Aur code se *3D ban jaata hai'),
('l3b',0,1.34,9.55,'Pehle *WIREFRAME'),('l3b',1.62,2.46,10.98,'Phir *MODEL'),('l3b',2.82,3.52,11.98,'Phir *LIGHT'),('l3b',3.9,4.54,12.6,'Aur phir'),('l3b',4.78,6.0,13.22,'*GARMA *GARAM *CHAI'),
('l4',0,2.42,15.55,'Bolo toh chai ki *APP bhi'),('l4',2.6,3.54,17.82,'Har *SCREEN'),('l4',3.56,4.34,18.72,'Har *BUTTON'),
('l5c',0,1.62,20.25,'Ye jo tum dekh rahe ho'),('l5c',1.9,3.8,21.8,'Har *FRAME coding se bana hai'),
('l6',0,.9,24.12,''),('l6',1.06,2.14,26.0,''),('l7',0,.92,28.08,''),('l7',.95,1.74,30.1,''),('l7',1.82,3.45,30.85,'')]
voice=np.zeros(N+SR);caps=[]
def load(f,a,b):
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-to',str(b),'-i',f'vo/{f}.wav','-af',f'highpass=f=85,atempo={TP},equalizer=f=3200:t=q:w=1.1:g=3,equalizer=f=250:t=q:w=1:g=-1.5,acompressor=threshold=0.09:ratio=3.5:attack=4:release=90:makeup=2','-ar',str(SR),'-ac','1','/tmp/v.wav'],check=True);x=sf.read('/tmp/v.wav')[0]
    k=int(.012*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);r=np.sqrt(np.mean(x[np.abs(x)>.02]**2)) if (np.abs(x)>.02).any() else 1;return x*(.16/r)
for i,(f,a,b,s,w) in enumerate(V):
    x=load(f,a,b);p=int(s*SR);voice[p:p+len(x)]+=x;d=(b-a)/TP
    print(f,round(s,2),round(s+d,2))
    if w:
        ws=[(q.lstrip('*'),q[0]=='*') for q in w.split()];L=[len(q[0])+1.5 for q in ws];c=np.cumsum([0]+L[:-1])/sum(L);nx=V[i+1][3] if i+1<len(V) else DUR
        end=min(nx,s+d+.45);sh=[S[n]+T[n]['D'] for n in names if S[n]<=s+.1][-1];caps.append({'s':s,'e':min(end,sh),'t':[round(s+d*q*.94,3) for q in c],'w':ws,'y':1580 if 15.5<=s<20 else 1455})
SFX=[('riser',.8,.6),('impact',.8,1.),('pop_in',.98,.5),('thud',1.42,.7),('thud',1.8,.6),('whoosh',3.0,.8),('thud',3.88,.8),('impact',4.6,.8),('whoosh',6.0,.8),('type',6.05,.5),('type',6.5,.4),('type',7.0,.35),('zip',9.45,.7),
('blip',9.6,.5),('tick',9.8,.5),('tick',10.0,.5),('tick',10.2,.5),('tick',10.4,.5),('blip',11.0,.5),('click',12.05,.9),('thud',12.05,.8),('pop',12.3,.4),('whoosh',13.25,.8),('ding',13.7,.7),('whoosh',15.5,.8),('thud',15.85,.6),('pop',16.0,.4),('click',17.05,.9),('pop',17.6,.5),('swish',17.95,.7),('tick',18.2,.5),('tick',18.4,.5),('tick',18.6,.5),('whoosh',20.0,.8),('riser',22.9,.7),('impact',22.9,1.),('whoosh',24.0,.7),('thud',24.2,.7),('impact',25.05,.7),('thud',26.15,.7),('impact',27.05,.8),('whoosh',28.0,.8),('pop',28.35,.5)]+[('tick',28.75+.1*k,.4) for k in range(9)]+[('click',29.75,1.),('zip',30.3,.5),('thud',30.4,.6),('pop',30.95,.7),('pop',31.13,.7),('sting',33.0,.5)]
fx=np.zeros(N+SR);al={'pop_in':'popin'}
for k,s,g in SFX:
    r=X.render(k) or X.render(al.get(k,k))
    if r is None:print('missing',k);continue
    x,an,_=r;p=int((s-an)*SR);x=x*g;o=max(0,-p);p=max(0,p);x=x[o:][:len(fx)-p];fx[p:p+len(x)]+=x
m=music(DUR,.8,[(9.5,12.0),(22.4,22.9),(29.8,30.35)]);m/=np.abs(m).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=1-.62*np.clip(ev*14,0,1);k=np.ones(2400)/2400;duck=np.convolve(duck,k,'same')
fade=np.ones(N);fade[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))**.7
mix=np.stack([voice[:N]*1.0+fx[:N]*.36+m[:N,c]*.52*duck for c in(0,1)],1)*fade[:,None]
sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run('ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=8 -ar 48000 mix.wav',shell=True,check=True)
json.dump({'shots':shots,'caps':caps,'flash':[[.8,.55],[12.05,.35],[22.9,.6],[25.05,.12],[27.05,.12]]},open('plan.json','w'));print(DUR)
vr=20*np.log10(np.sqrt(np.mean(voice[:N][np.abs(voice[:N])>.02]**2)));mr=20*np.log10(np.sqrt(np.mean((m[:N,0]*.52*duck)[ev>.02]**2)));print('voice',vr,'music under voice',mr)
