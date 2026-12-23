"""120 BPM desi-electro bed, built on the shot grid. music(DUR, cuts, drops) -> stereo float"""
import numpy as np,sys
sys.path.insert(0,'/tmp/tb/engine')
from scipy.signal import butter,sosfilt
SR=48000;rg=np.random.default_rng(3)
f_=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
def T(d):return np.arange(int(d*SR))/SR
def kick():t=T(.32);return np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*38))/SR)*np.exp(-t*9)+.25*np.exp(-t*900)
def dhol_lo():t=T(.35);return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(78+60*np.exp(-t*22))/SR)*np.exp(-t*8))
def dhol_hi():t=T(.14);return (np.sin(2*np.pi*np.cumsum(310+190*np.exp(-t*60))/SR)*.7+f_(rg.standard_normal(len(t)),'band',[1200,5200])*.6)*np.exp(-t*34)
def clap():
    t=T(.22);n=f_(rg.standard_normal(len(t)),'band',[900,5000]);e=sum(np.where(t>d,np.exp(-(t-d)*(60 if d<.02 else 22)),0) for d in(0,.011,.023));return n*e*.5
def hat(o=0):t=T(.2 if o else .05);return f_(rg.standard_normal(len(t)),'high',7500)*np.exp(-t*(18 if o else 90))*.35
def pluck(f,d=.32):
    t=T(d);x=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(7+3.2*k))/k**.9 for k in range(1,9));return x*np.minimum(1,t/.002)
def bass(f,d):t=T(d);x=np.tanh(2.2*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)));return x*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def music(DUR,drop,breaks):
    n=int(DUR*SR)+SR;L=np.zeros(n);R=np.zeros(n);bs=np.zeros(n);sc=np.ones(n)
    def put(x,t,g,p=0.,b=None):
        s=int(t*SR)
        if s<0 or s>=n:return
        x=x[:n-s];
        if b is not None:b[s:s+len(x)]+=x*g;return
        L[s:s+len(x)]+=x*g*(1-max(0,p));R[s:s+len(x)]+=x*g*(1+min(0,p))
    K,DL,DH,C,H,HO=kick(),dhol_lo(),dhol_hi(),clap(),hat(),hat(1);quiet=lambda t:any(a<=t<b for a,b in breaks)
    N=lambda m:440*2**((m-69)/12)
    # D bhairavi-ish riff (D Eb G A Bb C)
    riff=[62,None,69,None,70,69,67,None,63,None,67,69,None,67,63,62];roots=[38,38,34,36]
    b=0
    while b*.5<DUR:
        t=b*.5;on=t>=drop-1e-6 and not quiet(t);bar=b//4
        if on:
            put(K,t,.95);s=int(t*SR);e=min(n,s+int(.22*SR));sc[s:e]=np.minimum(sc[s:e],np.linspace(.25,1,e-s))
            if b%2:put(C,t,.55,.1)
            for k in range(4):put(H,t+k*.125,.5 if k%2==0 else .28,.3)
            put(HO,t+.25,.35,-.3)
            for dt,x,g in((.0,DL,.35),(.1875,DH,.34),(.3125,DH,.24),(.375,DL,.3)):put(x,t+dt,g,-.15 if x is DH else 0)
            rt=roots[(bar//1)%4]
            for dt in(.25,.375):put(bass(N(rt),.12),t+dt,.42,b=bs)
            put(bass(N(rt),.1),t+.125,.22,b=bs)
        for k in range(4):
            m=riff[(b*4+k)%16]
            if m and t>=drop-.6: 
                g=.17 if on else .2;put(pluck(N(m)),t+k*.125,g,.35 if k%2 else -.35);put(pluck(N(m+12),.2),t+k*.125+.1875,g*.35,-.5 if k%2 else .5)
        b+=1
    t=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*N(m)*t*(1+d))+.4*np.sign(np.sin(2*np.pi*N(m)*t*(1+d))) for m in(50,57,62) for d in(-.0015,.0018))/9;pad=f_(pad,'low',700)*.16
    L+=pad*sc+bs*sc;R+=pad*sc+bs*sc
    return np.stack([L,R],1)[:int(DUR*SR)]*.5
if __name__=='__main__':
    import soundfile as sf;x=music(10,.8,[]);print(abs(x).max());sf.write('/tmp/m.wav',x/abs(x).max()*.9,SR)
