MODE=__import__('sys').argv[1]
import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/tmp/tb/engine');import sfx_lib as X
import music as M
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TP=1.03
SEG=[('h0','hook',22,64),('b1','before',0,60),('c1','chat1',0,96),('c2','chat2',96,96),('s1','sk_Slog',13,90),('w1','sw_CoverDrive',36,35),('w2','sw_Pull',36,35),('w3','sw_UpperCut',36,35),('p1','h_Loft',27,38),('p2','r_four_pull',0,34),('d1','crowd1',20,36),('d2','crowd2',24,54),('m1','c_tall',92,42),('m2','r_six',44,40),('u1','p_turn',0,46),('u2','p_face',39,18),('u3','p_turn',62,24),('u4','studio',66,44),('x1','wide',234,46),('x2','w_Night_fans',30,68),('x3','w_Evening_fans',20,78)]
T={};S={};t=0;shots=[];names=[q[0] for q in SEG]
for n,c,o,f in SEG:S[n]=round(t,4);shots.append({'n':c,'f':f,'o':o,'r':1.0,'c':1.22,'p':56});T[n]={'D':f/30};t+=f/30
DUR=t;N=int(DUR*SR);cuts=[S[n] for n in names[1:]]
A=lambda n,x:S[n]+x
K10=[('k10d',0,.97,A('x1',.05),'Ab *TESTERS chahiye'),('k10d',1.03,3.20,A('x2',.02),'*ANDROID hai to |mujhe *EMAIL *DM karo')]
V=[('k0e',0,1.16,A('h0',.03),'Is game ka |*BATSMAN'),('k0e',1.44,2.22,A('h0',1.26),'main *KHUD hoon'),
('k1b',0,.84,A('b1',.04),'Par *SHURU mein'),('k1b',1.0,1.95,A('b1',.94),'ye *AISA dikhta tha'),
('k2b',.08,.90,A('c1',.04),'Claude ko bola'),('k2b',1.16,3.24,A('c1',1.02),''),
('k3b',0,1.17,A('c2',.03),'Claude ne |*MANA kar diya'),('k3b',1.34,3.02,A('c2',1.24),''),
('k4a',0,1.32,A('s1',.04),'Toh maine |*KHUD *BAT uthaya'),('k4a',1.54,3.0,A('s1',1.45),'aur saare *SHOTS |*RECORD kiye'),
('k5a',0,.66,A('w1',.10),''),('k5a',1.16,1.78,A('w2',.10),''),('k5a',2.08,2.62,A('w3',.10),''),
('k6a',0,1.12,A('p1',.03),'Ab game ka batsman'),('k6a',1.20,2.34,A('p2',-.06),'*BILKUL mere |*JAISA khelta hai'),
('k7c',0,1.0,A('d1',.04),'Pehle *CROWD |aisa tha'),('k7c',1.26,2.16,A('d2',.05),'aur ab *AISA'),
('k8e',0,1.96,A('m1',.05),'*CAMERA bhi ab |bilkul *FILM jaisa'),
('k9b',0,1.36,A('u1',.05),'Aur *APNA *PLAYER |khud banao'),('k9b',1.74,2.28,A('u2',.02),''),('k9b',2.42,3.08,A('u3',.02),''),('k9b',3.22,3.72,A('u4',.02),''),('k9b',3.84,4.36,A('u4',.66),'')]+K10+[
('k11a',0,1.10,A('x3',.04),'Aur *COMMENT mein batao'),('k11a',1.24,2.30,A('x3',1.16),'game mein |*KYA *BADLUN?')]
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
def crack(g=1.):t=tt(.35);return (F(rg.standard_normal(len(t)),'band',[900,6500])*np.exp(-t*95)*1.4+np.sin(2*np.pi*610*t)*np.exp(-t*48)+.7*np.sin(2*np.pi*1180*t)*np.exp(-t*70)+.6*np.sin(2*np.pi*150*t)*np.exp(-t*30))*g
def roar(d,seed=2,r0=.35):t=tt(d);r=np.random.default_rng(seed);x=F(r.standard_normal(len(t)),'band',[320,2400]);y=F(r.standard_normal(len(t)),'band',[1800,4200])*.35;return (x+y)*np.minimum(1,t/r0)*np.minimum(1,(d-t)/.35)
def swish(d=.3):t=tt(d);return F(rg.standard_normal(len(t)),'band',[500,3200])*np.sin(np.pi*t/d)**3
hit=lambda n,o:S[n]+(53-o)/30
put(swish(),hit('h0',22)-.28,.7);put(crack(),hit('h0',22),1.);sx('impact',hit('h0',22),.6);put(roar(1.3),hit('h0',22)+.05,.35)
s=S['b1'];put(down(),s+.05,.5);put(boing(),s+.95,.4)
s=S['c1'];keys(s+.15,2.2,.6);sx('pop',s+.03,.6);sx('swish',s+2.75,.5)
s=S['c2'];put(buzz(.3),s+.34,.9);sx('impact',s+.35,.8);sx('pop',s+1.2,.5);keys(s+1.25,1.0,.4,5)
s=S['s1'];put(warp(1.25),s,.4);put(swish(),hit('s1',13)-.28,.8);put(crack(),hit('s1',13),1.);sx('impact',hit('s1',13),.7);[sx('tick',s+.38+.05*k,.3) for k in range(16)]
for n in('w1','w2','w3'):h=hit(n,36);put(swish(),h-.26,.7);put(crack(),h,1.);put(roar(.6,3),h,.25)
h=hit('p1',27);put(swish(),h-.28,.7);put(crack(),h,1.);put(roar(1.4,4),h+.05,.4);put(crack(),S['p2']+22/30,.9)
put(roar(1.2,5,.2)*.4,S['d1'],.25);put(roar(1.9,6,.25),S['d2'],.85);sx('impact',S['d2']+.2,.7)
s=S['m1'];put(warp(1.3),s,.45);sx('impact',S['m2'],.5);put(roar(1.4,7),S['m2'],.35)
for k in range(4):sx('pop',S['u1']+.4*k,.5)
sx('swish',S['u2'],.5);sx('swish',S['u3'],.5);sx('pop',S['u3']+.35,.5);s=S['u4'];keys(s+.05,1.1,.6,8);put(chime(),s+.7,.4)
put(swish(),S['x1']+.75,.6);put(crack(),S['x1']+1.03,.9);put(roar(1.,8),S['x1']+1.1,.3)
s=S['x2'];sx('pop',s+.05,.6);keys(s+.3,.8,.7,9);sx('swish',s+1.3,.6);sx('ding',s+1.45,.7);s=S['x3'];sx('pop',s+.05,.6);keys(s+.3,1.1,.7,4);sx('ding',s+1.75,.7);put(roar(2.5,9),s,.18)
M_=M.music(DUR,S['s1'],[(S['b1'],S['c2']+1.2),(S['d1'],S['d2'])])
m=np.pad(M_,((0,99),(0,0)))/np.abs(M_).max()*.68
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.88*np.clip(ev*16,0,1),np.ones(2400)/2400,'same')
fade=np.ones(N);fade[-int(.2*SR):]=np.linspace(1,0,int(.2*SR))
sd=np.convolve(1-.80*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')

mix=np.stack([voice[:N]+fx[:N]*.50*sd+(0 if MODE=='N' else 1)*m[:N,c]*.62*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
sf.write(f'/tmp/voice{MODE}.wav',voice[:N],SR);sf.write(f'/tmp/bed{MODE}.wav',mix[:,0]-voice[:N],SR)
Y=(1,.80,.12);WH=(1,1,1);RD=(1,.36,.32);GN=(.43,1,.8);e=S
ti=[(e['w1']+.12,e['w2'],'COVER DRIVE',128,WH,235),(e['w2']+.12,e['w3'],'PULL SHOT',150,WH,235),(e['w3']+.12,e['p1'],'UPPER CUT',145,WH,235),(e['u2'],e['u3'],'CHEHRA',165,Y,235),(e['u3'],e['u4'],'JERSEY',170,Y,235),(e['u4'],e['u4']+.62,'NAAM',190,Y,235),(e['u4']+.62,e['x1'],'NUMBER',170,Y,235)]
if MODE=='V':json.dump({'shots':shots,'caps':caps,'titles':ti,'S':S,'cards':[(e['x2'],e['x3'],0,15,.3,.9,1.45),(e['x3'],99,1,19,.3,1.2,1.75)],'small':[(e['c1'],e['s1'],'Chat recreated for this video'),(e['s1'],e['w1'],'Real motion tracking of my own batting')],'flash':[[hit('h0',22),.35],[hit('s1',13),.35],[e['d2']+.2,.2]]+[[hit(n,36),.25] for n in('w1','w2','w3')],'ca':[hit('h0',22),e['c2']+.35,hit('s1',13)],'cuts':[c for c in cuts if c not in(S['c2'],S['d2'])]},open('plan.json','w'))
print(MODE,DUR,S)
pk=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
for i,(f,a,b,s0,w) in enumerate(V):print(f,round(pk(voice[:N],s0,s0+(b-a)/TP)-pk(mix[:,0]-voice[:N],s0,s0+(b-a)/TP),1),end=' ')
