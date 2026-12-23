import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d
pi=math.pi;TAU=2*pi;V=Vector
def setup(name,dur,exp=.12):
    s=reset(name);C.f0=0;C.f1=round(dur*FPS)-1;s.frame_start=0;s.frame_end=C.f1;lib3d._F.clear();lib3d._G.clear();s.view_settings.exposure=exp;s.render.motion_blur_shutter=.6;return s
def env(bg,top,strip,k=1.,bs=1.):
    """background colour for the camera, a studio of light strips for reflections"""
    w=bpy.context.scene.world;nt=w.node_tree;b=nt.nodes['Background'];b.name='refl';o=[n for n in nt.nodes if n.type=='OUTPUT_WORLD'][0];N=nt.nodes.new
    tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);wv=N('ShaderNodeTexWave');wv.bands_direction='X';wv.inputs['Scale'].default_value=.62;wv.inputs['Distortion'].default_value=1.2;nt.links.new(tc.outputs['Generated'],wv.inputs[0])
    r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.62;r.color_ramp.elements[0].color=(*lin(bg),1);r.color_ramp.elements[1].position=.80;r.color_ramp.elements[1].color=(*[c*2.2 for c in lin(strip)],1);nt.links.new(wv.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=k
    g=N('ShaderNodeValToRGB');g.color_ramp.elements[0].position=.38;g.color_ramp.elements[0].color=(*lin(bg),1);g.color_ramp.elements[1].position=.72;g.color_ramp.elements[1].color=(*lin(top),1);ma=N('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.5;ma.inputs[2].default_value=.5;nt.links.new(sp.outputs[2],ma.inputs[0]);nt.links.new(ma.outputs[0],g.inputs[0]);b2=N('ShaderNodeBackground');nt.links.new(g.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=bs
    lp=N('ShaderNodeLightPath');mx=N('ShaderNodeMixShader');nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(b2.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0])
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
def rupee(R=2.2,txt='₹20'):
    h=obj('rup');gold=mat('gold','#ffb52e',.20,1.);g2=mat('gold2','#ffcf5c',.28,1.)
    pf=[(0,-.17),(R*.86,-.17),(R*.88,-.27),(R*.97,-.27),(R,-.22),(R,.22),(R*.97,.27),(R*.88,.27),(R*.86,.17),(0,.17)]
    m=lathe('rc',pf,144,lambda a,z:(-.012*(1+math.cos(a*72)) if abs(z)<.23 else 0));o=obj('rc',m,h,gold);o.rotation_euler=(pi/2,0,0);m.set_sharp_from_angle(angle=math.radians(35))
    for s in(-1,1):
        q=obj('face',None,h);q.rotation_euler=(0,0,0 if s<0 else pi);L=text(txt,R*.72,g2,z=-R*.25,y=-.17,ext=.10,bev=.035,w='R',parent=q)
    return h
def digits(s,size,mt,**k):return text(s,size,mt,w='R',**k)

# ================================================================ S1 bullet time
def s1(D,fz=.42,w1=1.0,w2=2.2,c0=3.6,w3=4.2):
    setup('s1',D);env('#0a1240','#7a1d86','#ff9d4a',.8,1.3);R=random.Random(5)
    rate=lambda t:t if t<fz else fz+.022*(t-fz)
    out=D-.28;tau=lambda t:rate(t)+(2.4*ei(seg(t,out,D+.05)) if t>out else 0)
    c=rupee(2.3);anim(c,loc=lambda t:(0,mix(11,-1.2,cl(tau(t)/.45)) if tau(t)<.45 else -1.2-15*(tau(t)-.45)+7*eio(seg(t,c0-.1,c0+.35))*(t<=out)+7*(t>out)*(1-seg(t,out,D)),3.3),rot=lambda t:(.22+(tau(t)-fz)*2.6,.16,.38+(tau(t)-fz)*6.2))
    gl=mat('sh','#cfe6ff',.03,coat=1.,alpha=.25);nt=gl.node_tree;lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[3].default_value=.10;mp.inputs[4].default_value=.75;nt.links.new(lw.outputs['Facing'],mp.inputs[0]);nt.links.new(mp.outputs[0],bsdf(gl).inputs['Alpha']);bsdf(gl).inputs['Emission Color'].default_value=(*lin('#5fb4ff'),1);bsdf(gl).inputs['Emission Strength'].default_value=.12
    go=mat('gd','#ffbe45',.25,1.)
    for i in range(210):
        a=R.uniform(0,TAU);r=R.uniform(.6,8)*R.random()**.35;k=R.uniform(.12,.62)*(1.3-r/9);n=R.choice((3,4,5));an=sorted(R.uniform(0,TAU) for _ in range(n));m=mesh('sh',[(k*math.cos(q)*R.uniform(.5,1),d,k*math.sin(q)*R.uniform(.5,1)) for d in(-.02,.02) for q in an],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(j,j+n,(j+1)%n+n,(j+1)%n) for j in range(n)],False)
        o=obj('sh',m,None,go if i%9==0 else gl);v=V((math.cos(a)*r*1.5*(1 if r>2.6 else 2.6/r),-R.uniform(2,13) if r>2.6 else -R.uniform(0,3),math.sin(a)*r*1.5*(1 if r>2.6 else 2.6/r)));p0=V((math.cos(a)*r*.55,1.0,3.3+math.sin(a)*r*.55));w=[R.uniform(-9,9) for _ in range(3)]
        anim(o,loc=lambda t,p0=p0,v=v:tuple(p0+v*max(-.12,tau(t)-.14)),rot=lambda t,w=w:tuple(q*tau(t) for q in w),scale=lambda t:1 if tau(t)>.10 else .01)
    cr=mat('cr',CREAM,.22,coat=.7);rd=mat('rd','#ff3b3f',.22,coat=.7,emit=.25)
    slam(text('PAISA',1.9,cr,z=6.55,y=.8,ext=.3,bev=.06),w1,.035,out=c0-.12);slam(text('HILTA',1.55,cr,z=.35,y=-1.6,ext=.28,bev=.05),w2-.42,.03,out=c0-.09);slam(text('HI NAHI',1.32,rd,z=-1.1,y=-1.9,ext=.3,bev=.05),w2,.03,out=c0-.06)
    ye=mat('ye','#ffc21f',.2,coat=.8,emit=.3);tick=[c0+.10,c0+.62,c0+1.02,c0+1.36]
    for k,(n,t0) in enumerate(zip(('30','29','28','27'),tick)):
        t1=tick[k+1] if k<3 else 99
        for o,p,i in text(n,3.9,ye,z=2.0,y=-4.2,ext=.55,bev=.11):
            def sc(t,t0=t0,t1=t1,k=k):
                if t<t0 or t>=t1:return 0
                return (1+(1.6 if k==0 else .28)*math.exp(-(13 if k==0 else 11)*(t-t0)))*(1-ei(seg(t,out+.02,out+.2)))
            anim(o,loc=lambda t,p=p,i=i,t0=t0:(p[0],p[1],p[2]),rot=lambda t,t0=t0:(0,0,.10*math.sin((t-c0)*3)),scale=sc)
    rgm=glow('cring',MINT,6);cg=curve('cring',[(3.5*math.sin(TAU*u/120),0,3.5*math.cos(TAU*u/120)) for u in range(121)],.11,False,None,rgm);cg.location=(0,-3.6,3.4);bake(cg.data,'bevel_factor_end',lambda t:0 if t<c0 else eo(seg(t,c0,c0+.3))*(1-.62*seg(t,c0+.35,out)),1);anim(cg,scale=lambda t:0 if t<c0 else 1+2.5*ei(seg(t,out,out+.28)))
    for k in range(60):
        a=TAU*k/60;o=obj('tk',rbox('tk%d'%(k%5==0),.07 if k%5 else .13,.07,.28 if k%5 else .55,.02,1),None,cr);o.location=(4.0*math.sin(a),-3.6,3.4+4.0*math.cos(a));o.rotation_euler=(0,a,0);anim(o,scale=lambda t,k=k:0 if t<c0+.004*k else back(seg(t,c0+.004*k,c0+.004*k+.2),2)*(1-ei(seg(t,out,out+.2))))
    slam(text('SECOND',1.32,cr,z=-2.05,y=-4.0,ext=.28,bev=.05),w3,.03,out=out-.02)
    hits=[.14,fz,w1+.16,w2-.25,w2+.2,c0+.12,c0+.62,c0+1.02,c0+1.36,w3+.2];gm=glow('g','#ffd9a0',9);shock(.13,(0,1,3.3),gm,11);shock(fz,(0,-1,3.3),glow('g2',MINT,7),7,.7)
    for k in range(60):
        a=R.uniform(0,TAU);r=R.uniform(3,10);o=obj('st',rbox('st',.03,R.uniform(1,4),.03,.01,1),None,gm);anim(o,loc=lambda t,a=a,r=r,y0=R.uniform(5,40):(r*math.cos(a),y0-95*min(tau(t),fz*1.02),3.3+r*math.sin(a)),scale=lambda t:1-seg(t,fz-.05,fz+.15))
    area((-6,-7,9),(0,0,3),1500,4,'#ffe2bd');area((7,3,3),(0,-1,3),lambda t:1900,3,'#ff5a3c');area((-7,5,2),(0,-1,3),1500,3,'#3d7bff');area((0,8,9),(0,-1,3),1700,5,'#ffb36b')
    ang=lambda t:mix(-.25,0,eio(seg(t,0,fz)))+(-TAU)*eio(seg(t,fz,w2-.35)) if t<w2-.35 else -TAU+.10*math.sin((t-w2)*1.1)
    rad=lambda t:mix(12.5,9.6,eio(seg(t,fz,fz+.4)))+4.9*eio(seg(t,w1+.1,w2-.3))+1.6*eio(seg(t,c0-.1,c0+.4))
    camera(lambda t:tuple(V((math.sin(ang(t))*rad(t),-1-math.cos(ang(t))*rad(t),3.2+1.5*math.sin(ang(t)*.5)))+shk(t,hits,.28)),lambda t:(0,-.9,mix(3.3,3.0,seg(t,w1,w2))-.5*eio(seg(t,c0-.1,c0+.4))),36,roll=lambda t:.32*math.sin(ang(t))*.8+.02*math.sin(t*2))

# ================================================================ S2 QR city dive
def s2(D):
    setup('s2',D);env('#0c1030','#5b2bd6','#7fd4ff',.9);R=random.Random(11);n=25;g=[[R.random()<.52 for _ in range(n)] for _ in range(n)]
    def fin(a,b):
        for i in range(-1,8):
            for j in range(-1,8):
                if 0<=a+i<n and 0<=b+j<n:g[a+i][b+j]=(0<=i<=6 and 0<=j<=6) and (i in(0,6) or j in(0,6) or (2<=i<=4 and 2<=j<=4))
    fin(0,0);fin(0,18);fin(18,18)
    for j in range(0,n):g[12][j]=False
    S=1.6;tw=[mat('tw','#eef1ff',.22,coat=.6),mat('tm','#c9ceff',.25,.3,coat=.6)];base=rbox('t',S*.96,S*.96,1,.07,2);base.materials.append(tw[0]);wn=glow('win','#ffc65c',5);wm=glow('win2',MINT,4)
    sweep=lambda t:mix(-24,24,seg(t,.05,.95))
    for i in range(n):
        for j in range(n):
            if not g[i][j]:continue
            f=(i<7 and(j<7 or j>17)) or(i>17 and j>17);hh=2.2 if f else R.choice((1.6,2.6,3.6,5.0,6.4));o=obj('t',base);x,y=(i-12)*S,(j-12)*S;gr=lambda t,y=y,hh=hh:mix(.25,hh,back(seg(t,.62+.004*abs(y),1.0+.004*abs(y)),1.6))
            anim(o,loc=lambda t,x=x,y=y,gr=gr:(x,y,gr(t)/2),scale=lambda t,gr=gr:(1,1,gr(t)))
            if abs(i-12)<=2 and not f:
                for q in range(int(hh/.7)):
                    w=obj('w',rbox('w',.06,R.uniform(.3,1.0),.12,.02,1),None,wn if R.random()<.7 else wm);sd=-1 if i>12 else 1;w.location=(x+sd*S*.49,y,.5+q*.7);anim(w,scale=lambda t:0 if t<1 else 1)
    fl=obj('fl',mesh('fl',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],False),None,mat('flm','#0d0f33',.18,.4,coat=.4))
    lm=glow('laser','#ff2d3d',16);l=obj('la',rbox('la',46,.16,.10,.03,1),None,lm);anim(l,loc=lambda t:(0,sweep(t),2.5),scale=lambda t:1 if t<1 else 0)
    pl=bpy.data.lights.new('p','AREA');pl.shape='RECTANGLE';pl.size=44;pl.size_y=1;pl.color=lin('#ff2d3d');po=obj('p',pl);anim(po,loc=lambda t:(0,sweep(t),4.2));bake(pl,'energy',lambda t:2600*(t<1),1)
    gz=glow('gate',MINT,5)
    for k in range(9):
        y=-14+k*4.2;q=curve('gt',[(-.82,y,0),(-.82,y,2.3),(.82,y,2.3),(.82,y,0)],.05,False,None,gz if k%2 else glow('gate2','#ff7ab8',5));anim(q,scale=lambda t:1 if t>.9 else 0)
    cy=lambda t:mix(-16,26,ei(seg(t,1.0,D))*.25+seg(t,1.0,D)*.75);c=coin(2.6);anim(c,loc=lambda t:(.18*math.sin(t*6),cy(t),1.05+.14*math.sin(t*9)),rot=lambda t:(0,.5*math.sin(t*6),0 if t<1 else (t-1)*7),scale=lambda t:1 if t>.95 else 0)
    tr=glow('tr','#7dffd8',7);R2=random.Random(2)
    for k in range(26):
        o=obj('tr',rbox('tr',.012,R2.uniform(1,3),.012,.004,1),None,tr);anim(o,loc=lambda t,dx=R2.uniform(-.55,.55),dz=R2.uniform(-.5,.5),dy=R2.uniform(1,5):(dx+.18*math.sin(t*6),cy(t)-dy,1.05+dz),scale=lambda t:1 if t>1.05 else 0)
    area((-14,-18,26),(0,0,0),lambda t:mix(9000,2200,seg(t,.8,1.2)),14,'#dfe6ff');area((18,20,20),(0,0,0),5200,12,'#a47bff');area((0,34,8),(0,0,1),3600,8,'#ff8fc4')
    cp=path([(0,(-5,-4,50)),(.65,(2,-3,42)),(1.0,(0,-24,9)),(1.22,(0,-21.5,1.7)),(D,(0,23,1.35))]);lk=path([(0,(0,0,0)),(.65,(0,0,0)),(1.0,(0,-8,.5)),(1.22,(0,-10,1.1)),(D,(0,36,1.7))])
    def cam(t):
        k=eio(seg(t,1.22,1.6));return cp(t).lerp(V((.35*math.sin(t*3),cy(t)-mix(6.5,3.6,seg(t,1.4,D)),1.35+.3*math.sin(t*4))),k)
    def lka(t):k=eio(seg(t,1.22,1.6));return lk(t).lerp(V((0,cy(t)+4,1.2)),k)
    camera(lambda t:tuple(cam(t)+shk(t,[1.2],.12,5)),lambda t:tuple(lka(t)),lambda t:mix(38,21,eio(seg(t,.7,1.2))),roll=lambda t:mix(.55,0,eio(seg(t,0,1.1)))+.28*math.sin((t-1.2)*3.6)*seg(t,1.2,1.5))

# ================================================================ S3 PIN vault
def s3(D,lk=1.0):
    setup('s3',D);env('#140a08','#5c1f0c','#ffb070',1.);R=random.Random(3);st=mat('steel','#9aa3b5',.24,1.);dk=mat('dst','#3a4052',.3,1.);br=mat('brs','#f0a93c',.22,1.);gm=glow('gm',MINT,6);rg=glow('rg','#ff4a3a',6)
    root=obj('root')
    def gear(R0,R1,n,th,mt,y):
        v=[];m=n*4
        for d in(-th/2,th/2):
            for q in range(m):r=R1 if q%4 in(1,2) else R1-.28;a=TAU*q/m;v.append((r*math.cos(a),d,r*math.sin(a)))
        for d in(-th/2,th/2):
            for q in range(m):a=TAU*q/m;v.append((R0*math.cos(a),d,R0*math.sin(a)))
        f=[]
        for q in range(m):
            w=(q+1)%m;f+=[(q,w,m+w,m+q),(q,2*m+q,2*m+w,w),(m+q,m+w,3*m+w,3*m+q),(2*m+q,3*m+q,3*m+w,2*m+w)]
        me=mesh('gear',v,f,False);o=bpy.data.objects.new('tmp',me);bpy.context.scene.collection.objects.link(o);b=o.modifiers.new('b','BEVEL');b.width=.035;b.segments=2;b.limit_method='ANGLE';mm=bake_mods(o);bpy.data.objects.remove(o);g=obj('gear',mm,root,mt);g.location=(0,y,0);return g
    op=lambda t:ei(seg(t,D-.62,D-.1))
    for k,(a,b,n,mt,s,y) in enumerate(((3.9,4.9,44,dk,.35,.5),(3.05,3.85,32,st,-.8,.2),(2.2,3.0,24,br,1.3,-.1),(1.45,2.15,18,st,-2.0,-.35))):
        g=gear(a,b,n,.55,mt,y);anim(g,rot=lambda t,s=s:(0,s*3.0*(1-eo(seg(t,0,lk+.12)))+s*2.4*op(t)*2,0),loc=lambda t,y=y,k=k:(0,y+op(t)*(3-k)*1.4,0))
    for k in range(12):
        a=TAU*k/12;o=obj('bolt',rbox('bo',1.5,.42,.42,.08,2),root,br);t1=lk-.36+.03*k;anim(o,loc=lambda t,a=a,t1=t1:((lambda r:(r*math.cos(a),-.45,r*math.sin(a)))(mix(6.6,4.55,ei(seg(t,t1,t1+.12)))+2.4*op(t))),rot=lambda t,a=a:(0,-a,0))
    pf=[(0,-.5),(1.2,-.5),(1.36,-.36),(1.36,.4),(0,.4)];co=obj('core',lathe('co',pf,72),root,mat('blk','#0b0d16',.15,.6,coat=1));co.rotation_euler=(pi/2,0,0);co.location=(0,-.45,0)
    anim(co,loc=lambda t:(0,-.45-op(t)*1.,0),scale=lambda t:1-op(t))
    sp=lathe('b',[(math.sin(pi*k/10),-math.cos(pi*k/10)) for k in range(11)],20)
    for k in range(4):
        for j,m in enumerate((rg,gm)):
            o=obj('dot',sp.copy(),root,m);tt=.12+.17*k;anim(o,loc=lambda t,k=k:((k-1.5)*.55,-1.05-op(t),0),scale=lambda t,tt=tt,j=j:0 if(t<tt or (t>=lk)!=(j==1)) else .235*back(seg(t,tt,tt+.14),3)*(1-op(t)))
    torus(5.35,.09,gm,root).location=(0,.2,0);wl=mat('wall','#5a3a30',.4,.8);n=128
    v=[(r*math.cos(TAU*q/n),y,r*math.sin(TAU*q/n)) for r,y in((5.2,.9),(5.5,-.2),(5.9,-.4),(26,-.4)) for q in range(n)];obj('wal',mesh('wal',v,[(k*n+q,k*n+(q+1)%n,(k+1)*n+(q+1)%n,(k+1)*n+q) for k in range(3) for q in range(n)]),root,wl)
    for q in range(18):a=TAU*q/18;o=obj('riv',sp,root);o.location=(6.4*math.cos(a),-.45,6.4*math.sin(a));o.scale=(.17,)*3;o.data=sp
    sp.materials.append(st) if not sp.materials else None
    cr=mat('cr',CREAM,.2,coat=.7);slam(text('PIN LOCK',1.42,cr,z=-3.75,y=-1.5,ext=.26,bev=.05),lk,.022,out=D-.4)
    sparks(120,lk+.02,(0,-1,0),glow('sp','#ffd27a',12),4,(5,16),.9,8,.045);shock(lk+.02,(0,-1.2,0),gm,10)
    bl=glow('beam','#b8ffe9',10);bb=obj('beam',lathe('bm',[(0,0),(1,0)],48),None,bl);bb.rotation_euler=(pi/2,0,0);anim(bb,loc=lambda t:(0,1.2,0),scale=lambda t:5*op(t))
    c=coin(3.4);anim(c,loc=lambda t:(0,mix(4,-17,ei(seg(t,D-.55,D+.02))),.0),rot=lambda t:(0,0,t*14),scale=lambda t:1 if t>D-.55 else 0)
    area((-6,-8,7),(0,0,0),1500,4,'#ffe0c0');area((7,-5,-3),(0,0,0),1200,3,'#ff6a3a');area((0,-7,9),(0,0,1),900,4,'#7fffe0');ll=area((0,-3,0),(0,1,0),lambda t:900*kick(t,[lk],1,5),3,MINT)
    camera(lambda t:tuple(path([(0,(-4.8,-4.2,-4.6)),(.45,(-3.2,-6.5,-1.2)),(lk,(.6,-13.6,.2)),(D-.5,(.0,-15.6,-.1)),(D,(0,-12.5,0))])(t)+shk(t,[lk],.45,7)),lambda t:tuple(path([(0,(2.5,0,2.6)),(.45,(.8,0,.6)),(lk,(0,0,-.2)),(D,(0,0,-.2))])(t)),lambda t:mix(26,38,eio(seg(t,0,lk))),roll=lambda t:mix(-1.1,0,eio(seg(t,0,lk)))+.9*ei(seg(t,D-.5,D)))

def plasma():
    m=glow('core','#ffb347',5);nt=m.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=.9;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=1.6;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs['Vector']);n.name='pn';bake(nt,'nodes["pn"].inputs[1].default_value',lambda t:t*1.6,1)
    r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[0].color=(*lin('#c4200a'),1);e[1].position=.62;e[1].color=(1,.86,.55,1);k=e.new(.5);k.color=(*lin('#ff8a12'),1);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],bsdf(m).inputs['Emission Color']);nt.links.new(r.outputs[0],bsdf(m).inputs['Base Color']);bsdf(m).inputs['Emission Strength'].default_value=2.6;return m
# ================================================================ S4 warp tunnel -> NPCI hub
def s4(D,ex=1.55,wd=2.0,w2=2.9):
    setup('s4',D);env('#050616','#0b1c55','#7fc8ff',.7);R=random.Random(9);cm=[glow('c1','#35d6ff',7),glow('c2','#ff3f9e',7),glow('c3',MINT,7),glow('c4','#ffb03a',7)]
    L0=-120
    for k in range(46):
        y=L0+k*2.6;a=k*.12;o=curve('hx',[(4.2*math.cos(TAU*q/6+a),0,4.2*math.sin(TAU*q/6+a)) for q in range(6)],.075,True,None,cm[k//4%3]);o.location=(0,y,0);anim(o,rot=lambda t,k=k:(0,t*(1 if k%2 else -1)*.8,0))
    pn=mat('pn','#141a3f',.18,.8,coat=.6);pb=rbox('pb',1.7,2.3,.12,.04,2);pb.materials.append(pn)
    for k in range(46):
        for q in range(6):
            if R.random()<.55:
                a=TAU*(q+.5)/6+k*.12;o=obj('pn',pb);o.location=(4.3*math.cos(a),L0+k*2.6+1.3,4.3*math.sin(a));o.rotation_euler=(0,-a+pi/2,0)
    for k in range(230):
        a=R.uniform(0,TAU);r=R.uniform(1.7,3.8);o=obj('st',rbox('st',.03,R.uniform(2,9),.03,.01,1),None,R.choice(cm));o.location=(r*math.cos(a),R.uniform(L0,0),r*math.sin(a))
    cy=lambda t:mix(L0+10,-2,.35*seg(t,0,ex)+.65*ei(seg(t,0,ex))) if t<ex else mix(-2,13,eo(seg(t,ex,ex+.6)))
    c=coin(3.);anim(c,loc=lambda t:(.7*math.sin(t*5)*(1-seg(t,ex-.2,ex)),cy(t)+5.5,.5*math.cos(t*4)*(1-seg(t,ex-.2,ex))-.2+6.6*eio(seg(t,ex+.05,ex+.6))),rot=lambda t:(0,0,t*9 if t<ex+.6 else (ex+.6)*9+(t-ex-.6)*1.2),scale=lambda t:1+.9*seg(t,ex,ex+.6))
    H=V((0,26,0));hub=obj('hub');hub.location=H;hub.scale=(1.3,)*3;core=obj('core',lathe('sp',[(2.1*math.sin(pi*k/24),-2.1*math.cos(pi*k/24)) for k in range(25)],48),hub,plasma());go=mat('hg','#ffb648',.2,1.);sv=mat('hs','#b9c4e8',.18,1.)
    anim(core,scale=lambda t:1+.06*math.sin(t*12.5)+.35*kick(t,[wd+.1],1,6))
    for k,(rr,w,mt) in enumerate(((3.2,(1.3,.4,.2),go),(4.1,(-.5,1.1,.7),sv),(5.1,(.7,-.6,1.2),go),(6.2,(-.3,.5,-.9),sv))):
        h=obj('rg',None,hub);n=96;hw=.32;v=[(r*math.cos(TAU*q/n),y,r*math.sin(TAU*q/n)) for r,y in((rr,-hw),(rr+.16,-hw),(rr+.16,hw),(rr,hw)) for q in range(n)];obj('r',mesh('r',v,[(p*n+q,p*n+(q+1)%n,((p+1)%4)*n+(q+1)%n,((p+1)%4)*n+q) for p in range(4) for q in range(n)],False),h,mt)
        for q in range(16):a=TAU*q/16;b=obj('l',rbox('l%d'%k,.12,.5,.35,.03,1),h,cm[k]);b.location=((rr+.2)*math.cos(a),0,(rr+.2)*math.sin(a));b.rotation_euler=(0,-a,0)
        anim(h,rot=lambda t,w=w:tuple(q*t*1.5+q for q in w))
    for k in range(64):
        a=R.uniform(0,TAU);e=R.uniform(-1.2,1.2);d=V((math.cos(a)*math.cos(e),.75*abs(math.sin(a))*math.cos(e)+.05,math.sin(e)));p0=d*60;s=V((R.uniform(-9,9),R.uniform(-9,9),R.uniform(-9,9)));pts=[tuple(H+p0*(1-u)**1.6+s*math.sin(pi*u)*.9+d*2) for u in [q/22 for q in range(23)]]
        o=curve('ln',pts,.035,False,None,cm[k%4]);ph=R.random();sp=R.uniform(.7,1.4);bake(o.data,'bevel_factor_start',lambda t,ph=ph,sp=sp:max(0,((t*sp+ph)%1)*1.25-.25),1);bake(o.data,'bevel_factor_end',lambda t,ph=ph,sp=sp:min(1,((t*sp+ph)%1)*1.25),1)
    cr=mat('cr',CREAM,.2,coat=.7);ye=mat('ye',YEL,.2,coat=.7)
    slam([(o,p,i) for o,p,i in text('NPCI',3.5,cr,z=-7.6,y=17,ext=.5,bev=.09)],wd,.05,22);slam(text('TRAFFIC CONTROL',1.0,ye,z=-9.6,y=16.5,ext=.2,bev=.04),w2,.018,22)
    shock(ex,(0,1,0),cm[0],16,.6);shock(wd+.12,(0,18,-5),cm[3],15,.6);R3=random.Random(4);sm=glow('star','#cfe0ff',4);sb=rbox('star',.12,.12,.12,.04,1);sb.materials.append(sm)
    for k in range(220):o=obj('s',sb);o.location=(R3.uniform(-60,60),R3.uniform(45,95),R3.uniform(-60,60))
    area((-9,8,10),(0,20,-4),2600,5,'#ffe9cf');area((10,12,-4),(0,22,-4),2000,4,'#ff5fae');pl=bpy.data.lights.new('p','POINT');pl.color=lin('#ffd08a');pl.energy=5000;pl.shadow_soft_size=2;po=obj('p',pl,hub);po.location=(0,-3.5,0)
    tl=bpy.data.lights.new('t','POINT');tl.color=lin('#9fdcff');tl.energy=420;tl.shadow_soft_size=1;to=obj('t',tl);anim(to,loc=lambda t:(0,cy(t)+2.5,1.8))
    camera(lambda t:tuple(V((.6*math.sin(t*3.2)*(1-seg(t,ex-.2,ex+.1)),(cy(t)-1 if t<ex else mix(-3,-1.5,eo(seg(t,ex,ex+.5))))+2.5*eio(seg(t,ex+.8,D))*0-0*(t),.4*math.cos(t*2.6)*(1-seg(t,ex-.2,ex+.1))+mix(0,-1.6,eio(seg(t,ex,D)))))+V((mix(0,6,eio(seg(t,ex,D)))-3*seg(t,ex,ex+.4),0,0))+shk(t,[ex,wd+.16,w2+.1],.3,7)),lambda t:tuple(V((0,cy(t)+12,0)).lerp(H+V((0,0,-1.8)),eio(seg(t,ex-.15,ex+.25)))),lambda t:mix(19,30,eio(seg(t,ex-.1,ex+.4))),roll=lambda t:2.4*ei(seg(t,0,ex))-2.4*(t>=ex)+.16*math.exp(-2*max(0,t-ex))*(t>ex))

# ================================================================ S5 two banks
def bank(x,mt,ac,lab,sign,sm):
    h=obj('bank');h.location=(x,0,0);st=mat('mar'+lab,'#f3ead9',.35,coat=.3)
    for k in range(3):o=obj('stp',rbox('stp%d'%k,8.6-k*.7,5-k*.5,.4,.05,2),h,st);o.location=(0,0,.2+k*.4)
    fl=lambda a,z:-.03*(1+math.cos(a*14));cm=lathe('col',[(0,0),(.62,0),(.62,.22),(.46,.3),(.42,4.3),(.6,4.45),(.6,4.7),(0,4.7)],84,lambda a,z:fl(a,z) if .3<z<4.3 else 0);cm.materials.append(st)
    for k in range(4):o=obj('col',cm,h);o.location=((k-1.5)*2.05,-1.3,1.2)
    o=obj('bk',rbox('bk',6.6,1.6,4.8,.05,2),h,mt);o.location=(0,.8,3.6);o=obj('ent',rbox('ent',8.0,3.8,.9,.06,2),h,st);o.location=(0,-.3,6.3)
    v=[(s*4.2,y,6.75) for y in(-2.3,1.5) for s in(-1,1)]+[(0,y,8.9) for y in(-2.3,1.5)];obj('ped',mesh('ped',v,[(0,1,4),(3,2,5),(0,4,5,2),(1,3,5,4),(0,2,3,1)],False),h,mt)
    text(lab,.78,ac,z=6.04,y=-2.24,ext=.07,bev=.02,parent=h);return h
def counter(x,z,old,new,tc,mt,mb,parent=None,y=-3.2):
    """split-flap style number"""
    pn=obj('pn',rbox('pnl',6.9,.5,2.9,.12,3,.4),None,mb);pn.location=(x,y+.45,z+.95);L1=digits(old,2.45,mt,x=x,z=z,y=y,ext=.16,bev=.04);L2=digits(new,2.45,mt,x=x,z=z,y=y,ext=.16,bev=.04)
    for L,isnew in((L1,0),(L2,1)):
        for o,p,i in L:
            a=tc+i*.05
            if isnew:anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]+1.5*(1-back(seg(t,a,a+.2),2.4))),scale=lambda t,a=a:(1,1,max(.001,seg(t,a,a+.1))))
            else:anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]-.9*seg(t,a-.06,a)),scale=lambda t,a=a:(1,1,1-seg(t,a-.06,a)))
def s5(D,c1=1.45,wh=2.45,c2=4.0):
    setup('s5',D);env('#160a24','#3a1466','#ffd0a0',.9);cr=mat('cr',CREAM,.2,coat=.7);X=17;rm=mat('rm','#c92a35',.3,coat=.5);gmm=mat('gmm','#129a68',.3,coat=.5);blk=mat('blk','#0c0d1a',.15,.5,coat=1)
    fl=obj('fl',mesh('fl',[(-90,-60,0),(90,-60,0),(90,60,0),(-90,60,0)],[(0,1,2,3)],False),None,mat('flm','#1a1030',.12,.5,coat=.6))
    bank(-X,rm,mat('ac1','#ffd34d',.2,1.),'TUMHARA BANK','-',0);bank(X,gmm,mat('ac2','#ffd34d',.2,1.),'DUKAAN KA BANK','+',0)
    counter(-X,10.0,'₹1000','₹980',c1+.12,cr,blk);counter(X,10.0,'₹500','₹520',c2+.12,cr,blk)
    rg=mat('rg','#ff2f3a',.2,coat=.7,emit=.8);gg=mat('gg','#2ff09a',.2,coat=.7,emit=.6)
    for x,s,m,t0,y in((-X,'-20',rg,c1,-5.2),(X,'+20',gg,c2,-5.2)):
        for o,p,i in digits(s,3.5,m,x=x,z=2.3,y=y,ext=.4,bev=.08):
            a=t0-.2+i*.04
            if m is rg:anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]+15*(1-seg(t,a,a+.2)**2)+.5*abs(math.sin((t-a-.2)*11))*math.exp(-6*max(0,t-a-.2))*(t>a+.2)),scale=lambda t,a=a:0 if t<a else 1)
            else:anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]-9*(1-back(seg(t,a,a+.35),2.6))),rot=lambda t,a=a:(0,0,(1-eo(seg(t,a,a+.5)))*6),scale=lambda t,a=a:0 if t<a else 1)
        sparks(90,t0+.05,(x,y,2.4),glow('s'+s,'#ffb0a0' if s[0]=='-' else '#9affd0',10),7,(5,15),1.1,11,.06);shock(t0+.04,(x,y+.6,.1),glow('k'+s,'#ff5a4a' if s[0]=='-' else MINT,8),13,.6,(pi/2,0,0),.012)
    c=coin(3.2);anim(c,loc=lambda t:tuple(path([(0,(-X-9,-9,14)),(.7,(-X+3.6,-5,7.6)),(wh-.15,(-X+3.8,-5,7.8)),(wh+.32,(X-3.8,-5,7.8)),(D,(X-3.7,-5,7.6))])(t)),rot=lambda t:(0,0,t*4+10*eio(seg(t,wh-.1,wh+.4))))
    beam=glow('bmr','#ffe0b0',1.0)
    for x,cc in((-X,'#ff4a3a'),(X,'#37ffb0')):
        area((x-7,-10,3),(x,-2,5),2600,4,'#ffe6c8');area((x+8,-4,2),(x,-2,5),2400,3,cc);area((x,7,14),(x,0,6),3800,6,cc);area((x,-9,16),(x,-3,9),1300,4,'#ffffff')
    R=random.Random(6);bl=[glow('w1','#ffb95c',3),glow('w2','#7f8cff',3)]
    for k in range(70):
        x=R.uniform(-60,60);hh=R.uniform(6,26);o=obj('bd',rbox('bd',R.uniform(3,6),3,hh,.05,1),None,blk);o.location=(x,R.uniform(16,36),hh/2)
        for q in range(4):w=obj('w',rbox('w',.35,.1,.5,.02,1),None,R.choice(bl));w.location=(x+R.uniform(-1.4,1.4),o.location.y-1.55,R.uniform(1,hh-1))
    cp=path([(0,(-X-7,-11,.8)),(c1-.15,(-X-2.2,-18.5,3.2)),(wh-.22,(-X+1.0,-21,6)),(wh+.3,(X-2.4,-20.5,4.6)),(c2,(X-.8,-19.5,3.2)),(D,(X+2.6,-22,7.2))]);lk=path([(0,(-X,-2,10)),(c1-.15,(-X,-2,6.6)),(wh-.22,(-X,-2,6.5)),(wh+.3,(X,-2,6.6)),(D,(X,-2,6.5))])
    camera(lambda t:tuple(cp(t)+shk(t,[c1+.02,c2+.05],.34,8)),lambda t:tuple(lk(t)),lambda t:mix(25,35,eio(seg(t,0,c1))),roll=lambda t:mix(-.22,.03,eio(seg(t,0,c1)))+.35*math.sin(pi*seg(t,wh-.25,wh+.35)))

# ================================================================ S6 bahi-khata
def s6(D,n1=1.55,st=2.75):
    setup('s6',D,.05);env('#1a0d06','#4a230c','#ffcf94',.6);wd=mat('wood','#5a2f18',.35,coat=.3);nt=wd.node_tree;b=bsdf(wd);tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.4,4,1);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Detail'].default_value=8;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(*lin('#3a1c0d'),1);rp.color_ramp.elements[1].color=(*lin('#8a4c26'),1);rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[1].position=.65;nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],nz.inputs['Vector']);nt.links.new(nz.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    obj('tb',rbox('tb',60,60,.6,.1,1),None,wd).location=(0,0,-.3);red=mat('cloth','#b3121d',.8);W,H=5.0,7.4
    o=obj('cv',rbox('cv',W*2+.8,H+.7,.18,.08,3),None,red);o.location=(0,0,.09);gd=mat('zr','#ffc14a',.25,1.)
    for s in(-1,1):o=obj('zr',rbox('zr',.07,H+.7,.02,.01,1),None,gd);o.location=(s*(W+.22),0,.19)
    def page(tex,emit=0):
        m=bpy.data.materials.new('pg');m.use_nodes=True;n=m.node_tree;i=n.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{HERE}/ui/{tex}.png',check_existing=True);bs=n.nodes['Principled BSDF'];n.links.new(i.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.75;return m
    def sheet(side,mt,z0,cu=.45):
        N=14;v=[];uvs=[]
        for a in range(N+1):
            u=a/N;x=side*W*u;zz=z0+cu*math.sin(pi*min(1,u*1.15))*(1-u*.4)
            for y in(-H/2,H/2):v.append((x,y,zz));uvs.append((u if side>0 else 1-u,0 if y<0 else 1))
        f=[(2*a,2*a+2,2*a+3,2*a+1) if side>0 else (2*a,2*a+1,2*a+3,2*a+2) for a in range(N)];m=mesh('sh',v,f);ul=m.uv_layers.new()
        for l in m.loops:ul.data[l.index].uv=uvs[l.vertex_index]
        return obj('sh',m,None,mt)
    pL,pR,pX=page('kL'),page('kR'),page('kX')
    for k in range(6):sheet(-1,pX if k<5 else pL,.2+k*.05);sheet(1,pX if k<5 else pR,.2+k*.05)
    ink=mat('ink','#d11220',.35,coat=.6,emit=.5);inkg=mat('inkg','#0c9a5b',.35,coat=.6,emit=.5)
    for x,s,m,a in((-2.55,'-20',ink,n1),(2.55,'+20',inkg,n1+.42)):
        for o,p,i in digits(s,2.05,m,x=x,z=0,y=0,ext=.14,bev=.04):
            aa=a+i*.05;anim(o,loc=lambda t,p=p,aa=aa:(p[0],-2.35,.95+9*(1-seg(t,aa,aa+.16)**1.5)),rot=lambda t:(-pi/2*.86,0,0),scale=lambda t,aa=aa:0 if t<aa else 1-ei(seg(t,st-.1,st+.15)))
        shock(a+.16,(x,-1.5,.95),glow('ks'+s,'#ff8a5a' if s[0]=='-' else MINT,5),3.6,.45,(pi/2,0,0),.014)
    # coin under a glass dome : did not move
    dg=mat('dome','#e8f6ff',.03,coat=1,alpha=.2);n=dg.node_tree;lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;pw=n.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.2;n.links.new(lw.outputs['Facing'],pw.inputs[0]);n.links.new(pw.outputs[0],bsdf(dg).inputs['Alpha'])
    dm=obj('dm');dm.location=(1.2,6.9,0);obj('d',lathe('d',[(1.75,.25),(1.75,2.4)]+[(1.75*math.cos(a),2.4+1.75*math.sin(a)) for a in [pi/2*q/12 for q in range(1,13)]],72),dm,dg);obj('db',lathe('db',[(0,.3),(1.9,.3),(2.05,.18),(2.05,0),(0,0)],72),dm,gd);r=rupee(1.15);r.parent=dm;anim(r,loc=lambda t:(0,0,1.75),rot=lambda t:(0,0,.5*math.sin(t*1.7)-.1))
    # page storm
    R=random.Random(12)
    for k in range(70):
        t0=st+k*.022;N=8;v=[(W*(q/N),y,.35*math.sin(pi*q/N)*(1 if k%2 else -1)*.6) for q in range(N+1) for y in(-H/2,H/2)];m=mesh('fp',v,[(2*q,2*q+2,2*q+3,2*q+1) for q in range(N)]);ul=m.uv_layers.new()
        for l in m.loops:ul.data[l.index].uv=(l.vertex_index//2/N,l.vertex_index%2)
        o=obj('fp',m,None,pX);fly=k%3!=0;d=((R.uniform(5,14))*R.choice((-1,1)),R.uniform(-1,9),R.uniform(3,13));w=(R.uniform(-5,5),R.uniform(-5,5),R.uniform(-4,4))
        if fly:anim(o,loc=lambda t,t0=t0,d=d:tuple(d[j]*max(0,t-t0)*1.2+(0,0,.6)[j] for j in range(3)),rot=lambda t,t0=t0,w=w:(w[0]*max(0,t-t0),-pi*.5*eio(seg(t,t0,t0+.2))+w[1]*max(0,t-t0-.1),w[2]*max(0,t-t0)),scale=lambda t,t0=t0:0 if t<t0 else 1)
        else:anim(o,loc=lambda t,k=k:(0,0,.55+.002*k),rot=lambda t,t0=t0:(0,-pi*eio(seg(t,t0,t0+.28)),0),scale=lambda t,t0=t0:0 if not t0<=t<t0+.3 else 1)
    cr=mat('cr',CREAM,.2,coat=.7,emit=.15);ye=mat('ye',YEL,.2,coat=.7,emit=.15);dk=[]
    for o,p,i in text('HISAAB',1.55,ye,z=0,y=0,ext=.24,bev=.05)+text('BAAD MEIN',1.12,cr,z=-1.45,y=0,ext=.2,bev=.045):
        a=st+.35+i*.035+(.3 if p[2]<0 else 0);anim(o,loc=lambda t,p=p,a=a:(p[0]*.98,-2.6+p[2]*.72,mix(15,4.6,seg(t,a,a+.18)**.8)+p[2]*.69),rot=lambda t:(-.80,0,0),scale=lambda t,a=a:0 if t<a else 1)
    # brass lamp glow + dust
    area((-7,-3,8),(0,0,0),lambda t:1100+90*math.sin(t*13),2.5,'#ffb765');area((8,6,6),(0,1,0),900,3,'#ff8a3c');area((0,-9,7),(0,0,1),520,5,'#cfe0ff');du=glow('du','#ffd9a0',3);db=rbox('du',.03,.03,.03,.01,1);db.materials.append(du)
    for k in range(120):o=obj('du',db);p=V((R.uniform(-7,7),R.uniform(-9,8),R.uniform(.5,8)));w=R.uniform(0,6);anim(o,loc=lambda t,p=p,w=w:(p.x+.3*math.sin(t+w),p.y+.3*math.cos(t*.8+w),p.z+.25*t))
    cp=path([(0,(4.6,-1.2,2.0)),(.75,(2.6,.4,2.5)),(n1,(-1.3,-12.2,11.0)),(st-.1,(.8,-11.4,11.4)),(st+.6,(-1.0,-12.4,13.4)),(D,(1.1,-11.4,12.4))]);lk=path([(0,(1.2,6.9,1.7)),(.75,(1.2,6.9,1.75)),(n1,(0,-.2,.6)),(st-.1,(0,0,.6)),(st+.6,(0,-1.4,1.4)),(D,(0,-1.5,1.6))])
    camera(lambda t:tuple(cp(t)+shk(t,[n1+.16,n1+.58,st+.05,st+.55],.22,8)),lambda t:tuple(lk(t)),lambda t:mix(40,29,eio(seg(t,.6,n1))),roll=lambda t:.12*math.sin(t*1.6)-.25*math.sin(pi*seg(t,.7,n1)),focus=lambda t:tuple(lk(t)),fstop=.9)

# ================================================================ S7 planet
def s7(D,nm=1.35,w2=2.2):
    setup('s7',D);env('#03040f','#0a0b2a','#6fa8ff',.7);R=random.Random(21);RR=16;C0=V((0,18,-13));dk=mat('pl','#0d1748',.85);sp=obj('pl',lathe('pl',[(RR*math.sin(pi*k/60),-RR*math.cos(pi*k/60)) for k in range(61)],120),None,dk);sp.location=C0
    rot=obj('rot');rot.location=C0;anim(rot,rot=lambda t:(.10*t,0,.22*t+.5*eio(seg(t,.6,1.4))))
    gl=[glow('g1','#ffb648',7),glow('g2','#ffe0a8',7),glow('g3',MINT,7)];q=[rbox('ct%d'%k,.09,.09,.09,.02,1) for k in range(3)]
    for k in range(3):q[k].materials.append(gl[k])
    cs=[];
    for k in range(110):a=R.uniform(0,TAU);z=R.uniform(-.75,1);r=math.sqrt(1-z*z);cs.append(V((r*math.cos(a),r*math.sin(a),z)))
    for k in range(2000):
        c=R.choice(cs)+V((R.gauss(0,.09),R.gauss(0,.09),R.gauss(0,.09)));c.normalize();o=obj('c',q[R.choice((0,0,1,2))],rot);o.location=c*(RR+.03);o.scale=(R.uniform(.6,1.7),)*3
    am=[glow('a1','#35d6ff',6),glow('a2','#ff4fa3',6),glow('a3','#ffc94a',6),glow('a4',MINT,6)]
    for k in range(130):
        a,b=R.sample(cs,2);an=a.angle(b)
        if an>2.2 or an<.12:continue
        pts=[]
        for u in [x/26 for x in range(27)]:d=(a*math.sin((1-u)*an)+b*math.sin(u*an))/math.sin(an);pts.append(tuple(d*(RR+.1+an*3.0*math.sin(pi*u))))
        o=curve('ar',pts,.045,False,rot,am[k%4]);ph=R.random();s=R.uniform(.6,1.3);bake(o.data,'bevel_factor_start',lambda t,ph=ph,s=s:max(0,((t*s+ph)%1)*1.5-.5),1);bake(o.data,'bevel_factor_end',lambda t,ph=ph,s=s:min(1,((t*s+ph)%1)*1.5),1)
    at=mat('atm','#3f7bff',.5,emit=1.6,alpha=.3);n=at.node_tree;lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;f1=n.nodes.new('ShaderNodeMapRange');f1.inputs[1].default_value=.55;f1.inputs[2].default_value=.95;f1.inputs[3].default_value=.0;f1.inputs[4].default_value=.5;n.links.new(lw.outputs['Facing'],f1.inputs[0]);n.links.new(f1.outputs[0],bsdf(at).inputs['Alpha']);o=obj('atm',lathe('atm',[((RR+.35)*math.sin(pi*k/60),-(RR+.35)*math.cos(pi*k/60)) for k in range(61)],120),None,at);o.location=C0
    sb=rbox('star',.16,.16,.16,.05,1);sb.materials.append(glow('star','#cfe0ff',4))
    for k in range(260):d=V((R.uniform(-1,1),R.uniform(.3,1),R.uniform(-.6,1))).normalized()*110;o=obj('s',sb);o.location=d;o.scale=(R.uniform(.5,1.6),)*3
    gd=mat('gd','#ffb21e',.25,.25,coat=.8,emit=.35);cr=mat('cr',CREAM,.2,coat=.7,emit=.1);cnt=['1,204','3,870','6,415','8,966','9,500']
    for k,s in enumerate(cnt):
        a=nm+k*.10;last=k==4
        for o,p,i in digits(s,3.0,gd,z=3.3,y=0,ext=.42,bev=.08):anim(o,loc=lambda t,p=p,a=a:p,scale=lambda t,a=a,last=last:(0 if t<a or(not last and t>=a+.10) else (1+.45*math.exp(-10*(t-a)) if last else 1)))
    slam(text('HAR SECOND',1.22,cr,z=1.35,y=-.4,ext=.24,bev=.05),w2,.022,20);shock(nm+.4,(0,1,4.3),am[2],14,.7)
    c=coin(3.2);anim(c,loc=lambda t:tuple(path([(0,(0,-6,5.6)),(.5,(1.6,2,5.4)),(1.2,(0,1,8.2)),(D,(0,0,7.9))])(t)),rot=lambda t:(0,0,t*5))
    area((-8,-9,9),(0,0,4),1700,4,'#ffe9cf');area((9,-3,3),(0,0,4),1300,3,'#5fa0ff');area((-20,2,14),tuple(C0),9000,10,'#5a7dff');area((22,30,10),tuple(C0),9000,10,'#ff5fae')
    cp=path([(0,(-6,16,4.0)),(.55,(-1.5,9,4.6)),(nm+.1,(.6,-16.5,4.6)),(D,(-1.0,-19.0,5.0))]);lk=path([(0,(6,40,-3)),(.55,(1,30,2)),(nm+.1,(0,2,3.6)),(D,(0,2,3.8))])
    camera(lambda t:tuple(cp(t)+shk(t,[nm+.42,w2+.2],.4,7)),lambda t:tuple(lk(t)),lambda t:mix(20,36,eio(seg(t,.3,nm+.1))),roll=lambda t:mix(.6,0,eio(seg(t,0,nm)))+.04*math.sin(t*2))

# ================================================================ S8 soundbox + question
def s8(D,vo=.25,vd=1.5,q=2.1):
    setup('s8',D,.05);env('#ffb21a','#ffd45e','#ffffff',.75,.9);cyc('#ffbe2e',11,mt=mat('fl','#ffbb28',.6));R=random.Random(8);bl=mat('bx','#1b1a4e',.25,coat=.8);nv=mat('nv',NAVY,.2,coat=.7);cr=mat('cr',CREAM,.2,coat=.7);rd=mat('rd','#e8323c',.2,coat=.7);gr=mat('grl','#0a0a1c',.3,.6);mt_=mat('mint',MINT,.22,coat=.7);led=glow('led',MINT,8)
    beats=[vo+.05,vo+.42,vo+.72,vo+1.05];pul=lambda t:kick(t,beats,.09,9)
    b=obj('box');up=lambda t:eio(seg(t,q-.2,q+.25));anim(b,loc=lambda t:(0,0,mix(4.15,6.35,up(t))+pul(t)*2),rot=lambda t:(0,.05*math.sin(t*13)*(vo<t<vo+vd),.35*math.sin(t*1.3)-.15),scale=lambda t:(lambda s:(s*(1+pul(t)),s,s*(1+pul(t)*1.4)))(mix(1,.62,up(t))))
    obj('b',rbox('bxm',5.6,2.5,5.0,.22,6,1.1),b,bl);obj('rm',rbox('rmm',5.75,1.9,5.15,.12,4,1.15),b,mt_)
    hl=lathe('hl',[(0,0),(.12,0),(.12,-.06),(0,-.06)],14);hl.materials.append(gr)
    for i in range(-7,8):
        for j in range(-7,8):
            r=math.hypot(i,j)
            if r<7.3:o=obj('h',hl,b);o.location=(i*.235,-1.27,j*.235-.25);o.rotation_euler=(pi/2,0,0)
    tr=torus(1.85,.06,cr,b);tr.location=(0,-1.27,-.25);ld=obj('ld',rbox('ld',.9,.1,.16,.04,2),b,led);ld.location=(0,-1.27,1.95);bake(led.node_tree,'nodes["Principled BSDF"].inputs["Emission Strength"].default_value',lambda t:2+14*kick(t,beats,1,8),1)
    for k,tb in enumerate(beats+[vo+1.3]):
        for s in(0,.09):
            o=torus(1,.03,mat('wv%d%d'%(k,int(s*100)),'#ffffff' if k%2 else '#e8323c',.4,emit=1.2));anim(o,loc=lambda t,tb=tb,s=s:(0,-1.5-7*max(0,t-tb-s),3.9),scale=lambda t,tb=tb,s=s:0 if not tb+s<t<tb+s+.5 else 1.6+6*eo(seg(t,tb+s,tb+s+.5)));bake(o.data,'bevel_depth',lambda t,tb=tb,s=s:.014*(1-seg(t,tb+s,tb+s+.5))+.001,1)
    for L,a in((digits('₹20',2.6,rd,z=7.2,y=.3,ext=.35,bev=.07),vo+.05),(text('PRAPT HUE!',1.1,nv,z=.2,y=-1.9,ext=.22,bev=.05),vo+.6)):
        for o,p,i in L:
            aa=a+i*.03;anim(o,loc=lambda t,p=p,aa=aa:(p[0],p[1],p[2]+(1-back(seg(t,aa,aa+.3),2.6))*(-4 if p[2]>0 else -3)+14*ei(seg(t,q-.25,q+.05))*(1 if p[2]>0 else -1)),rot=lambda t,aa=aa:((1-eo(seg(t,aa,aa+.4)))*2,0,.05*math.sin(t*9+p[0])),scale=lambda t,aa=aa:0 if t<aa else 1)
    gc=rupee(.62);gm=[o for o in gc.children];R2=random.Random(3)
    for k in range(26):
        h=obj('cn');
        for o in gm:
            if o.type=='MESH':z=obj('m',o.data,h);z.rotation_euler=o.rotation_euler;z.material_slots[0].material=o.material_slots[0].material
        a0=vo+R2.uniform(0,.9);x=R2.uniform(-5,5);y=R2.uniform(-2.5,5);w=[R2.uniform(-8,8) for _ in range(3)];anim(h,loc=lambda t,x=x,y=y,a0=a0:(x,y,mix(17,-3,(max(0,t-a0)/1.15)**1.6) if t>a0 else 30),rot=lambda t,w=w:tuple(j*t for j in w))
    gc.location=(0,0,60)
    pop=lambda L,a0:[anim(o,loc=lambda t,p=p,a=a0+i*.03:(p[0],p[1],p[2]-3*(1-back(seg(t,a,a+.32),2))),rot=lambda t,a=a0+i*.03:((1-eo(seg(t,a,a+.4)))*1.3,0,0),scale=lambda t,a=a0+i*.03:0 if t<a else 1) for o,p,i in L]
    pop(text('AB BATAO',1.35,nv,z=3.35,y=-1.2,ext=.24,bev=.05),q)
    for k,(w,x,m) in enumerate((('CASH',-1.92,rd),('UPI',1.92,nv))):
        h=obj('btn');a=q+.82+k*.62;anim(h,loc=lambda t,x=x:(x,-1.6,1.35),rot=lambda t,k=k,a=a:((1-eo(seg(t,a,a+.5)))*3,0,.10*math.sin(t*3+k*3)),scale=lambda t,a=a,k=k:0 if t<a else back(seg(t,a,a+.35),2.6)*(1+.05*math.sin((t-a)*TAU*2+k*pi)*(t>a+.5)));obj('bb',rbox('bb%d'%k,3.55,.7,2.1,.13,4,.65),h,m);text(w,1.2,cr,z=-.43,y=-.42,ext=.09,bev=.03,parent=h);shock(a+.05,(x,-2,1.35),glow('bs%d'%k,'#ffffff',4),4,.45)
    c=coin(2.2);anim(c,loc=lambda t:(0,-1.8,-6+5.0*back(seg(t,q+.9,q+1.3),1.6)),rot=lambda t:(0,0,t*2.5))
    area((-6,-9,11),(0,0,3),1700,4);area((8,-5,5),(0,0,3),800,4,'#fff0c4');area((0,2,16),(0,0,3),1100,7)
    cp=path([(0,(.1,-2.6,3.9)),(vo+.1,(.8,-4.6,3.9)),(vo+.7,(4.0,-16,2.6)),(q-.2,(-2.4,-17,4.2)),(q+.45,(-1.6,-16.2,4.2)),(D,(1.4,-15.4,3.9))]);lk=path([(0,(0,0,3.9)),(vo+.7,(0,0,4.3)),(q-.2,(0,0,4.3)),(D,(0,0,3.6))])
    camera(lambda t:tuple(cp(t)+shk(t,beats+[q+.87,q+1.49],.16,9)),lambda t:tuple(lk(t)),lambda t:mix(24,35,eio(seg(t,0,vo+.6))),roll=lambda t:.18*math.sin(t*2.2)*(1-seg(t,q,q+.4))+.02*math.sin(t*2))

TIM=json.load(open(HERE+'/tim.json')) if os.path.exists(HERE+'/tim.json') else {}
def build(n):globals()[n](**TIM.get(n,{}))
if __name__=='__main__':
    av=sys.argv[sys.argv.index('--')+1:];n=av[0];build(n);s=bpy.context.scene;r=s.render
    if av[1]=='still':
        r.resolution_percentage=int(av[3]) if len(av)>3 else 50;r.image_settings.media_type='IMAGE';r.image_settings.file_format='JPEG';r.image_settings.quality=92
        for f in av[2].split(','):s.frame_set(int(f));r.filepath=f'{HERE}/st/{n}_{int(f):03d}.jpg';bpy.ops.render.render(write_still=True)
    elif av[1]=='check':
        for f in(0,s.frame_end//2,s.frame_end):s.frame_set(f)
        print('OK',n,s.frame_end+1,len(bpy.data.objects))
    else:
        r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG';r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.gopsize=15;r.ffmpeg.audio_codec='NONE'
        r.use_file_extension=False;r.filepath=f'{HERE}/out/{n}.mp4';bpy.ops.render.render(animation=True);open(f'{HERE}/out/{n}.done','w').write('1')
