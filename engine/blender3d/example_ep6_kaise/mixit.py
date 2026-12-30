import sys,json,numpy as np,soundfile as sf,subprocess
MODE=sys.argv[1]
import fxlib as FX
from fxlib import *
TP=1.03
# line: file, start, end, lead-in, shot group frames, words [(text,time in file)]  * = key word
A=lambda f,a,b,w:dict(f=f,a=a,b=b,w=w)
LN={'A':A('A23',.0,2.45,[('Pehle',.0),('*DIN',.24),('mera',.50),('batsman',.78),('/ek',1.38),('*CAPSULE',1.64),('tha',2.12)]),
'B':A('b41',.0,1.34,[('Ek',0),('hafte',.22),('baad',.46),('/*YE',.78)]),
'C':A('c41',.03,2.36,[('Tumne',0.03),('poocha',.24),('/*CLAUDE',.60),('se',1.04),('*GAME',1.18),('/*KAISE',1.38),('banate',1.72),('hain?',2.12)]),
'D':A('d41',.0,2.40,[('Sach',0),('bataun?',.30),('/*EK',.90),('*PROMPT',1.20),('se',1.66),('/nahi',1.94),('banta',2.10)]),
'E':A('E23',.02,2.76,[('Poore',.02),('*66',.22),('*BAAR',.72),('badla',1.22),('/tab',2.0),('jaake',2.14),('bana',2.44)]),
'F':A('f23',.08,3.30,[('Beech',.08),('mein',.32),('to',.48),('/ye',.60),('bhi',.82),('hua',.98),('/*OUT',1.72),('hote',1.94),('hi',2.14),('/*KAMAR',2.34),('ghoom',2.72),('gayi',2.92)]),
'G':A('g7',.0,1.70,[('Chaar',0),('*STEP',.20),('hain',.62),('/*SAVE',1.0),('kar',1.32),('lo',1.46)]),
'H':A('h41',.02,3.66,[('Pehla:',.02),('/idea',.32),('*CHHOTA',.78),('rakho',1.16),('/poora',1.50),('match',1.78),('nahi',2.14),('/sirf',2.50),('*AAKHRI',2.82),('*OVER',3.30)]),
'I':A('i7',.06,2.90,[('Doosra:',.06),('/pehle',.84),('*RULES',1.06),('banwao',1.26),('/*GRAPHICS',1.84),('baad',2.24),('mein',2.60)]),
'J':A('j41',.02,2.94,[('Teesra:',.02),('/khud',.74),('*KHELO',.92),('aur',1.24),('/har',1.96),('*GALTI',2.18),('pakdo',2.46)]),
'K':A('k41',.02,2.34,[('Chautha:',.02),('/ek',.40),('baar',.74),('mein',.96),('/*EK',1.12),('*CHEEZ',1.44),('theek',1.68),('karwao',1.96)]),
'L':A('l41',.02,2.90,[('*STARTER',.02),('*PROMPT',.32),('chahiye?',.66),('/Comment',1.60),('mein',1.90),('/*GAME',2.10),('likho',2.40)]),
'M':A('m41',.02,3.88,[('Aur',.02),('us',.25),('*DOST',.40),('ko',.68),('bhejo',.82),('/jo',1.42),('har',1.6),('*SAAL',1.8),('bolta',2.05),('hai',2.28),('/is',2.68),('saal',2.85),('/*APNA',3.05),('*GAME',3.28),('banaunga',3.5)]),
'N':A('n7',.0,3.42,[('*FOLLOW',.0),('karo',.40),('/agle',.96),('episode',1.2),('mein',1.75),('/*TESTERS',2.14),('mera',2.5),('game',2.72),('todenge',2.95)])}
R=lambda l,t:(t-LN[l]['a'])/TP            # moment inside a line
Lg=lambda l:(LN[l]['b']-LN[l]['a'])/TP
fr=lambda s:int(round(s*30))
SH=[];AT={};n=0
def shot(name,f,m=(),line=None,lead=.04):
    global n
    if line:AT[line]=n/30+lead
    SH.append(dict(n=name,f=f,m=[round(x,3) for x in m]));s=n/30;n+=f;return s
S={}
c1=fr(R('A',1.40)+.04);S['cap1']=shot('cap1',c1,line='A')
S['cap2']=shot('cap2',fr(Lg('A')+.04)-c1+12,[.62])
S['now']=shot('now',fr(Lg('B')+.12),line='B');S['roar']=shot('roar',17)
S['ask1']=shot('ask1',fr(Lg('C')+.12),line='C')
S['prompt']=shot('prompt',fr(Lg('D')+.42),[R('D',1.94)+.04,R('D',1.20)+.02],line='D')
S['evo']=shot('evo',fr(Lg('E')+.14),line='E');S['line']=shot('line',42)
S['bug']=shot('bug',fr(Lg('F')+.45),[R('F',2.34)+.02],line='F')
S['steps']=shot('steps',fr(Lg('G')+.28),[R('G',1.0)],line='G')
S['s1']=shot('s1',fr(Lg('H')+.14),[R('H',1.50),R('H',2.50)],line='H')
S['s2']=shot('s2',fr(Lg('I')+.55),[.30,1.15,R('I',1.80)],line='I')
S['s3']=shot('s3',fr(Lg('J')+.34),[R('J',1.24),.40],line='J')
S['s4']=shot('s4',fr(Lg('K')+.30),line='K')
S['ask']=shot('ask',fr(Lg('L')+.62),[R('L',1.60),R('L',2.62)],line='L')
S['share']=shot('share',fr(Lg('M')+.34),[R('M',1.42),.42,R('M',3.05)],line='M')
S['follow']=shot('follow',fr(Lg('N')+.42),[R('N',.96),R('N',2.95)+.04,.52],line='N')
DUR=n/30;N=int(DUR*SR);cuts=[v for k,v in S.items() if k!='cap1'];M_={s['n']:s['m'] for s in SH}
CL="aresample=48000,highpass=f=82,equalizer=f=280:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1:g=1.8,equalizer=f=10000:t=q:w=.8:g=3,deesser=i=0.25,acompressor=threshold=0.12:ratio=2.6:attack=8:release=120:makeup=1.5"
voice=np.zeros(N+SR);caps=[];keysL=list(LN)
for i,l in enumerate(keysL):
    q=LN[l];subprocess.run(['ffmpeg','-y','-v','error','-ss',str(q['a']),'-to',str(q['b']),'-i',f"vo/{q['f']}.wav",'-af',f'aresample=48000,afftdn=nr=8:nf=-50,atempo={TP},'+CL,'-ar','48000','-ac','1','/tmp/v.wav'],check=True)
    x=sf.read('/tmp/v.wav')[0];k=int(.012*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);x*=.185/np.sqrt(np.mean(x[np.abs(x)>.02]**2));p=int(AT[l]*SR);voice[p:p+len(x)]+=x
    end=AT[l]+Lg(l);nx=AT[keysL[i+1]] if i+1<len(keysL) else DUR
    if end>nx+.02:print('OVERLAP',l,end,nx)
    W=[(w.lstrip('/*'),w.lstrip('/')[0]=='*',AT[l]+max(0,R(l,t))) for w,t in q['w']];ch=[[]]
    for j,w in enumerate(W):
        if q['w'][j][0][0]=='/':ch.append([])
        ch[-1].append(w)
    for j,c in enumerate(ch):
        sx_=[s for s in S.values() if s>c[-1][2]+.05];e=ch[j+1][0][2] if j+1<len(ch) else min(end+.35,min(sx_+[DUR]))
        caps.append(dict(t=[round(w[2],3) for w in c],e=round(e,3),w=[(w[0],w[1]) for w in c]))
# ---- sound
FX.fx=np.zeros(N+3*SR)
s=S['cap1'];put(braam(36.7,1.4),s,.45);sx('pop',s+.02,.5)
s=S['cap2'];sx('impact',s,.85);put(boing(),s+.12,.8);put(boing(.6),s+.40,.5);sx('pop',s+.62,.7);sx('tick',s+.70,.6)
s=S['now'];h=s+(53-30)/1.15/30;sx('whoosh',s,.8);put(swish(),h-.26,.9);put(crack(),h,1.15);sx('impact',h,.8);put(roar(1.7,3),h+.03,.55)
sx('impact',S['roar'],.55);put(roar(1.1,4,.05),S['roar'],.6)
s=S['ask1'];sx('swish',s+.05,.6);sx('pop',s+.12,.7);sx('ding',s+.62,.35)
s=S['prompt'];keys(s+.18,M_['prompt'][1]-.25,.75,5);sx('click',s+M_['prompt'][1],1.);sx('impact',s+M_['prompt'][0],.95);put(buzz(.32),s+M_['prompt'][0],.8);put(down(.5),s+M_['prompt'][0]+.42,.4)
s=S['evo'];D=SH[6]['f']/30;put(warp(D),s,.42)
for i in range(6):
    t=s+D*(i+.86)/7.9;sx('swish',t-.02,.5);tn=tt(.5);f=392*2**([0,2,4,7,9,12][i]/12);put((np.sin(2*np.pi*f*tn)+.4*np.sin(4*np.pi*f*tn))*np.exp(-tn*8),t,.34);sx('tick',t,.5)
h=s+D*17/52;put(swish(),h-.24,.5);put(crack(),h,.6)
s=S['line']
for i in range(7):sx('pop',s+.05+.035*i,.35+.03*i)
h=s+17/1.05/30;put(swish(),h-.26,.7);put(crack(),h,1.2);put(crack(),h+.012,.7);sx('impact',h,.75);put(roar(1.,7),h+.05,.4)
s=S['bug'];fz=s+M_['bug'][0];put(roar(.9,8)*.6,s,.2);put(down(.5),fz-.35,.55);sx('impact',fz,.9);put(squelch(.45,3),fz+.02,.8);put(boing(.7),fz+.12,.7);sx('pop',fz+.27,.6);sx('pop',fz+.57,.6)
s=S['steps']
for i in range(4):sx('swish',s+.06*i+.08,.4);sx('tick',s+.06*i+.25,.6)
sx('ding',s+M_['steps'][0]+.15,.75);sx('pop',s+M_['steps'][0],.6)
s=S['s1'];put(chime(),s+.02,.35);sx('swish',s+M_['s1'][0]+.25,.6);sx('pop',s+M_['s1'][0],.6);sx('pop',s+M_['s1'][1],.6);[sx('tick',s+M_['s1'][1]+.10+.11*k,.6) for k in range(6)];put(swish(),s+28/30-.25,.4);put(crack(),s+(1094-1062)/30,.6)
s=S['s2'];a,b,c=M_['s2'];put(chime(),s+.02,.35);[sx('pop',s+a+i*(b-a)/3,.6) for i in range(3)];sx('whoosh',s+c+.15,.7);put(crack(),s+c+28/30,.85);put(roar(.8,9),s+c+.98,.3)
s=S['s3'];put(chime(),s+.02,.35)
for i in range(4):t=s+M_['s3'][0]+i*M_['s3'][1];sx('swish',t,.45);put(buzz(.12),t+.14,.45);sx('click',t+.16,.8)
s=S['s4'];put(chime(),s+.02,.35);d=SH[13]['f']/90
for i in range(3):sx('whoosh',s+i*d+.34,.5);sx('ding',s+i*d+.52,.4)
s=S['ask'];sx('impact',s,.4);sx('swish',s+.06,.5);keys(s+M_['ask'][0]+.05,M_['ask'][1]-M_['ask'][0]-.15,.8,9);sx('click',s+M_['ask'][1],1.);sx('ding',s+M_['ask'][1]+.05,.7);put(chime(),s+M_['ask'][1]+.28,.45)
s=S['share'];[sx('pop',s+M_['share'][0]+i*M_['share'][1],.65) for i in range(4)];put(boing(.4),s+M_['share'][0]+3*M_['share'][1]+.05,.4);sx('impact',s+M_['share'][2],.7);sx('pop',s+.03,.4)
s=S['follow'];sx('click',s+.52,1.);put(chime(),s+.55,.4);t=s+M_['follow'][1];sx('impact',t,1.)
tn=tt(.9);g=F(FX.rg.standard_normal(len(tn)),'high',3200)*np.exp(-tn*13);
for f,o in((2900,0),(4100,.03),(5300,.07),(3500,.12),(6100,.16)):g+=.6*np.sin(2*np.pi*f*(tn-o))*np.exp(-np.maximum(0,tn-o)*16)*(tn>=o)
put(g,t,.8)
for c in cuts:
    if c not in(S['now'],S['cap2']):sx('whoosh',c,.42)
fx=FX.fx
mu=M.music(DUR,S['now'],[(S['prompt']+M_['prompt'][0]-.05,S['evo']),(S['bug']+M_['bug'][0]-.1,S['steps']),(S['share'],S['share']+M_['share'][2])]);m=np.pad(mu,((0,99),(0,0)))/np.abs(mu).max()*.68
ev=np.convolve(np.abs(voice[:N]),np.ones(4800)/4800,'same');duck=np.convolve(1-.86*np.clip(ev*16,0,1),np.ones(2400)/2400,'same');sd=np.convolve(1-.74*np.clip(ev*16,0,1),np.ones(1200)/1200,'same')
fade=np.ones(N);fade[-int(.18*SR):]=np.linspace(1,0,int(.18*SR))
mix=np.stack([voice[:N]+fx[:N]*.52*sd+(0 if MODE=='N' else 1)*m[:N,c]*.62*duck for c in(0,1)],1)*fade[:,None];sf.write('/tmp/raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run(f'ffmpeg -y -v error -i /tmp/raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mix{MODE}.wav',shell=True,check=True)
bed=mix[:,0]-voice[:N]
print(MODE,round(DUR,2),{k:round(v,2) for k,v in S.items()})
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
print('voice over bed dB:',{l:round(db(voice[int(AT[l]*SR):int((AT[l]+Lg(l))*SR)])-db(bed[int(AT[l]*SR):int((AT[l]+Lg(l))*SR)]),1) for l in LN})
if MODE=='V':
    e=S;H=e['now']+(53-30)/1.15/30;HL=e['line']+17/1.05/30
    json.dump(dict(shots=SH,caps=caps,cuts=[c for c in cuts if c not in(e['cap2'],)],ca=[e['cap2'],H,e['prompt']+M_['prompt'][0],HL,e['bug']+M_['bug'][0],e['follow']+M_['follow'][1]],flash=[[e['cap2'],.35],[H,.35],[HL,.35],[e['bug']+M_['bug'][0],.3],[e['follow']+M_['follow'][1],.5]],
     small=[(e['cap1'],e['now'],'Game ka asli pehla version, 22 Dec'),(e['prompt'],e['evo'],'Prompt box is an illustration'),(e['bug'],e['steps'],'Real footage from version 16'),(e['share'],e['follow'],'Chat made up for this video')]),open('plan.json','w'))
    for c in caps:print(c['t'][0],c['e'],' '.join(w for w,_ in c['w']))
