MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03;T=json.load(open('tim.json'));names=['s%d'%i for i in range(1,8)];S={};t=0;shots=[]
for n in names:S[n]=round(t,4);shots.append({'n':n,'f':round(T[n]['D']*30)});t+=round(T[n]['D']*30)/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
V=[('l0a',0,1.52,.08,'Teen saal pehle *channel banaya'),('l0a',1.93,2.74,A('s1',1.92),'*LOGO daala'),('l0a',2.91,3.52,A('s1',2.88),'Phir *GAYAB'),
('l1a',0,1.74,A('s2',.02),'Is saal wapas aaya'),('l1a',1.93,3.32,A('s2',1.72),'145 post'),('l1a',3.41,3.88,A('s2',3.08),'*CRICKET'),('l1a',4.01,4.68,A('s2',3.56),'*UPI'),('l1a',4.79,5.23,A('s2',4.23),'*NEWS'),('l1a',5.31,5.96,A('s2',4.68),'sab daala'),
('l2a',.08,.82,A('s3',.05),''),('l2a',1.33,1.90,A('s3',.80),''),('l2a',2.03,4.56,A('s3',1.45),'Itne log toh *local *train |ke ek *darwaze pe |latakte hain'),
('l3a',.02,.94,A('s4',.12),'Phir *galti samajh aayi'),('l3a',.97,1.86,A('s4',1.32),'maine sab dikhaya'),('l3a',2.07,3.44,A('s4',2.42),'bas ye nahi ki |main *BANATA *KYA *HOON'),
('l4b',0,.95,A('s4',4.28),''),('l4b',1.15,2.0,A('s4',5.36),''),('l4b',2.05,3.36,A('s4',6.32),'Aur abhi *YE bana raha hoon'),
('l5a',0,.72,A('s5',.10),'*CRICKET *GAME'),('l5a',.78,2.08,A('s5',1.02),'teen din mein |*AI ke saath'),('l5a',2.54,4.40,A('s6',.62),'Pehle din saare players |ulte khade the'),
('l6a',0,1.29,A('s7',.10),'Ab sab *yahin banega'),('l6a',1.37,2.38,A('s7',1.50),'Aapke *saamne'),('l6a',2.53,3.54,A('s7',2.74),'*Toot-phoot ke saath'),('l7b',0,.44,A('s7',3.78),'Bolo'),('l7b',.50,2.08,A('s7',4.24),'')]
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
for c in cuts:sx('whoosh',c,.8);sx('riser',c,.25)
s=S['s1'];sx('whoosh',.02,.6);sx('pop',.24,.4)
for k in(.24,.64,1.04):sx('thud',s+k,1.);sx('impact',s+k,.45);sx('whoosh',s+k-.18,.4)
sx('whoosh',s+1.85,.8);put(braam(),s+2.2,.8);sx('impact',s+2.2,.65);sx('thud',s+2.2,.65);put(chime(),s+2.24,.5);sx('swish',s+3.0,.8);sx('pop',s+3.0,.7);put(down(.6),s+3.05,.6)
for k in(.28,.45,.62):sx('click',s+3+k,.9);put(tick(),s+3+k,.5)
s=S['s2'];sx('zip',s+.02,.5);sx('whoosh',s+.4,.8);sx('impact',s+.75,.8);sx('thud',s+.75,.9)
for k in range(8):sx('click',s+1.84+.12*k,.6);sx('pop',s+1.84+.12*k,.25)
for k in range(26):sx('thud' if k%3 else 'click',s+1.95+.085*k,.16)
put(braam(),s+2.68,.22);sx('impact',s+2.68,.4)
for k in(1.36,1.83,2.3):sx('whoosh',s+1.72+k-.18,.2);sx('thud',s+1.72+k,.3);sx('pop',s+1.72+k,.3)
s=S['s3'];sx('swish',s+.08,.5);put(braam(),s+.87,.6);sx('impact',s+.87,.6);sx('pop',s+.9,.6)
for k in range(16):
    for d_ in(0,.11):sx('thud',s+.05+.285*k+d_,.20)
tr_=F(rg.standard_normal(int(T['s3']['D']*SR)),'band',[90,700]);put(tr_*np.hanning(len(tr_))**.25,s,.10)
s=S['s4'];put(chime(),s+.72,.6);sx('pop',s+.72,.7)
for k in range(4):sx('swish',s+1.35+.18*k,.4)
sx('pop',s+3.38,.8);put(chime()[:int(.4*SR)],s+3.4,.4);sx('whoosh',s+4.1,.6);sx('impact',s+4.55,.5);put(braam(),s+5.4,.6);sx('impact',s+5.4,.6);sx('click',s+7.08,.9);put(warp(1.),s+6.9,.6);sx('whoosh',s+7.2,1.)
s=S['s5'];sx('pop',s+.2,.6);put(down(.4),s+.75,.4);sx('whoosh',s+1.12,.9);put(braam(),s+1.45,.8);sx('impact',s+1.45,.9);put(chime(),s+1.48,.6)
for k in(.40,.72):sx('click',s+1.35+2.05*k,.8);sx('swish',s+1.35+2.05*k,.4)
def crowd(d,g=1):t=tt(d);x=F(rg.standard_normal(len(t)),'band',[350,2200]);return x*(.7+.3*np.sin(t*5.3)*np.sin(t*1.7))*np.minimum(1,np.minimum(t/.25,(d-t)/.25))*g
put(crowd(1.9),s+1.4,.20);s=S['s6']
for k in range(6):sx('thud',s+.1+.24*k,.35)
put(crowd(3.2),s,.07);put(down(.7),s+1.72,.8);sx('impact',s+1.7,.7);sx('pop',s+2.0,.5);sx('thud',s+2.5,.5)
s=S['s7'];put(crowd(6.9),s,.09)
for k in range(5):sx('swish',s+.12+.07*k,.35)
sx('swish',s+2.5,.5);sx('crack',s+2.95,1.);sx('thud',s+2.95,.7);sx('click',s+3.35,.5);sx('click',s+3.5,.4);sx('impact',s+4.22,.7);put(braam(),s+4.22,.6)
for k in range(3):sx('pop',s+4.85+.14*k,.8);sx('whoosh',s+4.8+.14*k,.3)
put(chime(),s+5.2,.45);sx('sting',DUR-.8,.35)
M_=M.music(DUR,.02,[(S['s1']+3.0,S['s2']),(S['s4']+2.3,S['s4']+4.2),(S['s6']+1.65,S['s6']+3.15)]);m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.36*sd+m[:N,c]*.46*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
E=[S['s1']+2.2,S['s2']+.75,S['s2']+2.68,S['s3']+.87,S['s4']+5.4,S['s5']+1.45,S['s6']+1.72,S['s7']+2.95]
json.dump({'shots':shots,'caps':caps,'flash':[[S['s1']+2.2,.3],[S['s5'],.7],[S['s5']+1.45,.3],[S['s7']+2.95,.2]],'ca':[.24]+E,'cuts':cuts},open('plan.json','w'));print(DUR,cuts)
