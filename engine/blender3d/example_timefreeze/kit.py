from lib3d import *
import lib3d
from functools import lru_cache
pi=math.pi;TAU=2*pi;V=Vector
src=open(HERE+'/upi_help.py').read();exec(src,globals())
HZ,PINK,TOP='#ff9560','#d8508c','#241a63'
def sky(k=.9,bs=1.05,hz=HZ,mid=PINK,top=TOP):
    w=bpy.context.scene.world;nt=w.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Background'];b.name='bgA'
    tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0]);r=N('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=.0;e[0].color=(*lin(hz),1);e[1].position=.75;e[1].color=(*lin(top),1);m=e.new(.26);m.color=(*lin(mid),1);h=e.new(.05);h.color=(*lin(hz),1)
    L(sp.outputs[2],r.inputs[0]);L(r.outputs[0],b.inputs[0]);bake(nt,'nodes["bgA"].inputs[1].default_value',bs if callable(bs) else (lambda t:bs),1)
    b2=N('ShaderNodeBackground');L(r.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=k;lp=N('ShaderNodeLightPath');mx=N('ShaderNodeMixShader');L(lp.outputs['Is Camera Ray'],mx.inputs[0]);L(b2.outputs[0],mx.inputs[1]);L(b.outputs[0],mx.inputs[2]);L(mx.outputs[0],[n for n in nt.nodes if n.type=='OUTPUT_WORLD'][0].inputs[0])
def ma(nt,op,a,b=None,c=None):
    n=nt.nodes.new('ShaderNodeMath');n.operation=op
    for i,q in enumerate((a,b,c)):
        if q is None:continue
        if isinstance(q,(int,float)):n.inputs[i].default_value=q
        else:nt.links.new(q,n.inputs[i])
    return n.outputs[0]
def facade(name,wall,pw=1.5,ph=1.9,lit=.42,e=3.2):
    """windows from world position: glass, random lit rooms"""
    m=mat(name,wall,.55);nt=m.node_tree;L=nt.links.new;N=nt.nodes.new;b=bsdf(m);g=N('ShaderNodeNewGeometry');p=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],p.inputs[0]);q=N('ShaderNodeSeparateXYZ');L(g.outputs['True Normal'],q.inputs[0])
    sx=ma(nt,'GREATER_THAN',ma(nt,'ABSOLUTE',q.outputs[0]),.5);side=ma(nt,'LESS_THAN',ma(nt,'ABSOLUTE',q.outputs[2]),.5)
    u=ma(nt,'ADD',ma(nt,'MULTIPLY',p.outputs[1],sx),ma(nt,'MULTIPLY',p.outputs[0],ma(nt,'SUBTRACT',1,sx)));u=ma(nt,'DIVIDE',u,pw);v=ma(nt,'DIVIDE',p.outputs[2],ph)
    inn=lambda x,a,c:ma(nt,'MULTIPLY',ma(nt,'GREATER_THAN',ma(nt,'FRACT',x),a),ma(nt,'LESS_THAN',ma(nt,'FRACT',x),c))
    win=ma(nt,'MULTIPLY',ma(nt,'MULTIPLY',inn(u,.13,.87),inn(v,.2,.86)),side);oi=N('ShaderNodeObjectInfo');cx=N('ShaderNodeCombineXYZ');L(ma(nt,'FLOOR',u),cx.inputs[0]);L(ma(nt,'FLOOR',v),cx.inputs[1]);L(ma(nt,'MULTIPLY',oi.outputs['Random'],99.),cx.inputs[2])
    wn=N('ShaderNodeTexWhiteNoise');wn.noise_dimensions='3D';L(cx.outputs[0],wn.inputs['Vector']);on=ma(nt,'MULTIPLY',win,ma(nt,'LESS_THAN',wn.outputs['Value'],lit))
    r=N('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';el=r.color_ramp.elements;el[0].color=(*lin('#ffb44d'),1);el[1].position=.55;el[1].color=(*lin('#ffe0a6'),1);z=el.new(.82);z.color=(*lin('#7fe3ff'),1);z=el.new(.93);z.color=(*lin('#ff7aa8'),1);sc=N('ShaderNodeSeparateColor');L(wn.outputs['Color'],sc.inputs[0]);L(sc.outputs[1],r.inputs[0])
    mx=N('ShaderNodeMix');mx.data_type='RGBA';L(win,mx.inputs['Factor']);mx.inputs[6].default_value=(*lin(wall),1);mx.inputs[7].default_value=(*lin('#1b2150'),1);L(mx.outputs[2],b.inputs['Base Color'])
    L(ma(nt,'SUBTRACT',.55,ma(nt,'MULTIPLY',win,.45)),b.inputs['Roughness']);L(ma(nt,'MULTIPLY',win,.55),b.inputs['Metallic']);L(r.outputs[0],b.inputs['Emission Color']);L(ma(nt,'MULTIPLY',on,ma(nt,'ADD',ma(nt,'MULTIPLY',sc.outputs[2],e),.6)),b.inputs['Emission Strength']);return m
def outnode(m):
    o=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'][0];return o,o.inputs[0].links[0].from_socket
def hazeall(col=HZ,d0=25,d1=330,mx=.93,skip=()):
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('nh') or m in skip:continue
        nt=m.node_tree
        try:o,s=outnode(m)
        except Exception:continue
        cd=nt.nodes.new('ShaderNodeCameraData');f=ma(nt,'SUBTRACT',1,ma(nt,'EXPONENT',ma(nt,'DIVIDE',ma(nt,'MAXIMUM',ma(nt,'SUBTRACT',cd.outputs['View Distance'],d0),0),-d1/2.6)));f=ma(nt,'MULTIPLY',f,mx)
        em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin(col),1);em.inputs[1].default_value=.92;x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(f,x.inputs[0]);nt.links.new(s,x.inputs[1]);nt.links.new(em.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0])
def wireall(center,rad,inv=False,skip=(),line=.022):
    """sphere of radius rad(t): inside it everything is wireframe (inv: outside)"""
    g=bpy.data.node_groups.new('WF','ShaderNodeTree');g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader');g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader');N=g.nodes.new;L=g.links.new;i=N('NodeGroupInput');o=N('NodeGroupOutput')
    geo=N('ShaderNodeNewGeometry');vm=N('ShaderNodeVectorMath');vm.operation='DISTANCE';L(geo.outputs['Position'],vm.inputs[0]);vm.inputs[1].default_value=center;r=N('ShaderNodeValue');r.name='rad';bake(g,'nodes["rad"].outputs[0].default_value',rad,1)
    d=vm.outputs['Value'];f=ma(g,'LESS_THAN',d,r.outputs[0]) if not inv else ma(g,'GREATER_THAN',d,r.outputs[0]);edge=ma(g,'LESS_THAN',ma(g,'ABSOLUTE',ma(g,'SUBTRACT',d,r.outputs[0])),.35)
    cd=N('ShaderNodeCameraData');w=N('ShaderNodeWireframe');w.use_pixel_size=False;L(ma(g,'ADD',.008,ma(g,'MULTIPLY',cd.outputs['View Distance'],line/14)),w.inputs[0]);
    def em(c,k):
        e=N('ShaderNodeEmission');e.inputs[0].default_value=(*lin(c),1);e.inputs[1].default_value=k;return e.outputs[0]
    def mx(f,a,b):
        x=N('ShaderNodeMixShader');L(f,x.inputs[0]);L(a,x.inputs[1]);L(b,x.inputs[2]);return x.outputs[0]
    fade=ma(g,'MULTIPLY',w.outputs[0],ma(g,'EXPONENT',ma(g,'DIVIDE',cd.outputs['View Distance'],-90.)))
    L(mx(edge,mx(f,i.outputs[0],mx(fade,em('#0b0d2a',1),em(MINT,1.5))),em('#d9fff0',4)),o.inputs[0])
    for m in bpy.data.materials:
        if not m.use_nodes or m.get('nw') or m in skip:continue
        try:q,s=outnode(m)
        except Exception:continue
        x=m.node_tree.nodes.new('ShaderNodeGroup');x.node_tree=g;m.node_tree.links.new(s,x.inputs[0]);m.node_tree.links.new(x.outputs[0],q.inputs[0])
def animM(o,fn,scale=None):
    pv=[None];c=lru_cache(None)(lambda t:fn(t));o.rotation_mode='QUATERNION'
    def q(t):
        k=c(t).to_quaternion()
        if pv[0] and k.dot(pv[0])<0:k.negate()
        pv[0]=k;return tuple(k)
    bake(o,'location',lambda t:tuple(c(t).to_translation()),3);bake(o,'rotation_quaternion',q,4)
    if scale:anim(o,scale=scale)
def orient(f,u):
    Y=-V(f).normalized();u=V(u);Z=(u-Y*u.dot(Y)).normalized();X=Y.cross(Z);return Matrix((X,Y,Z)).transposed()
def sph(name,r,n=20,k=1.):return lathe(name,[(r*math.sin(pi*q/n),-r*k*math.cos(pi*q/n)) for q in range(n+1)],n*2)
def gridcube():
    """unit cube, base at z=0, subdivided so the wireframe looks good"""
    v=[];f=[]
    def face(o,a,b,na,nb):
        s=len(v)
        for i in range(na+1):
            for j in range(nb+1):v.append(tuple(o[k]+a[k]*i/na+b[k]*j/nb for k in range(3)))
        for i in range(na):
            for j in range(nb):p=s+i*(nb+1)+j;f.append((p,p+nb+1,p+nb+2,p+1))
    h=.5;face((-h,-h,0),(1,0,0),(0,0,1),4,12);face((h,-h,0),(0,1,0),(0,0,1),4,12);face((h,h,0),(-1,0,0),(0,0,1),4,12);face((-h,h,0),(0,-1,0),(0,0,1),4,12);face((-h,-h,1),(1,0,0),(0,1,0),4,4);return mesh('bld',v,f,False)
def city(y0=-60,y1=330,half=10,seed=4,grow=None,cars=True,sun=True,rows=3,sunpos=(0,640,46)):
    R=random.Random(seed);W=[facade('f%d'%i,c,pw,ph,l) for i,(c,pw,ph,l) in enumerate((('#5b4a86',1.5,1.9,.40),('#a35d6c',1.9,2.1,.34),('#30427c',1.2,1.7,.5),('#8a5a4a',2.3,1.9,.36),('#d9b28c',1.7,2.2,.28)))];cube=gridcube();trim=mat('trim','#2a2450',.5);cap=mat('cap','#c98a6a',.6);red=glow('redl','#ff3b3f',9);tank=mat('tank','#20233c',.4);ledge=rbox('lg',1,1,1,.04,2);tk=lathe('tk',[(0,0),(1,0),(1,1.5),(.8,1.8),(.3,1.9),(0,1.9)],20)
    for sd in(-1,1):
        x=half
        for r in range(rows):
            y=y0+R.uniform(-6,0);wd=13+4*r
            while y<y1:
                d=R.uniform(9,16);hh=R.uniform(26,50)+r*17+(R.random()<.18)*24;cx=sd*(x+wd/2);cy=y+d/2;w2=wd-R.uniform(0,.8);d2=d-R.uniform(.3,1.4);mt=R.choice(W);g=(lambda t:1.) if not grow else grow(cy,R.random())
                h=obj('B');h.location=(cx+sd*(wd-w2)/2,cy,0)
                if grow:anim(h,scale=lambda t,g=g:(1,1,max(.001,g(t))))
                o=obj('b',cube,h);o.scale=(w2,d2,hh);o.data=cube
                if not cube.materials:cube.materials.append(W[0])
                o.material_slots[0].link='OBJECT';o.material_slots[0].material=mt
                for z in([hh] if r else [hh,R.uniform(3,6),hh*R.uniform(.5,.8)]):
                    q=obj('l',ledge,h);q.scale=(w2+.7,d2+.5,.55);q.location=(0,0,z);
                    if not ledge.materials:ledge.materials.append(trim)
                if r<2:
                    q=obj('u',ledge,h);q.scale=(w2*.5,d2*.45,R.uniform(2,5));q.location=(R.uniform(-1,1),0,hh+1.5)
                    if R.random()<.5:q=obj('tk',tk,h,None);q.location=(-sd*w2*.25,d2*.2,hh+.2);tk.materials.append(tank) if not tk.materials else None
                    if R.random()<.5:
                        q=obj('an',ledge,h);q.scale=(.12,.12,9);q.location=(w2*.2,0,hh+5);q=obj('rl',sph('rl',.32,8),h,red);q.location=(w2*.2,0,hh+9.6)
                if r==0 and R.random()<.55:
                    n=glow('sg%d'%R.randrange(10**6),R.choice(('#ff4f9a','#45e6ff',MINT,'#ffc21f','#ff6a2b')),4.5);bh=R.uniform(4,9);q=obj('sg',rbox('sg',.35,1.5,bh,.1,2),h,n);q.location=(-sd*(w2/2+.8),R.uniform(-d2/3,d2/3),R.uniform(8,20))
                    for k in range(int(bh/1.6)):q2=obj('sq',rbox('sq',.1,.8,.8,.03,1),q,trim);q2.location=(-.2,0,(k+.5)*1.6-bh/2+.2);q3=obj('sq',q2.data,q);q3.location=(.2,0,q2.location.z)
                y+=d
            x+=wd+(5 if r else 1)
    rd=obj('road',mesh('road',[(-90,y0-60,0),(90,y0-60,0),(90,y1+400,0),(-90,y1+400,0)],[(0,1,2,3)],False),None,mat('road','#241c46',.28,.1,coat=.4));ln=glow('lane','#ffe3b0',1.6);lb=rbox('ln',.22,3.2,.03,.01,1);lb.materials.append(ln)
    for k in range(int((y1-y0)/8)):
        for x in(-3.3,3.3):o=obj('ln',lb);o.location=(x,y0+k*8,.03)
    wk=obj('wk');[setattr(obj('wk',rbox('wk',2.4,y1-y0,.3,.05,1),None,trim),'location',(s*(half-1.1),(y0+y1)/2,.15)) for s in(-1,1)]
    if cars:
        cb=rbox('cb',1.7,3.6,.8,.2,2);cc=rbox('cc',1.5,1.8,.7,.2,2);hl=glow('hl','#fff2cf',14);tl=glow('tl','#ff2a2a',10);cm=[mat('c%d'%i,c,.25,.2,coat=.6) for i,c in enumerate(('#f2efe6','#e0a030','#3a5fd0','#c23a4a','#1c1c2c'))];lb2=rbox('lb',.36,.12,.2,.04,1);bm=glow('bm','#ffe9bd',2.2)
        for k in range(54):
            ln_=R.choice((-6,-1.7,1.7,6));dr=1 if ln_>0 else -1;yy=R.uniform(y0,y1);sp=R.uniform(7,13);h=obj('car');h.rotation_euler=(0,0,0 if dr>0 else pi);anim(h,loc=lambda t,x=ln_,yy=yy,s=sp*dr:(x,yy+s*CITYT(t),.62));o=obj('c',cb,h);o.data=cb
            if not cb.materials:cb.materials.append(cm[0])
            if not cc.materials:cc.materials.append(cm[4])
            o.material_slots[0].link='OBJECT';o.material_slots[0].material=R.choice(cm);o=obj('c',cc,h);o.location=(0,-.1,.65)
            for s in(-1,1):a=obj('h',lb2.copy(),h,hl);a.location=(s*.55,1.82,.05);a=obj('h',lb2.copy(),h,tl);a.location=(s*.55,-1.82,.1)
    if sun:
        sm=glow('sun','#ffd48a',5.5);sm['nh']=1;o=obj('sun',sph('sun',46,32),None,sm);o.location=sunpos;l=bpy.data.lights.new('sl','SUN');l.color=lin('#ffb27a');l.energy=4.2;l.angle=.03;a=obj('sl',l);a.rotation_euler=V((.10,-1,-.27)).to_track_quat('-Z','Y').to_euler();l=bpy.data.lights.new('s2','SUN');l.color=lin('#8f7bff');l.energy=1.1;l.use_shadow=False;a=obj('s2',l);a.rotation_euler=V((-.3,1,-.6)).to_track_quat('-Z','Y').to_euler()
CITYT=lambda t:t
def remap(keys):
    """keys [(t,rate)] -> tau(t)"""
    n=2400;T1=keys[-1][0]+1;v=[0.];
    def rt(t):
        if t<=keys[0][0]:return keys[0][1]
        for (a,x),(b,y) in zip(keys,keys[1:]):
            if t<=b:return mix(x,y,eio(seg(t,a,b)))
        return keys[-1][1]
    for i in range(n):v.append(v[-1]+rt((i+.5)*T1/n)*T1/n)
    def f(t):
        if t<=0:return t*keys[0][1]
        q=t/T1*n;i=min(n-1,int(q));return v[i]+(v[i+1]-v[i])*(q-i)
    return f
def caps(name,r,L,r2=None):
    r2=r2 or r;p=[(0,-r)]+[(r*math.sin(a),-r*math.cos(a)) for a in(.4,.8,1.2,pi/2)]+[(r2*math.sin(a),L-r2*math.cos(a)) for a in(pi/2,1.95,2.35,2.75)]+[(0,L+r2)];return lathe(name,p,28)
def ik(S,H,a,b,pole):
    d=H-S;l=max(.05,min(a+b-.004,d.length));u=d.normalized();x=(a*a-b*b+l*l)/(2*l);h=math.sqrt(max(0,a*a-x*x));p=pole-u*pole.dot(u);p=p.normalized() if p.length>1e-4 else V((0,1,0));return S+u*x+p*h,S+u*l
def zto(p,d):q=V(d).to_track_quat('Z','Y');return Matrix.Translation(p)@q.to_matrix().to_4x4()
SH={-1:V((-.60,0,.30)),1:V((.60,0,.30))};HP={-1:V((-.27,0,-.42)),1:V((.27,0,-.42))};UA,FA,TH,SN=.52,.50,.46,.50
class Hero:
    """TechniBaba's own robot. root(t)->4x4 (front -Y, up +Z); pose(t)->{'hl','hr','fl','fr'} local targets; T=sim time; scarf is a verlet chain"""
    def __init__(s,root,pose,T=lambda t:t,look=lambda t:(0,0),blink=(),squint=lambda t:0,wind=(0,0,0),grav=7.,floor=None,smile=lambda t:0):
        root=lru_cache(None)(root);pose=lru_cache(None)(pose);s.root=root;s.pose=pose;h=obj('hero');s.h=h;animM(h,root)
        wh=mat('hw','#fff1d8',.24,coat=.8);nv=mat('hn','#232a72',.3,.2,coat=.6);og=mat('ho','#ff7a1a',.55,sss=.0);dk=mat('hd','#0a0c1e',.08,coat=1.);mg=glow('hm','#6dffce',7);jt=mat('hj','#8d95b8',.28,.6)
        o=obj('torso',rbox('to',1.02,.76,1.0,.30,6),h,wh);o=obj('belt',rbox('be',.98,.74,.20,.09,3),h,nv);o.location=(0,0,-.42);o=obj('chest',lathe('ch',[(0,-.03),(.17,-.03),(.2,0),(.2,.06)],32),h,mg);o.rotation_euler=(pi/2,0,0);o.location=(0,-.375,.08);o=obj('pack',rbox('pk',.7,.32,.7,.12,4),h,nv);o.location=(0,.46,.08);[setattr(obj('jet',lathe('je',[(.0,0),(.1,0),(.14,-.18),(.1,-.18)],20),h,jt),'location',(x,.5,-.28)) for x in(-.18,.18)]
        hd=obj('head',None,h);hd.location=(0,0,.98);bake(hd,'rotation_euler',lambda t:(look(t)[1],0,look(t)[0]),3);s.hd=hd;obj('skull',rbox('sk',1.24,1.0,.92,.33,7),hd,wh);o=obj('scr',rbox('sc',1.0,.12,.64,.05,3,.24),hd,dk);o.location=(0,-.47,0)
        for x in(-1,1):
            e=obj('eye',rbox('ey',.15,.05,.30,.02,2,.072),hd,mg);e.location=(x*.21,-.545,.02);anim(e,scale=lambda t,x=x:(1,1,max(.08,(1-.55*squint(t))*(1-max([0]+[1-abs(t-b)/.07 for b in blink if abs(t-b)<.07])))))
            c=obj('ear',lathe('ea',[(0,.12),(.2,.12),(.25,.06),(.25,-.04),(0,-.04)],32),hd,nv);c.rotation_euler=(0,x*pi/2,0);c.location=(x*.63,0,0);c=obj('er',lathe('eb',[(0,.14),(.09,.14),(.09,.1)],24),hd,mg);c.rotation_euler=(0,x*pi/2,0);c.location=(x*.63,0,0)
        mo=curve('mo',[(.12*math.cos(a),-.55,-.13+.08*math.sin(a)) for a in [pi+pi*k/10 for k in range(11)]],.017,False,hd,mg)
        jd=obj('juda',sph('ju',.24,14,.85),hd,og);jd.location=(0,.05,.60);torus(.17,.05,nv,hd,40).rotation_euler=(pi/2,0,0);bpy.context.scene.collection.objects[-1].location=(0,.05,.47)
        n=torus(.40,.15,og,h,48);n.rotation_euler=(pi/2-.12,0,0);n.scale=(1,1,1.02);n.location=(0,-.02,.52)
        cu,cf,ct,cs=caps('ua',.13,UA),caps('fa',.15,FA,.19),caps('th',.15,TH),caps('sn',.17,SN,.22);gl=sph('gl',.235,14);bt=rbox('bt',.40,.66,.32,.13,4);so=rbox('so',.34,.58,.08,.03,2)
        for sd,hk,fk in((-1,'hl','fl'),(1,'hr','fr')):
            J=lru_cache(None)(lambda t,sd=sd,k=hk:ik(SH[sd],V(pose(t)[k]),UA,FA,V((sd*.9,.7,-.5))));K=lru_cache(None)(lambda t,sd=sd,k=fk:ik(HP[sd],V(pose(t)[k]),TH,SN,V((sd*.25,-1,.25))))
            for nm,me,mt,fn in(('ua',cu,jt,lambda t,J=J,sd=sd:zto(SH[sd],J(t)[0]-SH[sd])),('fa',cf,wh,lambda t,J=J:zto(J(t)[0],J(t)[1]-J(t)[0])),('gl',gl,og,lambda t,J=J:Matrix.Translation(J(t)[1])),('th',ct,jt,lambda t,K=K,sd=sd:zto(HP[sd],K(t)[0]-HP[sd])),('sn',cs,wh,lambda t,K=K:zto(K(t)[0],K(t)[1]-K(t)[0]))):
                o=obj(nm,me.copy(),h,mt);animM(o,fn)
            def ft(t,K=K):
                a,b=K(t);d=(b-a).normalized();z=(-d).lerp(V((0,0,1)),.35*(pose(t).get('flat',0)>0)+0 if not pose(t).get('flat') else .97).normalized();f=V((0,-1,0));f=(f-z*f.dot(z));f=f.normalized() if f.length>.05 else V((0,0,-1));M=orient(f,z).to_4x4();M.translation=b+d*.10*(1-.9*bool(pose(t).get('flat')))-V((0,0,.06))*bool(pose(t).get('flat'));return M
            o=obj('boot',bt,h,nv);animM(o,ft);z=obj('sole',so,o,mg);z.location=(0,-.03,-.16);p=obj('shp',sph('shp',.2,12),h,nv);p.location=SH[sd]
        # scarf: two verlet tails
        for sd,nn,sg in((-1,15,.20),(1,12,.19)):
            at=V((sd*.16,.38,.50));P=[root(-1/FPS)@(at+V((0,k*sg,0))) for k in range(nn)];Q=[p.copy() for p in P];fr=list(range(C.f0-1,C.f1+2));REC=[];tp=T(fr[0]/FPS)
            for f in [fr[0]]*18+fr:
                t=f/FPS;t0=max(fr[0],f-1)/FPS;M0,M1=root(t0),root(t);dT=max(T(t)-T(t0),0) if f>fr[0] else 1/30;m=max(1,min(24,math.ceil(dT/(1/300))));dt=dT/m
                for q in range(m):
                    u=(q+1)/m;A=(M0@at).lerp(M1@at,u);ts=T(t0)+dT*u
                    for k in range(1,nn):
                        vel=(P[k]-Q[k])*(1-min(.5,5.5*dt));Q[k]=P[k].copy();fl=9*math.sin(ts*17-k*.85+sd)+6*math.sin(ts*29-k*1.4);P[k]=P[k]+vel+(V((fl*(k/nn+.25),0,-grav+fl*.8*(k/nn)))+V(wind)*(1+.4*math.sin(ts*7+k*.3)))*dt*dt
                    P[0]=A
                    for it in range(14):
                        for k in range(nn-1):
                            d=P[k+1]-P[k];l=d.length or 1e-6;c=d*((l-sg)/l)
                            if k==0:P[1]-=c
                            else:P[k]+=c*.5;P[k+1]-=c*.5
                    if floor is not None:
                        for k in range(1,nn):P[k].z=max(P[k].z,floor+.05)
                if len(REC)<0:pass
                MI=M1.inverted();pts=[MI@p for p in P];REC.append(pts)
            REC=REC[18:];vv=[]
            def rib(pts,ph):
                o=[]
                for k,p in enumerate(pts):
                    a=pts[min(k+1,nn-1)]-pts[max(k-1,0)];x=V((1,0,0));x=x-a*(x.dot(a)/max(a.length_squared,1e-6));x=x.normalized() if x.length>.05 else V((0,0,1));y=a.cross(x).normalized() if a.length>1e-5 else V((0,1,0));tw=.35*math.sin(ph*9-k*.5);w=x*math.cos(tw)+y*math.sin(tw);hw=.17+.05*k/nn;nrm=w.cross(a).normalized() if a.length>1e-5 else y;o+=[p-w*hw,p-w*hw*.35+nrm*.05,p+w*hw*.35+nrm*.05,p+w*hw]
                return o
            v0=rib(REC[0],0);me=mesh('gam',[tuple(p) for p in v0],[(4*k+j,4*k+4+j,4*k+5+j,4*k+1+j) for k in range(nn-1) for j in range(3)]);o=obj('gam',me,h,og);ck=mat('hc','#fff3dc',.6)
            me.materials.append(ck);
            for q,pl in enumerate(me.polygons):pl.material_index=1 if (q//3) in(nn-3,nn-5) else 0
            for f,pts in zip(fr,REC):
                kb=o.shape_key_add(name=str(f),from_mix=False);kb.interpolation='KEY_LINEAR';kb.points.foreach_set('co',[c for p in rib(pts,T(f/FPS)) for c in p]) if hasattr(kb,'points') else kb.data.foreach_set('co',[c for p in rib(pts,T(f/FPS)) for c in p])
            sk=me.shape_keys;sk.use_relative=False;fx=[k.frame for k in sk.key_blocks];bake(sk,'eval_time',lambda t:fx[min(len(fx)-1,max(0,round(t*FPS)-fr[0]))],1)
def beam(A,B,on,mt,r=.045,parent=None):
    """cable between two moving points; on(t)->0..1 how far it has shot out"""
    m=lathe('cb',[(1,0),(1,1)],10);o=obj('cb',m,parent,mt);animM(o,lambda t:zto(A(t),(B(t)-A(t))));bake(o,'scale',lambda t:(r if on(t)>.001 else 1e-4,)*2+(max(1e-4,(B(t)-A(t)).length*on(t)),),3);return o
# --------------------------------------------------------------- swing path (sim time)
SP,SV,XA=1.9,24.,4.2
def sw(a):return V((XA*math.cos(pi*a/SP),SV*a+2.6*math.sin(TAU*a/SP),19-7.*math.cos(TAU*a/SP)))
def swv(a):return (sw(a+.004)-sw(a-.004))/.008
def anch(k):return V((10.*(1 if k%2==0 else -1),SV*k*SP+7,41.))
def kph(a):k=round(a/SP);return k,a/SP-k
A0,A1=-.33,.29
def ron(a,k):
    p=a/SP-k;return 0 if p<A0-.045 or p>A1 else cl((p-(A0-.045))/.045)
def grip(a):k,p=kph(a);return eio(seg(p,A0-.06,A0+.02))*(1-eio(seg(p,A1-.02,A1+.09)))
def swroot(a,flip=()):
    k,p=kph(a);P=sw(a);v=swv(a);g=grip(a);u=V((0,0,1)).lerp((anch(k)-P).normalized(),.8*g);f=(v.normalized()+V((0,0,-.10)));M=orient(f,u).to_4x4()
    for a0,a1,n in flip:M=M@Matrix.Rotation(TAU*n*eio(seg(a,a0,a1)),4,'X')
    M.translation=P;return M
def swpose(a,M):
    k,p=kph(a);g=grip(a);sd=1 if k%2==0 else -1;MI=M.inverted();up=(MI@anch(k)).normalized();R={}
    for q,hk in((-1,'hl'),(1,'hr')):
        free=V((q*(1.0+.1*math.sin(a*5)),.62,-.10+.25*math.sin(a*4+q)));wsd=q*-1 if True else q
        # local X is mirrored when he flies along +y: world right = local left
        R[hk]=free
    hk='hl' if sd>0 else 'hr';s0=SH[-1 if sd>0 else 1];R[hk]=R[hk].lerp(s0+up*1.0,g)
    rise=eio(seg(p,-.12,.22))*g;tuck=math.exp(-((abs(p)-.5)/.13)**2)
    for q,fk in((-1,'fl'),(1,'fr')):
        base=V((q*.30,.45+q*.16,-1.12));fw=V((q*.34,-.72-q*.14,-.80));tk=V((q*.34,-.52,-.52+.1*q));R[fk]=base.lerp(fw,rise).lerp(tk,tuck)
    return R
