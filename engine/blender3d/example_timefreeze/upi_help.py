def setup(name,dur,exp=.12):
    s=reset(name);C.f0=0;C.f1=round(dur*FPS)-1;s.frame_start=0;s.frame_end=C.f1;lib3d._F.clear();lib3d._G.clear();s.view_settings.exposure=exp;s.render.motion_blur_shutter=.6;return s
def glow(name,c,e):return mat(name,c,.5,emit=e)
def torus(R,r,mt,parent=None,n=96):
    return curve('tor',[(R*math.cos(TAU*k/n),0,R*math.sin(TAU*k/n)) for k in range(n)],r,True,parent,mt)
def shock(t0,loc,mt,R=9,d=.55,rot=(0,0,0),r=.012):
    o=torus(1,r,mt);o.location=loc;o.rotation_euler=rot;anim(o,scale=lambda t:0 if not t0<t<t0+d else R*eo(seg(t,t0,t0+d)));bake(o.data,'bevel_depth',lambda t:r*(1-seg(t,t0,t0+d))+.0005,1)
def kick(t,hits,a=.3,d=8):return sum(a*math.exp(-d*(t-h))*(t>h) for h in hits)
def shk(t,hits,a=.3,d=8):k=kick(t,hits,a,d);return V((k*math.sin(t*73),k*.3*math.sin(t*41),k*math.cos(t*67)))
def path(pts):
    """smooth camera path: [(t,(x,y,z)),...] monotone-ish catmull-rom in time"""
    T=[p[0] for p in pts];P=[V(p[1]) for p in pts]
    def f(t):
        if t<=T[0]:return P[0].copy()
        if t>=T[-1]:return P[-1].copy()
        i=max(k for k in range(len(T)) if T[k]<=t);h=T[i+1]-T[i];u=(t-T[i])/h
        m0=(P[i+1]-P[i-1])/(T[i+1]-T[i-1]) if i>0 else (P[1]-P[0])/h*.3
        m1=(P[i+2]-P[i])/(T[i+2]-T[i]) if i+2<len(P) else (P[-1]-P[-2])/h*.3
        d=P[i+1]-P[i]
        for q in range(3):
            if i>0 and d[q]*(P[i][q]-P[i-1][q])<=1e-6:m0[q]=0
            if i+2<len(P) and d[q]*(P[i+2][q]-P[i+1][q])<=1e-6:m1[q]=0
        return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m0+(-2*u**3+3*u*u)*P[i+1]+(u**3-u*u)*h*m1
    return f
def slam(L,t0,step=.03,dist=16,spin=.0,out=None):
    """letters fly from behind the camera and stop dead"""
    for o,p,i in L:
        a=t0+i*step
        def lo(t,p=p,a=a):
            k=1-seg(t,a,a+.16);b=.35*math.exp(-9*max(0,t-a-.16))*math.sin(34*max(0,t-a-.16));y=p[1]-dist*k*k+b
            if out and t>out:y-=60*ei(seg(t,out,out+.35))
            return (p[0]*(1+.25*k),y,p[2]+k*.6)
        anim(o,loc=lo,rot=lambda t,a=a,i=i:(spin*(1-eo(seg(t,a,a+.3))),0,0),scale=lambda t,a=a:0 if t<a else 1)
