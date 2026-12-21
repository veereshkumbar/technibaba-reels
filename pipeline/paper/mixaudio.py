import json,numpy as np,subprocess,soundfile as sf
SR=48000;import sys;W=sys.argv[1];T=json.load(open(f'{W}/timing.json'));DUR=T['DUR'];n=int(DUR*SR)
rng=np.random.default_rng(5)
def dec(p):
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(SR),'-ac','1','/tmp/_v.wav'],check=True);return sf.read('/tmp/_v.wav')[0]
voice=np.zeros(n)
for i,l in enumerate(T['LT']):
    a=dec(f'{W}/vo/l{i:02d}.mp3');s=int(l['s']*SR);voice[s:s+len(a)]+=a[:n-s]
def env(m,a,d):
    e=np.ones(m);k=int(a*SR);e[:k]=np.linspace(0,1,k);r=np.exp(-np.arange(m)/(d*SR));return e*r
def sfx(kind):
    t=np.arange(int(.5*SR))/SR
    if kind=='pop':
        f=500+700*np.exp(-t*30);y=np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(t),.002,.06);return y*.5
    if kind=='tick':
        m=int(.05*SR);return rng.standard_normal(m)*env(m,.001,.012)*.35
    if kind=='stamp':
        m=int(.35*SR);tt=np.arange(m)/SR;y=np.sin(2*np.pi*(110*np.exp(-tt*8)+45)*tt)*env(m,.002,.11)+rng.standard_normal(m)*env(m,.001,.02)*.4;return y*.8
    if kind=='whoosh':
        m=int(.45*SR);x=rng.standard_normal(m);k=np.ones(40)/40;y=np.convolve(x,k,'same')-np.convolve(x,np.ones(400)/400,'same')
        e=np.sin(np.linspace(0,np.pi,m))**2;return y*e*2.2
    return np.zeros(10)
fx=np.zeros(n)
for t,k in json.load(open(f'{W}/sfx.json')):
    y=sfx(k);s=int(t*SR);e=min(n,s+len(y));fx[s:e]+=y[:e-s]*0.55
# music bed: soft pad+pulse, C-Am-F-G
bed=np.zeros(n);tt=np.arange(n)/SR
ch=[[130.8,164.8,196],[110,130.8,164.8],[87.3,110,130.8],[98,123.5,146.8]]
for i,c in enumerate(ch*40):
    s=int(i*2.4*SR)
    if s>=n:break
    m=min(int(2.6*SR),n-s);x=np.arange(m)/SR
    pad=sum(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2*f*x) for f in c)/3
    bed[s:s+m]+=pad*np.minimum(1,x/.4)*np.minimum(1,(2.6-x)/.8)*.5
beat=np.zeros(n)
for b in np.arange(0,DUR,.6):
    s=int(b*SR);m=int(.12*SR);x=np.arange(m)/SR
    if s+m<n: beat[s:s+m]+=np.sin(2*np.pi*(60+40*np.exp(-x*40))*x)*np.exp(-x*25)*.6
bed=bed*.12+beat*.10
# duck under voice
vo_env=np.convolve(np.abs(voice),np.ones(int(.15*SR))/int(.15*SR),'same');duck=1-.6*np.minimum(1,vo_env*8)
bed*=duck;bed[:int(.3*SR)]*=np.linspace(0,1,int(.3*SR));bed[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))
mix=voice*1.0+fx*.8+bed
sf.write('/tmp/raw.wav',np.stack([mix,mix],1),SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',f'{W}/hf/assets/mix.wav'],check=True)
print('ok')
