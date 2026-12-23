"""SDF hand (left hand holding a phone from behind) -> hand.npz : v,f,nail,red. phone half size 1.31 x .13 x 2.70, viewer at -y"""
import numpy as np
from skimage.measure import marching_cubes
h=.034;lo=np.array([-2.7,-1.0,-6.4]);hi=np.array([2.5,2.9,1.0]);n=((hi-lo)/h).astype(int)+1
G=np.stack(np.meshgrid(*[lo[i]+h*np.arange(n[i],dtype=np.float32) for i in range(3)],indexing='ij'),-1).astype(np.float32)
def cone(a,b,ra,rb,sq=None):
    a,b=np.array(a,np.float32),np.array(b,np.float32);d=b-a;t=np.clip(((G-a)@d)/(d@d+1e-9),0,1);q=G-a-t[...,None]*d
    if sq is not None:
        ax,s=np.array(sq[0],np.float32),sq[1];ax/=np.linalg.norm(ax);q=q+(q@ax)[...,None]*ax*(1/s-1)
    return np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*t)
def su(a,b,k):m=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-m)+a*m-k*m*(1-m)
F=[]  # fingers: base, pip, dip, tip , radii
fing=[((-.25,.95,-.55),(1.12,.86,.12),(1.70,.36,.16),(1.50,-.20,.10),.33),((-.2,1.0,-1.15),(1.2,.92,-.60),(1.80,.38,-.62),(1.53,-.24,-.66),.345),((-.25,.98,-1.8),(1.12,.90,-1.36),(1.74,.37,-1.42),(1.50,-.22,-1.45),.325),((-.3,.9,-2.4),(.98,.80,-2.10),(1.60,.34,-2.18),(1.44,-.16,-2.20),.275)]
tips=[]
for a,b,c,d,r in fing:
    s=cone(a,b,r*1.12,r*1.03);s=su(s,cone(b,c,r*1.05,r*.95),.10);s=su(s,cone(c,d,r*.95,r*.80),.08);s=su(s,cone(b,b,r*1.06,r*1.06),.1)
    F.append(s);dv=np.array(d)-np.array(c);dv/=np.linalg.norm(dv);nn=np.array([1.,-.35,.02]);nn-=nn@dv*dv;nn/=np.linalg.norm(nn);tips.append((np.array(d),dv,nn,r*.80))
fs=F[0]
for s in F[1:]:fs=su(fs,s,.05)
palm=cone((-.45,.98,-.9),(-.55,1.0,-2.7),.62,.66,((0,1,0),.72));palm=su(palm,cone((.35,1.0,-1.0),(.1,1.0,-2.7),.55,.55,((0,1,0),.75)),.35)
heel=cone((-1.05,.75,-2.5),(-.75,1.0,-3.6),.66,.70);wr=cone((-.6,1.05,-3.4),(-.55,1.35,-6.8),.86,.98,((0,1,0),.74))
body=su(su(palm,heel,.45),wr,.55);body=su(body,fs,.22)
tb=[(-1.15,.72,-2.65),(-1.78,.36,-1.72),(-1.74,.02,-.86),(-1.36,-.30,-.28)];r=.40
th=cone(tb[0],tb[1],.62,.43);th=su(th,cone(tb[1],tb[2],.43,.375),.12);th=su(th,cone(tb[2],tb[3],.385,.31),.1)
body=su(body,th,.28)
d=np.array(tb[3])-np.array(tb[2]);d/=np.linalg.norm(d);nn=np.array([-.62,-.78,.1]);nn-=nn@d*d;nn/=np.linalg.norm(nn);tips.append((np.array(tb[3]),d,nn,.31))
# the phone presses into the hand
P=np.abs(G)-np.array([1.31,.13,2.70],np.float32);ph=np.linalg.norm(np.maximum(P,0),axis=-1)+np.minimum(P.max(-1),0)
body=np.maximum(body,-(ph-.004))
v,f,nm,_=marching_cubes(body,0,spacing=(h,)*3);v=v+lo;f=f[:,::-1]
nail=np.zeros(len(v),np.float32);red=np.zeros(len(v),np.float32)
for t,dv,nn,r in tips:
    c=t+nn*r*.92-dv*r*.10;s=np.cross(dv,nn);q=v-c;u=q@dv;w=q@s;o=q@nn;a=(np.abs(u)/(r*.86))**2.8+(np.abs(w)/(r*.70))**2.8
    m=np.clip((1.12-a)/.24,0,1)*(o>-r*.62)*(((v-t)@nn)>.12*r);nail=np.maximum(nail,m);red=np.maximum(red,np.exp(-((v-t)**2).sum(1)/(r*1.7)**2))
    ed=np.exp(-((a-1.1)/.16)**2)*(o>-r*.62)*(((v-t)@nn)>.1*r);v=v-nn*(ed*.022)[:,None]+nn*(m*.012)[:,None]
for a,b,c,d,r in fing:
    for k in(b,c):red=np.maximum(red,.7*np.exp(-((v-np.array(k))**2).sum(1)/(r*1.1)**2))
for k in tb[1:3]:red=np.maximum(red,.6*np.exp(-((v-np.array(k))**2).sum(1)/.4**2))
from scipy.sparse import coo_matrix
e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2);A=((A+A.T)>0).astype(np.float32).tocsr();dg=np.asarray(A.sum(1)).ravel()
for _ in range(4):v=.4*v+.6*(A@v)/dg[:,None];nail=(.4*nail+.6*(A@nail)/dg).astype(np.float32)
np.savez_compressed('hand.npz',v=v.astype(np.float32),f=f.astype(np.int32),nail=nail,red=red.astype(np.float32));print(len(v),len(f),v.min(0),v.max(0))
