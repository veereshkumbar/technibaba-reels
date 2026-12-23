import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
from carpath import *
def TX(n,c,rough=.3,emit=.0):
    m=mat(n,c,rough,emit=max(emit,.72) if emit<2 and n not in('pbg','cov') else emit,coat=.3);m['nh']=1;m['nw']=1
    if n not in('pbg','cov'):
        nt=m.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Normal'],sp.inputs[0]);f=ma(nt,'LESS_THAN',sp.outputs[1],-.80);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(f,mx.inputs['Factor']);mx.inputs[6].default_value=(*[x*.16+y*.5 for x,y in zip(lin(c),lin('#2a0f4a'))],1);mx.inputs[7].default_value=(*lin(c),1);nt.links.new(mx.outputs[2],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Base Color'].default_value=(*[x*.25 for x in lin(c)],1)
    return m
def camtext(cam,s,size,mt,t0,x=0,z=0,d=9,out=None,step=.03,sc=1.,**k):
    if k.get('bev',0)>.02:k['bev']=.02
    h=obj('ct',None,cam);h.location=(x*sc,z*sc,-d*sc);h.scale=(sc,)*3;h.rotation_euler=(-pi/2,0,0);L=text(s,size,mt,parent=h,**k);slam(L,t0,step,d+3,out=None)
    for o,p,i in L:
        if out:anim(o,scale=lambda t,a=t0+i*step:0 if t<a or t>=out else 1-ei(seg(t,out-.14,out)))
    return h
def camlight(cam,p=260,c='#fff0dc'):
    l=bpy.data.lights.new('k','AREA');l.size=2.5;l.specular_factor=.2;l.energy=p;l.color=lin(c);o=obj('k',l,cam);o.location=(-2.5,2.6,1);o.rotation_euler=V((.25,-.25,-1)).to_track_quat('-Z','Y').to_euler()
def orb(az,d,el):az,el=math.radians(az),math.radians(el);return V((d*math.sin(az)*math.cos(el),-d*math.cos(az)*math.cos(el),d*math.sin(el)))
def ropes(T,M_,K):
    mt=glow('rope','#6dffce',9)
    for k in K:
        sd=-1 if k%2==0 else 1
        def hand(t,sd=sd):M=M_(t);return M@ik(SH[sd],V(swpose(T(t),M)['hl' if sd<0 else 'hr']),UA,FA,V((sd*.9,.7,-.5)))[1]
        beam(hand,lambda t,k=k:anch(k),lambda t,k=k:ron(T(t),k),mt,.05)
        o=obj('clw',rbox('clw',.9,.9,.9,.2,3),None,mat('clm','#ff7a1a',.4));o.location=anch(k)
def s1(D,w1=.62,q=2.3,w3=5.2):
    setup('s1',D,.02);sky()
    rt=[(0,.95),(1.75,.95),(2.05,.13),(3.35,.13),(3.75,.95),(D,.95)];rm=remap(rt);aS=SP*1.47-rm(2.35);T=lambda t:aS+rm(t);kit.CITYT=T
    city(-70,300,seed=4);f0,f1=T(1.85),T(3.72);M_=lru_cache(None)(lambda t:swroot(T(t),[(f0,f1,-1),(SP*2.36,SP*2.66,-1)]))
    kk=path([(0,(148,3.5,-10)),(.5,(172,4.6,-6)),(1.05,(20,7.4,8)),(1.75,(-4,6.6,0)),(2.35,(34,4.9,-6)),(3.35,(-30,4.6,4)),(3.9,(-12,7.2,14)),(4.6,(-165,6.2,2)),(5.25,(-352,7.2,14)),(5.8,(-400,6.6,2)),(6.5,(-528,4.6,-8)),(D-.12,(-540,2.0,-2)),(D,(-540,1.1,0))])
    def pos(t):P=M_(t).to_translation();k=kk(t);c=P+orb(*k);c.z+=(19-P.z)*.12;c.x=max(-8.6,min(8.6,c.x));c.z=max(1.4,c.z);return c
    def look(t):return M_(t).to_translation()+swv(T(t)).normalized()*.35*(1-seg(t,5.8,6.4))+V((0,0,.25))
    def lk(t):
        M=M_(t);h=M.inverted()@pos(t)-V((0,0,1));az=math.atan2(h.x,-h.y);w=1-seg(abs(az),1.3,1.9);return (max(-.9,min(.9,az))*w,max(-.4,min(.5,-math.atan2(h.z,math.hypot(h.x,h.y))))*w)
    Hero(lambda t:M_(t),lambda t:swpose(T(t),M_(t)),T,look=lk,blink=(1.0,3.0,6.2),squint=lambda t:.35)
    ropes(T,M_,range(0,6))
    cr=TX('cr',CREAM);og=TX('og','#ffd02e')
    for i in range(70):
        R=random.Random(i);o=obj('sp',rbox('sp',.02,R.uniform(1,3),.02,.005,1),None,glow('spm','#ffd9b0',2) if i==0 else bpy.data.materials['spm']);yy=R.uniform(-30,260);o.location=(R.uniform(-9,9),yy,R.uniform(3,36))
    cam=camera(lambda t:tuple(pos(t)+shk(t,[2.05,3.75],.10,6)),lambda t:tuple(look(t)),lambda t:mix(mix(20,23,eio(seg(t,1.9,2.5))),19,eio(seg(t,3.4,4.0))),roll=lambda t:-.055*sw(T(t)).x*(1-.8*seg(t,2,2.4)*(1-seg(t,3.4,3.9)))+.5*math.sin(pi*seg(t,3.35,4.5))+.35*math.sin(pi*seg(t,4.8,6.2)))
    camlight(cam,110);camtext(cam,'LOG',1.0,cr,.42,z=3.05,d=8.4,out=1.95,ext=.16,bev=.035);camtext(cam,'CLAUDE SE',1.02,og,.62,z=1.85,d=8.4,out=1.95,ext=.18,bev=.04);ye=TX('ye','#ffc21f',emit=.5);camtext(cam,'AUR',.95,cr,q-.2,z=2.95,d=8.4,out=3.62,ext=.16,bev=.035);camtext(cam,'TUM?',1.55,ye,q,z=1.45,d=8.4,out=3.62,ext=.25,bev=.05)
    hazeall(skip=())
# ============================================================ car
def combine(name,parts):
    v=[];f=[]
    for me,M in parts:s=len(v);v+=[tuple(M@p.co) for p in me.vertices];f+=[tuple(s+i for i in p.vertices) for p in me.polygons]
    m=mesh(name,v,f,False);return m
def carmodel(T):
    h=obj('car');animM(h,lambda t:carM(T(t))@Matrix.Rotation(pi,4,'Z'));b=obj('body',None,h);anim(b,loc=lambda t:(0,0,susp(T(t))*-1 if False else -susp(T(t))*0+max(-.22,min(.2,(-.0 if T(t)<0 else 0)-(.42*math.exp(-5.5*(T(t)-AL))*math.sin(19*(T(t)-AL)) if T(t)>AL else 0)))))
    pt=mat('cp','#0fb8a0',.22,.1,coat=1.);cr=mat('cw','#fff1d8',.25,coat=.8);gl=mat('cg','#10183c',.05,.3,coat=1.);bk=mat('ck','#14141f',.5);ch=mat('cc','#cfd6ea',.15,.7,emit=.05);yl=glow('hd','#fff3c9',9);rd=glow('td','#ff2d2d',7);mg=glow('jet',MINT,9)
    P=lambda n,me,m,loc,rot=(0,0,0),par=b:(lambda o:(setattr(o,'location',loc),setattr(o,'rotation_euler',rot),o)[2])(obj(n,me,par,m))
    P('low',rbox('low',2.0,4.05,.62,.26,6),pt,(0,0,.18));P('sk',rbox('sk',1.9,3.8,.3,.08,3),bk,(0,0,-.17));P('st',rbox('st',2.04,3.5,.10,.04,3),cr,(0,0,.20))
    P('cab',rbox('cab',1.72,2.15,.80,.30,7),gl,(0,.28,.78));P('rf',rbox('rf',1.66,1.95,.16,.075,4),cr,(0,.30,1.18))
    for x in(-.80,.80):
        for y in(-.68,.36,1.24):P('pl',rbox('pl',.12,.13,.74,.04,2),pt,(x,y,.80),(.0 if y else 0,0,0))
    P('hood',rbox('hood',1.5,1.0,.14,.06,3),pt,(0,-1.32,.50));P('gr',rbox('gr',1.0,.1,.22,.04,3),bk,(0,-2.02,.18))
    for x in(-.68,.68):P('hl',lathe('hl',[(0,.10),(.20,.09),(.235,.03),(.235,-.06)],32),yl,(x,-1.98,.26),(pi/2,0,0));P('hr',lathe('hr',[(.23,-.06),(.23,.08),(.29,.06),(.29,-.06)],32),ch,(x,-1.98,.26),(pi/2,0,0));P('tl',rbox('tl',.34,.1,.2,.04,3),rd,(x,2.0,.28));P('mi',rbox('mi',.26,.14,.18,.06,3),pt,(x*1.55,-.62,.72))
    P('b1',rbox('b1',2.05,.22,.2,.09,4),ch,(0,-2.02,-.06));P('b2',rbox('b2',2.05,.22,.2,.09,4),ch,(0,2.02,-.06))
    for x in(-.7,.7):P('rk',rbox('rk',.05,1.7,.05,.02,2),ch,(x,.3,1.36))
    for y in(-.4,.3,1.0):P('rk',rbox('rkb',1.5,.05,.05,.02,2),ch,(0,y,1.36))
    P('bx',rbox('bx',1.15,.7,.46,.07,3),mat('trk','#2f5fc4',.4,.2),(-.1,.0,1.62));P('bx',rbox('bxs',1.17,.1,.48,.03,2),cr,(-.1,.0,1.62));o=P('bed',lathe('bed',[(0,-.62),(.26,-.6),(.29,-.5),(.29,.5),(.26,.6),(0,.62)],28),mat('bdm','#c9306a',.8),(0,.78,1.66),(0,pi/2,0))
    mb=sph('mb',.085,8);mo,my=mat('mg1','#ff8a12',.8),mat('mg2','#ffc21f',.8)
    for k in range(19):
        u=k/18*2-1;o=P('gar',mb.copy(),mo if k%2 else my,(u*.92,-2.10-.06*(1-u*u),.52-.36*(1-u*u)))
    for x in(-.45,.45):
        P('noz',lathe('nz',[(.13,0),(.17,.0),(.15,-.3),(.11,-.3)],24),ch,(x,2.05,-.18),(-pi/2,0,0) );q=P('flm',lathe('fl',[(.0,0),(.11,.02),(.13,.3),(.05,1.0),(0,1.3)],20),mg,(x,2.18,-.18),(-pi/2,0,0));anim(q,scale=lambda t,x=x:(1,1,(.75+.35*math.sin(t*61+x*9)+.2*math.sin(t*97))*(1-seg(T(t),AL-.1,AL)) if T(t)>-.05 else .05))
    tr=[(.24,-.17),(.40,-.17),(.46,-.12),(.47,0),(.46,.12),(.40,.17),(.24,.17)];rim=[(0,.10),(.07,.12),(.09,.06),(.24,.03),(.27,.16),(.30,.16),(.30,-.16),(.0,-.16)]
    for x in(-.94,.94):
        for y in(-1.25,1.25):
            w=obj('wh',None,h);dr=lambda t:.18*(eo(seg(T(t),0,.2))-eo(seg(T(t),AL-.02,AL+.06)));anim(w,loc=lambda t,x=x,y=y:(x,y,-.08-dr(t)),rot=lambda t,y=y:(-(T(t)*VY/.47)%(TAU*200) if T(t)<AL else -(AL*VY/.47)%(TAU*200),0,(-.35*eio(seg(T(t),AL+.1,AL+.7)) if y<0 else 0)))
            a=obj('ty',lathe('ty',tr,48),w,bk);a.rotation_euler=(0,pi/2 if x>0 else -pi/2,0);a=obj('ri',lathe('ri',rim,40),w,ch);a.rotation_euler=(0,pi/2 if x>0 else -pi/2,0)
            for k in range(5):q=obj('sp',rbox('spk',.05,.05,.5,.02,2),w,cr);q.rotation_euler=(TAU*k/10,0,0);q.location=((.12 if x>0 else -.12),0,0)
            q=curve('arc',[(0,.55*math.cos(u),.55*math.sin(u)) for u in [pi*j/20 for j in range(21)]],.075,False,b,pt);q.location=(x*1.03,y,-.10)
    return h
def s2(D,k=3.0):
    import numpy as np
    setup('s2',D,.02);sky();rm=remap([(0,1.15),(.62,1.15),(.85,.62),(1.75,.72),(2.1,1.15),(2.62,1.1),(2.8,.62),(D,.66)]);T=lambda t:-.72+rm(t);kit.CITYT=T;Z=46.
    root=obj('root');root.location=(0,0,Z);n0=len(bpy.data.objects);car=carmodel(T);car.parent=root
    top=mat('roof','#7d5b7c',.6);edge=mat('edge','#e9c9a8',.6);wl=facade('fr','#5b3f73',1.6,2.,.45)
    for y0,y1,z in((-60,0,0),(18,72,-2)):
        o=obj('rf',rbox('rf',17,y1-y0,.5,.05,2),root,top);o.location=(0,(y0+y1)/2,z-.25);c=obj('bl',gridcube(),None,wl);c.scale=(16.6,y1-y0-.4,Z+z-.5);c.location=(0,(y0+y1)/2,0)
        for x in(-8.3,8.3):o=obj('pr',rbox('pr',.4,y1-y0,.8,.06,2),root,edge);o.location=(x,(y0+y1)/2,z+.3)
        for q in range(9):
            for x in(-4,0,4):o=obj('sl',rbox('sl',.05,y1-y0,.02,.005,1),root,edge) if q==0 else None;(setattr(o,'location',(x,(y0+y1)/2,z+.01)) if o else 0)
            o=obj('sl',rbox('sl2',16,.05,.02,.005,1),root,edge);o.location=(0,y0+(q+.5)*(y1-y0)/9,z+.01)
    n=16;v=[];f=[]
    for i in range(n+1):
        y=-6+6*i/n;u=i/n;v+=[(-1.7,y,1.3*u*u-.02),(1.7,y,1.3*u*u-.02),(-1.7,y,0),(1.7,y,0)]
    for i in range(n):a=4*i;f+=[(a,a+1,a+5,a+4),(a,a+4,a+6,a+2),(a+1,a+3,a+7,a+5)]
    f+=[(4*n,4*n+1,4*n+3,4*n+2)];obj('ramp',mesh('ramp',v,f,False),root,mat('rmp','#ffc21f',.4));st=mat('stp','#1a1a2c',.5)
    for i in range(5):u=(i+.6)/5.2;o=obj('ss',rbox('ss',3.3,.38,.02,.005,1),root,st);o.location=(0,-6+6*u,1.3*u*u+.0);o.rotation_euler=(math.atan(2*1.3*u/6),0,0)
    R=random.Random(1)
    for x,y,z,s in((-6,24,-2,1.3),(-6.3,30,-2,1.6),(6,-14,0,1.4),(-5.8,-9,0,1.2),(-6.4,56,-2,1.3)):
        o=obj('tank',lathe('tn',[(0,0),(1,0),(1,1.5),(.86,1.75),(.35,1.9),(.35,2.0),(0,2.0)],36,lambda a,z:.02*math.sin(z*22)),root,mat('tnk','#1c2140',.4));o.location=(x,y,z+.5);o.scale=(s,)*3
        for q in(-1,1):p=obj('tl',rbox('tl',s*1.8,.25,.5,.04,2),root,edge);p.location=(x,y+q*s*.5,z+.25)
    d=np.load(HERE+'/sim.npz');A=d['d'];a0,ff,nc=float(d['a0']),float(d['fps']),int(d['nc']);I=Matrix.Identity(4);pt=[]
    wd=mat('wood','#f0c78e',.65);w2=mat('wood2','#c48a52',.7);og=mat('org','#ff8c1a',.45);gr=mat('aam','#ffc62e',.4);pk=rbox('pk',.94,.07,.20,.015,1);ps=rbox('ps',.09,.09,.94,.015,1)
    for r in range(4):
        Q=Matrix.Rotation(r*pi/2,4,'Z');pt+=[(pk,Q@Matrix.Translation((0,-.435,z))) for z in(-.35,-.02,.31)];pt+=[(ps,Q@Matrix.Translation((-.40,-.38,0)))]
    pt+=[(rbox('bt',.86,.86,.06,.01,1),Matrix.Translation((0,0,z))) for z in(-.42,.36)];crm=combine('crate',pt);crm.materials.append(wd);ob=sph('or',.2,12);ob.materials.append(og);ob2=ob.copy();ob2.materials.clear();ob2.materials.append(gr)
    for i in range(A.shape[1]):
        o=obj('rb',crm if i<nc else (ob if i%3 else ob2),root);g=A[:,i]
        if i<nc and i%4==0:o.material_slots[0].link='OBJECT';o.material_slots[0].material=w2
        def fn(t,g=g):
            x=max(0,min(len(g)-1.001,(T(t)-a0)*ff));j=int(x);u=x-j;p=g[j,:3]*(1-u)+g[j+1,:3]*u;q=Matrix.Identity(4);from_=lambda w:__import__('mathutils').Quaternion([float(z) for z in w]);M=from_(g[j,3:]).slerp(from_(g[j+1,3:]),u).to_matrix().to_4x4();M.translation=[float(z) for z in p];return M
        animM(o,fn)
    tl=next(i/1000 for i in range(int(D*1000)) if T(i/1000)>=AL);th=next((i/1000 for i in range(int(D*1000)) if carp(T(i/1000))[0].y>31.2),tl+.2);print('LAND',tl,'HIT',th)
    sm=glow('spk','#ffd27a',11);sparks(90,tl,(0,YL,Z-1.9),sm,3,(3,11),.7,14,.035,.7);sparks(120,th,(0,33,Z-1),mat('spl','#e8ab62',.7),8,(4,12),1.3,8,.05)
    du=mat('dust','#ffd9b8',.9,emit=.25,alpha=.30)
    for i in range(46):
        a=R.uniform(0,TAU);r=R.uniform(1,4.5);t0=tl+R.uniform(0,.25);o=obj('du',sph('du',1,10),root,du);yy=YL+R.uniform(-1,9)*(i%2);anim(o,loc=lambda t,a=a,r=r,t0=t0,yy=yy:(1.0*math.cos(a)+r*math.cos(a)*eo(seg(t,t0,t0+1.1)),yy+r*.6*math.sin(a)*eo(seg(t,t0,t0+1.1)),-1.8+.8*seg(t,t0,t0+1.2)),scale=lambda t,t0=t0,s=R.uniform(.3,.85):0 if t<t0 else s*eo(seg(t,t0,t0+.4))*(1-seg(t,t0+.35,t0+1.2)))
    city(-90,240,half=20,seed=9,rows=2)
    cp=path([(0,(2.7,5.2,2.3)),(.5,(2.9,6.0,1.3)),(1.05,(6.2,10.5,-1.2)),(1.75,(7.2,24,1.0)),(2.4,(7.0,33.5,.1)),(2.9,(6.0,41.5,.3)),(D,(1.2,47.4,1.5))])
    C0=lambda t:carM(T(t)).to_translation()
    lkp=lambda t:tuple(C0(t).lerp(V((0,36.5,-.3)),.5*eio(seg(t,2.3,2.9)))+V((0,0,Z+.35)))
    cam=camera(lambda t:tuple(cp(t)+V((0,0,Z))+shk(t,[.62,tl,th],.16,6)),lkp,lambda t:mix(mix(24,20,eio(seg(t,.3,.7))),25,eio(seg(t,2.35,2.8)))+15*eio(seg(t,.85,1.5))*(1-eio(seg(t,2.15,2.6))),roll=lambda t:-.45*math.sin(pi*seg(t,.55,1.9))+.12*math.sin(pi*seg(t,1.9,D)))
    camlight(cam,240);camtext(cam,'KAISE?',1.42,TX('ye','#ffc21f',emit=.5),k,z=3.1,d=8.4,sc=.33,ext=.24,bev=.05)
    hazeall(d0=30,d1=300)
# ============================================================ wireframe reveal
def gizmos(T,M_,K):
    m=glow('gz','#ffc21f',5);m['nw']=1;m2=glow('gz2','#ff5f9e',5);m2['nw']=1
    curve('pth',[tuple(sw(K+.02*i)) for i in range(-90,-7)],.035,False,None,m2);b=rbox('kf',.28,.28,.28,.04,1)
    for i in range(-15,-1):o=obj('kf',b.copy(),None,m);o.location=sw(K+.12*i);o.rotation_euler=(pi/4,pi/4,0)
    P=sw(K)
    for az,d,el in((38,7.5,28),(120,6.6,8),(-70,8.,30)):
        h=obj('cg');h.location=P+orb(az,d,el);h.rotation_euler=(P-h.location).to_track_quat('-Z','Y').to_euler();c=[(-.55,-.95,-1.7),(.55,-.95,-1.7),(.55,.95,-1.7),(-.55,.95,-1.7)]
        for q in range(4):curve('g',[(0,0,0),c[q]],.03,False,h,m);curve('g',[c[q],c[(q+1)%4]],.03,False,h,m)
        curve('g',[(-.3,1.1,-1.7),(0,1.5,-1.7),(.3,1.1,-1.7)],.03,True,h,m)
def s3(D,b=(0.,.85,1.6)):
    setup('s3',D,.02);on=lambda t:eio(seg(t,.22,.5));sky(bs=lambda t:1.05*(1-.97*on(t)));K=SP*2.13;T=lambda t:K+.02*t;kit.CITYT=T;city(10,300,seed=4,cars=True);M_=lru_cache(None)(lambda t:swroot(T(t)))
    Hero(M_,lambda t:swpose(T(t),M_(t)),lambda t:K+t*.25,look=lambda t:(0,0),squint=lambda t:.3);ropes(T,M_,[2]);P=sw(K)
    b1,b2=b[1],b[2];kk=path([(0,(-150,4.2,-4)),(b1-.14,(-172,5.0,2)),(b1+.10,(-105,9.6,17)),(b2-.14,(-88,10.2,19)),(b2+.12,(-22,17,30)),(D,(-8,20,34))])
    def pos(t):c=P+orb(*kk(t));c.x=max(-9.2,min(9.2,c.x));return c
    cam=camera(lambda t:tuple(pos(t)+shk(t,[b[0]+.2,b1+.16,b2+.16],.12,8)),lambda t:tuple(P+V((0,2*seg(t,b2,D),.9))),lambda t:mix(22,20,seg(t,b1,b2)),roll=lambda t:.10*math.sin(t*2.4))
    for i,(w,s) in enumerate((('CAMERA',1.28),('CREW',1.85),('STUDIO',1.45))):
        o=b[i+1]-.02 if i<2 else None;camtext(cam,'NA',1.0,TX('cr%d'%i,CREAM,emit=.4),b[i],z=3.75,d=8.4,out=o,ext=.16,bev=.035);camtext(cam,w,s,TX('rd%d'%i,'#ff4a4f',emit=.6),b[i]+.18,z=2.25,d=8.4,out=o,ext=.22,bev=.045)
    camlight(cam,130);gizmos(T,M_,K);hazeall(skip=[bpy.data.materials['gz'],bpy.data.materials['gz2']]);wireall(tuple(P),lambda t:0 if t<.2 else 170*ei(seg(t,.2,.95))+.1+22*seg(t,.2,.95))
# ============================================================ code builds the world
def s4(D,w=1.3):
    setup('s4',D,.02);b0=.95;sky(bs=lambda t:.03+1.02*eio(seg(t,b0+.25,D-.35)));K=SP*2.0;T=lambda t:K+1.0*max(0,t-1.05)+.02*t;kit.CITYT=T;yc=sw(K+.5).y+10
    city(10,300,seed=4,grow=lambda cy,r:(lambda t,a=.12+abs(cy-yc-25)*.0055+r*.22:back(seg(t,a,a+.55),1.1)));M_=lru_cache(None)(lambda t:swroot(T(t)))
    Hero(M_,lambda t:swpose(T(t),M_(t)),lambda t:K+t*.8,squint=lambda t:.3);ropes(T,M_,[2,3])
    cp=path([(0,(8.2,yc-34,47)),(1.1,(3.5,yc-26,33)),(D,(-1.5,yc-14,21))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[w+.15],.12,8)),lambda t:tuple(V((0,yc+25,5)).lerp(sw(T(t))+V((0,3,1.5)),eio(seg(t,.4,D-.5)))),lambda t:mix(18,24,eio(seg(t,0,D))),roll=lambda t:.18*(1-eio(seg(t,0,1.4))))
    pn=obj('pan',None,cam);pn.rotation_euler=(-pi/2+.0,0,.10);bake(pn,'location',lambda t:(0,mix(-6,1.75,back(seg(t,-.12,.28),1.2))+7*ei(seg(t,w-.12,w+.2)),-8.),3);bg=TX('pbg','#0a0d22',rough=.5);bd=TX('pbd',MINT,emit=2.2);o=obj('bg',rbox('bg',4.15,.1,3.15,.03,3,.2),pn,bg);o=obj('bd',rbox('bd',4.25,.08,3.25,.03,3,.23),pn,bd);o.location=(0,.05,0)
    for q,c in enumerate(('#ff5f57','#ffbd2e','#28c840')):o=obj('dt',sph('dt',.07,10),pn,TX('dt%d'%q,c,emit=1.));o.location=(-1.82+.22*q,-.07,1.36)
    cv=TX('cov','#090b21',rough=1.);bsdf(cv).inputs['Coat Weight'].default_value=0
    for i in range(7):
        z=1.02-.375*i;im=obj('ln',imgplane('ln%d'%i,f'{HERE}/code{i}.png',3.9,.296,1.25),pn);im.location=(0,-.065,z)
        for m in im.data.materials:m['nh']=1;m['nw']=1
        a=.05+.125*i;c=obj('cv',rbox('cv',3.9,.01,.33,.001,1),pn,cv);anim(c,loc=lambda t,a=a,z=z:(1.95*seg(t,a,a+.2),-.072,z),scale=lambda t,a=a:(1-seg(t,a,a+.2),1,1) if t<a+.2 else 0);k=obj('cu',rbox('cu',.09,.01,.27,.002,1),pn,bd);anim(k,loc=lambda t,a=a,z=z:(-1.93+3.9*seg(t,a,a+.2),-.08,z),scale=lambda t,a=a:1 if a<=t<a+.2 else 0)
    camtext(cam,'SAB CODE',1.12,TX('cr',CREAM,emit=.4),w,z=3.55,d=8.4,ext=.18,bev=.04);camtext(cam,'CLAUDE KA',1.0,TX('og','#ffd02e'),w+.2,z=2.3,d=8.4,ext=.18,bev=.04)
    hazeall();wireall((0,yc+5,10),lambda t:.1+260*ei(seg(t,b0,D-.4))+900*seg(t,D-.45,D-.2),inv=True)
# ============================================================ landing + follow
def s5(D,L=.30,q=.62,f=2.0,c=3.0,e=5.2):
    setup('s5',D,.02);sky();Z=50.;kit.CITYT=lambda t:t;city(20,300,half=20,seed=13,rows=2,sunpos=(0,640,95));top=mat('roof','#6d4d78',.55);ed=mat('edge','#e9c9a8',.6);o=obj('rf',rbox('rf',19,34,.6,.08,2),None,top);o.location=(0,3,Z-.3);cb=obj('bl',gridcube(),None,facade('fr','#5b3f73',1.6,2.,.45));cb.scale=(18.6,33.6,Z-.6);cb.location=(0,3,0)
    for x in(-9.2,9.2):o=obj('pr',rbox('pr',.5,34,1.0,.08,2),None,ed);o.location=(x,3,Z+.4)
    o=obj('pr',rbox('pr2',19,.5,1.0,.08,2),None,ed);o.location=(0,19.8,Z+.4)
    for i in range(-4,5):o=obj('sl',rbox('sl',.05,34,.02,.005,1),None,ed);o.location=(i*2,3,Z+.01);o=obj('sl',rbox('sl2',18,.05,.02,.005,1),None,ed);o.location=(0,3+i*3.4,Z+.01)
    hit=f+.34;st=1.62;up=lambda t:back(seg(t,L+.38,L+.80),1.1);jt=lambda t:max(0,1-((t-hit)/.33)**2) if abs(t-hit)<.33 else 0;cr_=lambda t:max(math.exp(-((t-(hit-.42))/.10)**2),math.exp(-((t-(hit+.42))/.09)**2))
    sq=lambda t:.55*(1-up(t))
    def rz(t):
        if t<L:return .93+13*(1-t/L)**1.0
        return mix(.93,st,up(t))+2.05*jt(t)-.42*cr_(t)+.03*math.sin(t*5)*up(t)
    def root(t):
        k=up(t);M=Matrix.Rotation(mix(.42,0,k)-.10*jt(t),4,'X')@Matrix.Rotation(.12*math.sin(t*2.6)*k*(1-jt(t))+mix(-.5,0,k),4,'Z');M=Matrix.Translation((0,0,Z+rz(t)))@M;return M
    ds=V((-.95,-.62,-.62));idl=lambda s,t:V((s*.80,-.22,-.42+.05*math.sin(t*5+s)))
    pt=lambda t:eio(seg(t,q-.05,q+.2))*(1-eio(seg(t,f-.25,f-.05)));cm=lambda t:eio(seg(t,c+.25,c+.5))*(1-eio(seg(t,e-.1,e+.15)));wv=lambda t:eio(seg(t,e,e+.25))
    def pose(t):
        k=up(t);M=root(t).inverted();j=jt(t);hl=M@V((-.62,-.72,Z+.24));hl=hl.lerp(idl(-1,t),k);hr=V((1.0,.65,.75)).lerp(idl(1,t),k);hr=hr.lerp(V((.42,-1.35,.42)),pt(t));up_=V((.32,-.12,1.6));w=cl(j*1.6);hr=hr.lerp(up_,w);hl=hl.lerp(V((-1.0,.1,-.35)),w)
        hl=hl.lerp(V((-.85,-.25,1.25+.05*math.sin(t*14))),cm(t));hr=hr.lerp(V((.95,-.30,1.22)),cm(t));hr=hr.lerp(V((1.0+.22*math.sin(t*15),-.35,1.15)),wv(t));hl=hl.lerp(V((-.78,-.10,-.15)),wv(t))
        g=1 if j<.02 else 0;a=V((-.42,-.62,Z+.24)).lerp(V((-.34,0,Z+.24)),k);b=V((.40,.72,Z+.24)).lerp(V((.34,0,Z+.24)),k);a.z+=max(0,rz(t)-st-.02)+.25*j if j>0 else (rz(t)-.93 if t<L else 0);b.z+=max(0,rz(t)-st-.02)+.05*j if j>0 else (rz(t)-.93 if t<L else 0);return {'hl':hl,'hr':hr,'fl':M@a,'fr':M@b,'flat':1}
    Hero(root,pose,lambda t:t,look=lambda t:(.10*math.sin(t*2)*up(t),mix(.35,-.10*jt(t),up(t))+.0),blink=(1.3,3.3,4.7),squint=lambda t:.55*(1-seg(t,L+.8,L+1.0)),wind=(11,2,1),grav=9,floor=Z)
    sm=glow('spk','#ffd27a',11);sparks(120,L,(0,-.3,Z+.1),sm,2,(4,13),.9,12,.04,.75);gm=glow('rg',MINT,8);shock(L,(0,0,Z+.08),gm,8,.6,(pi/2,0,0),.012);shock(L+.06,(0,0,Z+.08),sm,5,.6,(pi/2,0,0),.012);R=random.Random(3);cm_=mat('crk','#1c1230',.9);ck=glow('ckg','#ffb04a',4)
    for i in range(11):
        a=TAU*i/11+R.uniform(-.2,.2);p=[(0,-.1,0)];r=0
        for j in range(6):r+=R.uniform(.25,.6);a+=R.uniform(-.35,.35);p.append((r*math.cos(a),-.1+r*math.sin(a),0))
        o=curve('ck',p,.016,False,None,ck);o.location=(0,0,Z+.02);o.scale=(1,1,.3);bake(o.data,'bevel_factor_end',lambda t:0 if t<L else eo(seg(t,L,L+.18)),1);bake(ck.node_tree,'nodes["Principled BSDF"].inputs[28].default_value' if False else 'nodes["Principled BSDF"].inputs["Emission Strength"].default_value',lambda t:.6+7*math.exp(-3*max(0,t-L)),1) if i==0 else 0
    for i in range(34):
        a=R.uniform(0,TAU);v=R.uniform(2,6);vz=R.uniform(3,8);o=obj('ch',rbox('ch%d'%(i%5),R.uniform(.1,.28),.2,.12,.03,1),None,top);w=R.uniform(-9,9);anim(o,loc=lambda t,a=a,v=v,vz=vz:(math.cos(a)*(.5+v*max(0,t-L)),math.sin(a)*(.5+v*max(0,t-L)),Z+.05+max(-.3,vz*max(0,t-L)-7*max(0,t-L)**2)),rot=lambda t,w=w:(w*t,w*.6*t,0),scale=lambda t:0 if t<L else 1-seg(t,L+.8,L+1.2))
    # FOLLOW button
    bz=Z+5.55;bt=obj('btn');red=mat('fb','#ff2f4a',.22,coat=.9,emit=.45);bmp=lambda t:.55*math.exp(-7*max(0,t-hit))*math.cos(22*max(0,t-hit))*(t>hit)
    lift=lambda t:1.25*eio(seg(t,c-.12,c+.2));anim(bt,loc=lambda t:(0,.15,bz+10*(1-back(seg(t,f-.42,f+.02),1.3))+bmp(t)+lift(t)),rot=lambda t:(bmp(t)*.5,0,.03*math.sin(t*3)),scale=lambda t:1+.03*math.sin(t*7)*(t>hit+.5));obj('fbb',rbox('fbb',5.7,.8,1.55,.16,5,.70),bt,red);cw=TX('cw_',CREAM);text('FOLLOW',.90,cw,z=-.32,y=-.45,x=.55,ext=.10,bev=.012,track=.02,parent=bt)
    def rc(t):k=eio(seg(t,hit,hit+.12));return (*mix(lin('#ff2f4a'),lin('#12b886'),k),1.)
    for nm in('Base Color','Emission Color'):bake(red.node_tree,f'nodes["Principled BSDF"].inputs["{nm}"].default_value',rc,4)
    co=coin(2.55);co.parent=bt;anim(co,loc=lambda t:(-2.02,-.55,0),rot=lambda t:(0,0,TAU*2*eo(seg(t,hit,hit+.9))+.15*math.sin(t*3)));sparks(110,hit,(0,-.3,bz-.8),glow('cf',MINT,7),5,(3,10),1.0,9,.05);shock(hit,(0,-.4,bz),gm,6,.5)
    # comment bubble
    bb=obj('bub');wh=mat('bw','#fffaf0',.7,emit=.42);nv=mat('bn','#1c2368',.7);anim(bb,loc=lambda t:(.0,-.25,Z+4.62),rot=lambda t:(0,.02*math.sin(t*4),-.03),scale=lambda t:0 if t<c-.02 else back(seg(t,c-.02,c+.28),2.2));obj('bbb',rbox('bbb',6.3,.6,1.5,.14,5,.55),bb,wh);tr=obj('tr',mesh('tr',[(-.4,-.25,-.6),(.35,-.25,-.6),(-.55,-.25,-1.25),(-.4,.25,-.6),(.35,.25,-.6),(-.55,.25,-1.25)],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)],False),bb,wh)
    LT=text('SEEKHNA HAI',.74,nv,z=-.26,y=-.33,ext=.04,bev=.006,track=.045,parent=bb)
    for o,p,i in LT:anim(o,scale=lambda t,a=c+.42+.065*i:0 if t<a else back(seg(t,a,a+.14),3))
    cp=path([(0,(-1.0,-8.0,1.0)),(L+.05,(-.6,-7.0,.75)),(q+.5,(.5,-6.4,2.2)),(f-.1,(.2,-9.6,2.7)),(hit,(0,-11.4,3.5)),(e,(.4,-11.6,3.7)),(D-.35,(.1,-10.9,3.7)),(D,(0,-9.6,3.6))]);lk=path([(0,(0,0,2.4)),(L+.05,(0,0,1.15)),(q+.5,(0,0,2.15)),(f-.1,(0,0,3.0)),(hit,(0,0,3.55)),(e,(0,0,3.6)),(D,(0,0,3.6))])
    cam=camera(lambda t:tuple(cp(t)+V((0,0,Z))+shk(t,[L,hit],.26,7)),lambda t:tuple(lk(t)+V((0,0,Z))),lambda t:mix(26,29,eio(seg(t,f-.4,hit))),roll=lambda t:.10*(1-seg(t,L,1.2))+.02*math.sin(t*2));camlight(cam,620);area((5,-4,Z+7),(0,0,Z+3),700,3,'#ff9a5a');hazeall(d0=30,d1=300)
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
