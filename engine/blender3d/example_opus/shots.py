import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d
def setup(name,dur):
    s=reset(name);C.f0=0;C.f1=round(dur*FPS)-1;s.frame_start=0;s.frame_end=C.f1;lib3d._F.clear();lib3d._G.clear();return s
def mth(nt,op,a,b):
    n=nt.nodes.new('ShaderNodeMath');n.operation=op;nt.links.new(a,n.inputs[0]);n.inputs[1].default_value=b;return n.outputs[0]
def face(m,fn):
    nt=m.node_tree;lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;nt.links.new(fn(nt,lw.outputs['Facing']),bsdf(m).inputs['Alpha'])
def pop(L,t0,step=.045,s0=.0,drop=2.2):
    for o,p,i in L:
        a=t0+i*step
        anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]-drop*(1-back(seg(t,a,a+.42),1.6))),rot=lambda t,a=a:((1-eo(seg(t,a,a+.45)))*1.1,0,0),scale=lambda t,a=a:0 if t<a else 1)

# ---------------------------------------------------------------- S1 coin slam: "KISI NE EDIT NAHI KI"
def s1(D):
    setup('s1',D);hit=.8
    world(lambda t:mix(lin(INK),lin('#f7a81b'),eo(seg(t,hit,hit+.12))),lambda t:.25+.75*seg(t,hit,hit+.12))
    tm=mat('tile','#e8890c',.24,.55,coat=.4);wv=lambda t,x,y:ripple(t,x,y,hit,0,0,1.15,10,2.6,2.3)-6*(1-seg(t,hit-.03,hit+.02))
    tiles(16,24,.9,tm,0,6,0,wv)
    c=coin(5.2);R=.24*5.2
    def cl_(t):
        if t<.5:return (0,-6.2+.5*t,5.1+.1*math.sin(t*3))
        if t<hit:k=seg(t,.5,hit);return mix((0,-5.95,5.2),(0,0,R),k**2.2) if k<1 else (0,0,R)
        u=t-hit;b=abs(math.sin(u*5.2))*1.5*math.exp(-u*2.6);return (0,mix(0,1.2,eo(seg(u,.1,.8))),R+b+mix(0,5.35,eio(seg(u,.25,.95))))
    anim(c,loc=cl_,rot=lambda t:(.12*math.sin(t*2),0,-6.283*(1-eo(seg(t,-.5,.45)))*.5+(eio(seg(t,.5,1.2))*6.283)+.25*math.sin(max(0,t-1.4)*1.6)))
    navy=mat('nv',NAVY,.25,coat=.5);cr=mat('cr',CREAM,.3,coat=.5);rd=mat('rd',RED,.28,coat=.6)
    pop(text('KISI NE',1.5,cr,z=3.75,y=.2,ext=.2,bev=.05),hit+.14)
    pop(text('EDIT',2.55,rd,z=1.75,y=0,ext=.28,bev=.06),hit+.6)
    pop(text('NAHI KI',1.42,cr,z=.45,y=-.5,ext=.2,bev=.05),hit+.98)
    sparks(70,hit,(0,0,.4),mat('sp','#ffe9b0',.4,emit=6),3,(5,13))
    area((-5,-7,9),(0,0,3),lambda t:mix(1300,2100,seg(t,hit,hit+.1)),5);area((6,-4,3),(0,0,3),lambda t:mix(900,700,seg(t,hit,hit+.1)),3,MINT);area((0,7,10),(0,0,3),1500,6,'#ffd9a0')
    shake=lambda t:.35*math.exp(-6*max(0,t-hit))*(t>hit)
    camera(lambda t:(.0+shake(t)*math.sin(t*70),mix(-11.2,-15.2,eo(seg(t,hit-.25,hit+.4)))+.25*max(0,t-1.6),mix(5.1,4.6,seg(t,.6,1.1))+shake(t)*math.cos(t*61)),lambda t:(0,0,mix(5.1,3.75,eio(seg(t,.5,1.05)))),46)

# ---------------------------------------------------------------- S2 OPUS 5.6
def s2(D):
    setup('s2',D);world('#2b1a8f',.9)
    tm=mat('tile','#3b2bd0',.2,.6,coat=.5);hits=[.12,.9,1.62]
    tiles(20,34,.9,tm,0,1.5,0,lambda t,x,y:sum(ripple(t,x,y,h,0,-1,.6,10,2.6,2.8) for h in hits)+.10*math.sin(x*.9+t*2)*math.cos(y*.7+t*1.4))
    cr=mat('cr',CREAM,.25,coat=.6);mi=mat('mi',MINT,.22,coat=.6)
    for L,t0 in((text('OPUS',2.55,cr,z=3.1,y=.6,ext=.34,bev=.07),.72),(text('5.6',3.55,mi,z=.05,y=-.4,ext=.42,bev=.08),1.42)):
        for o,p,i in L:
            a=t0+i*.07
            anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]+7*(1-seg(t,a,a+.16)**1.6)+abs(math.sin((t-a-.16)*9))*.35*math.exp(-6*(t-a-.16))*(t>a+.16)),rot=lambda t,a=a,i=i:(0,0,(1-eo(seg(t,a,a+.3)))*.9*(-1)**i),scale=lambda t,a=a:0 if t<a else (1+.13*math.exp(-14*max(0,t-a-.16))*(t>a+.16),1,1-.13*math.exp(-14*max(0,t-a-.16))*(t>a+.16)))
    c=coin(4.2);anim(c,loc=lambda t:(mix(-1.4*(1-t),0,eio(seg(t,.5,.95))),mix(-8.2,.3,eio(seg(t,.5,.95))),mix(3.4,6.75,eio(seg(t,.5,.95)))+.12*math.sin(t*3)),rot=lambda t:(0,0,6.283*(1-eo(seg(t,-.1,.6)))+6.283*eio(seg(t,.5,1.1))+.3*math.sin(t*2)))
    sparks(40,1.6,(0,-.6,.2),mat('sp',MINT,.4,emit=5),5,(3,9))
    area((-6,-8,9),(0,0,3),1900,5);area((6,-3,4),(0,0,2),1100,4,'#ff7ab8');area((0,8,9),(0,0,3),1800,7,'#8fb4ff')
    camera(lambda t:(mix(-3.2,2.4,eio(seg(t,0,D))),-15.6+1.2*t/D,mix(2.2,4.4,eio(seg(t,0,D)))),lambda t:(0,0,3.9),38)

# ---------------------------------------------------------------- S3 code
CODE=[('import bpy','r'),('chai = lathe(GLASS)','w'),('chai.fill = .82','m'),('for f in frames:','r'),('  steam.rise(f)','w'),('  camera.orbit(f)','w'),('sun.energy = 1900','m'),('def garam(chai):','r'),('  return "wah"','y'),('coin.slam(t=1.1)','w'),('tiles.ripple(9.0)','m'),('letters.pop(.045)','w'),('phone.screens(6)','m'),('render(1080, 1920)','r'),('# no template','g'),('fps = 30','w'),('video.save()','y')]
def s3(D):
    setup('s3',D);world(INK,.5);ms={k:mat('c'+k,c,.3,coat=.4,emit=e) for k,c,e in(('r','#ff5a5f',.9),('w',CREAM,.55),('m',MINT,.7),('y',YEL,.8),('g','#7d7aa8',.6))}
    out=D-.55;tgt=(0,2,5.2)
    for i,(s,k) in enumerate(CODE):
        z=9.6-i*.78;t0=-.35+i*.07;xx=-3.7;n=len(s)
        for o,p,j in text(s,.62,ms[k],x=xx,z=z,y=0,ext=.09,bev=.02,w='800',align='l',track=.015):
            a=t0+j*.028;dx=((i*37+j*17)%19/19-.5)
            def lo(t,p=p,a=a,dx=dx):
                q=(p[0],p[1]-9*(1-eo(seg(t,a,a+.4)))+.18*math.sin(t*2.4+p[2]*.8+p[0]*.5),p[2]);k=ei(seg(t,out+dx*.12,out+.42+dx*.12));an=k*5
                r=Vector((q[0]-tgt[0],q[2]-tgt[2]))*(1-k);return (tgt[0]+r.x*math.cos(an)-r.y*math.sin(an),mix(q[1],tgt[1],k),tgt[2]+r.x*math.sin(an)+r.y*math.cos(an))
            anim(o,loc=lo,rot=lambda t,a=a,dx=dx:((1-eo(seg(t,a,a+.5)))*1.6,0,ei(seg(t,out,out+.5))*6*dx),scale=lambda t,a=a:0 if t<a else 1-.85*ei(seg(t,out,out+.5)))
    c=coin(3.6);anim(c,loc=lambda t:mix((3.2+.0*t,-2.6,mix(9.5,2.2,eio(seg(t,0,out)))),tgt,eio(seg(t,out-.1,out+.4))),rot=lambda t:(0,0,t*3.2+ei(seg(t,out,D))*8))
    area((-5,-8,9),(0,0,4),900,4);area((6,-5,2),(0,0,4),700,3,'#7f6bff')
    camera(lambda t:(mix(-5.2,2.2,eio(seg(t,0,out))),mix(-9.5,-15.5,eio(seg(t,0,out)))+6*ei(seg(t,out,D)),mix(7.8,4.6,eio(seg(t,0,out)))),lambda t:(mix(-1.2,0,seg(t,0,out)),0,mix(6.6,4.1,eio(seg(t,0,out)))),36,roll=lambda t:mix(.16,-.02,eio(seg(t,0,out))),focus=lambda t:(0,0,5),fstop=1.6)

# ---------------------------------------------------------------- S4 cutting chai : wire -> model -> light -> chai
def s4(D,cw=1.15,cm=2.0,cl_=2.85,ch=3.9):
    """cw,cm,cl_,ch = cue times: wire drawn by, model, light, chai"""
    setup('s4',D);on=lambda t:eo(seg(t,cl_,cl_+.18));teal='#0f8f83'
    world(lambda t:mix(lin('#05060f'),lin('#0c6b66'),on(t)),lambda t:mix(.25,.8,on(t)))
    wall=mat('wall',teal,.7);cyc(teal,7.5,mt=wall)
    # arch niche
    arch=[(2.95*math.cos(a),2.95*math.sin(a)+4.4) for a in [math.pi*k/40 for k in range(41)]];pts=[(2.95,0)]+arch+[(-2.95,0)]
    v=[(x,7.0,z) for x,z in pts];n=len(pts);ob=obj('arch',mesh('arch',v,[tuple(range(n))],False),None,mat('am','#e8623a',.7))
    curve('archrim',[(x,6.95,z) for x,z in pts],.16,False,None,mat('ar',CREAM,.4))
    st=mat('stool','#c9743a',.45,coat=.2);obj('stool',lathe('st',[(0,1.2),(3.0,1.2),(3.12,1.12),(3.12,.86),(3.0,.78),(2.6,.76),(2.5,0)],72),None,st)
    base=1.2
    fl=lambda a,z:(-.028*(1+math.cos(a*12))*(1 if .35<z<2.75 else 0))
    prof=[(.0,.0),(.88,.0),(.95,.05),(.98,.3)]+[(.98+.40*k/10,.36+2.35*k/10) for k in range(11)]+[(1.42,2.95),(1.46,3.35),(1.43,3.40),(1.38,3.35)]+[(1.34,2.95)]+[(1.30-.40*k/10,2.71-2.3*k/10) for k in range(11)]+[(0,.36)]
    G=lathe('glass',prof,144,fl)
    gl=mat('gl','#eafff8',.05,coat=.6,alpha=.2);face(gl,lambda nt,lw:mth(nt,'ADD',mth(nt,'MULTIPLY',mth(nt,'POWER',lw,2.6),.55),.035));clay=mat('clay','#d9dcea',.6)
    def thr(m,kf):
        nt=m.node_tree;co=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');g=nt.nodes.new('ShaderNodeMath');g.operation='LESS_THAN';va=nt.nodes.new('ShaderNodeValue');va.name='thr'
        nt.links.new(co.outputs['Object'],sp.inputs[0]);nt.links.new(sp.outputs[2],g.inputs[0]);nt.links.new(va.outputs[0],g.inputs[1]);nt.links.new(g.outputs[0],bsdf(m).inputs['Alpha']);bake(nt,'nodes["thr"].outputs[0].default_value',kf,1)
    thr(clay,lambda t:mix(-.1,3.6,eio(seg(t,cw+.1,cm+.15))))
    spin=lambda t:(0,0,.5*t)
    sq=lambda t:1+.08*math.exp(-7*max(0,t-ch))*math.sin(30*max(0,t-ch))
    a=obj('clayglass',G.copy(),None,clay);anim(a,loc=lambda t:(0,0,base),rot=spin,scale=lambda t:1 if cw<t<ch else 0)
    b=obj('realglass',G.copy(),None,gl);anim(b,loc=lambda t:(0,0,base),rot=spin,scale=lambda t:(2-sq(t),2-sq(t),sq(t)) if t>=ch else 0)
    # wireframe lines
    wm=mat('wire',MINT,.4,emit=5);rad=lambda z:.98+.40*cl((z-.36)/2.35) if z<2.71 else 1.42
    wr=obj('wr');anim(wr,loc=lambda t:(0,0,base),rot=spin)
    def draw(o,t0,t1):
        cu=o.data;bake(cu,'bevel_factor_end',lambda t:eio(seg(t,t0,t1)) ,1);bake(cu,'bevel_depth',lambda t:.017*(1-seg(t,cm-.1,cm+.25)) if t>t0 else 0,1)
    for k in range(24):
        an=2*math.pi*k/24;draw(curve('m',[(rad(z)*math.cos(an),rad(z)*math.sin(an),z) for z in [3.38*q/24 for q in range(25)]],.017,False,wr,wm),.05+k*.018,.6+k*.022)
    for k in range(13):
        z=3.38*k/12;draw(curve('h',[(rad(z)*math.cos(q*math.pi/36),rad(z)*math.sin(q*math.pi/36),z) for q in range(73)],.017,False,wr,wm),.15+k*.05,.55+k*.05)
    # tea + bubbles + steam
    tea=mat('tea','#b9520f',.25,coat=.4,emit=.22);tp=[(0,.4)]+[(.90+.36*k/10,.42+2.2*k/10) for k in range(11)]+[(0,2.63)]
    te=obj('tea',lathe('tea',tp,72),None,tea);anim(te,loc=lambda t:(0,0,base+.4*(1-eo(seg(t,ch,ch+.45)))),scale=lambda t:0 if t<ch else (1,1,max(.02,back(seg(t,ch,ch+.5),1.2))))
    fm=mat('foam','#e9b577',.5);R=random.Random(4);fo=obj('foam');anim(fo,loc=lambda t:(0,0,base+2.64*max(.02,back(seg(t,ch,ch+.5),1.2))),scale=lambda t:0 if t<ch+.1 else 1)
    sph=lathe('b',[(math.sin(math.pi*k/8),-math.cos(math.pi*k/8)) for k in range(9)],14)
    for k in range(60):
        an=R.uniform(0,6.283);r=1.2-R.random()**2*.35;s=R.uniform(.03,.085);o=obj('bub',sph,fo,None);
        if not sph.materials:sph.materials.append(fm)
        o.location=(r*math.cos(an),r*math.sin(an),0);o.scale=(s,s,s*.7)
    sm=mat('steam','#ffffff',1,emit=1.1,alpha=.16);nt=sm.node_tree;lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;p1=nt.nodes.new('ShaderNodeMath');p1.operation='SUBTRACT';p1.inputs[0].default_value=1;p2=nt.nodes.new('ShaderNodeMath');p2.operation='POWER';p2.inputs[1].default_value=2.4;p3=nt.nodes.new('ShaderNodeMath');p3.operation='MULTIPLY';p3.inputs[1].default_value=.11;nt.links.new(lw.outputs['Facing'],p1.inputs[1]);nt.links.new(p1.outputs[0],p2.inputs[0]);nt.links.new(p2.outputs[0],p3.inputs[0]);nt.links.new(p3.outputs[0],bsdf(sm).inputs['Alpha'])
    for k in range(5):
        x0=(k-2)*.42
        for f in range(1):
            cu=bpy.data.curves.new('st','CURVE');cu.dimensions='3D';cu.bevel_depth=.26;cu.bevel_resolution=4;s=cu.splines.new('NURBS');s.points.add(9);s.use_endpoint_u=True;s.order_u=4;o=obj('steam',cu,None,sm)
            for q in range(10):s.points[q].co=(x0+.32*math.sin(q*.9+k*1.7),0,q*.36,1);s.points[q].radius=math.sin(math.pi*(q+.3)/9.6)*(.6+.4*q/9)
            anim(o,loc=lambda t,k=k:(.12*math.sin(t*2+k),0,base+2.9+.35*((t*.8+k*.23)%1)),rot=lambda t,k=k:(0,0,t*1.6+k),scale=lambda t,k=k:0 if t<ch+.3 else eo(seg(t,ch+.3+k*.07,ch+1.1+k*.07)))
    # biscuits + brass kettle
    bi=mat('bis','#d99a4e',.6);bm=rbox('bis',1.15,.75,.16,.05,3)
    for k,(x,y,z,r) in enumerate([(1.95,-1.25,base+.09,.35),(2.0,-1.3,base+.26,.62)]):
        o=obj('bis',bm,None,bi);anim(o,loc=lambda t,x=x,y=y,z=z,k=k:(x,y,z+5*(1-seg(t,cl_+.1+k*.12,cl_+.35+k*.12)**1.7)),rot=lambda t,r=r:(0,0,r),scale=lambda t:1 if t>cl_ else 0)
    br=mat('brass','#f2bd55',.32,.85);ke=obj('ket');kp=[(0,0),(.95,0),(1.15,.15),(1.3,.6),(1.2,1.1),(.8,1.42),(.62,1.5),(.62,1.6),(.7,1.62),(.55,1.78),(.12,1.86),(.12,1.98),(.2,2.08),(.1,2.2),(0,2.22)]
    obj('kb',lathe('kb',kp,64),ke,br);curve('sp',[(-1.1,0,.55),(-1.55,0,.8),(-1.75,0,1.2),(-2.05,0,1.45)],.15,False,ke,br);curve('hd',[(1.0*math.cos(q*math.pi/16),0,1.45+1.15*math.sin(q*math.pi/16)) for q in range(17)],.07,False,ke,mat('hdm','#3a1c12',.4))
    anim(ke,loc=lambda t:(-1.75,1.7,base),rot=lambda t:(0,0,-.5),scale=lambda t:1.05*back(seg(t,cl_+.05,cl_+.5)) if t>cl_ else 0)
    c=coin(2.4);anim(c,loc=lambda t:mix((1.55*math.cos(t*7),1.55*math.sin(t*7),base+.3+3.2*cl(t/cw)),(2.15,.9,base+.576),eio(seg(t,cw,cw+.5))),rot=lambda t:(0,0,t*5*(1-seg(t,cw,cw+.6))-.25))
    area((-4.5,-6,9),(0,0,3),lambda t:1700*on(t)+60,3,'#fff0d8');area((5,-5,5),(0,0,3),lambda t:700*on(t)+160*seg(t,cw,cm),4,'#9fd8ff');area((3.5,4.5,8),(0,0,3),lambda t:900*on(t)+320*seg(t,cw,cm),2.5,'#ffc27a')
    pl=bpy.data.lights.new('p','POINT');pl.color=lin(MINT);pl.shadow_soft_size=.6;po=obj('p',pl);po.location=(0,-2.2,3.5);bake(pl,'energy',lambda t:120*(1-on(t))*min(1,t*2),1)
    camera(lambda t:(mix(-3.5,2.6,eio(seg(t,0,D))),mix(-11.5,-14.6,eio(seg(t,0,cl_)))+3.2*eio(seg(t,ch-.1,ch+.7)),mix(5.6,4.7,seg(t,0,D))),lambda t:(0,0,mix(3.1,3.35,seg(t,0,cl_))),50,focus=lambda t:(0,-.8,3.2),fstop=1.4)

# ---------------------------------------------------------------- S5 chai app
def s5(D,cs=2.4):
    setup('s5',D);world('#e0334a',.95);cyc('#e63b4f',26,mt=mat('fl','#e8384c',.35,coat=.2))
    body=rbox('ph',2.62,.26,5.4,.07,3,.42);bm=[mat('b1','#17142e',.25,.3,coat=.6),mat('b2',CREAM,.3,coat=.5),mat('b3',YEL,.3,coat=.5)]
    scr=[imgplane(f'scr{k}',f'{HERE}/ui/ui{k}.png',2.46,5.24,1.0,.36) for k in range(6)]
    def phone(k,loc,rot,sc,m=0):
        h=obj('phone');anim(h,loc,rot,sc);b=obj('b',body,h);
        if not body.materials:body.materials.append(bm[0])
        b.material_slots[0].link='OBJECT';b.material_slots[0].material=bm[m];s=obj('s',scr[k],h);s.location=(0,-.137,0);return h
    H=2.75
    phone(0,lambda t:(0,-1+.0*t,H+7*(1-back(seg(t,0,.45),1.1))+.0),lambda t:(0,0,6.283*(1-eo(seg(t,0,.95)))+.22*math.sin(t*1.8)),lambda t:1)
    cr=mat('cr',CREAM,.25,coat=.6);ye=mat('ye',YEL,.25,coat=.6)
    for o,p,i in text('CHAI',2.75,cr,z=6.1,y=1.2,ext=.35,bev=.07)+text('APP',2.75,ye,z=6.1-0,y=60,ext=.35,bev=.07):
        if p[1]>50:continue
        a=.4+i*.07;anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]+6*(1-back(seg(t,a,a+.4),1.3))),scale=lambda t,a=a:0 if t<a else 1)
    # tap ring
    rm=mat('ring','#ffffff',.4,emit=3);rg=curve('ring',[(math.cos(q*math.pi/24),0,math.sin(q*math.pi/24)) for q in range(48)],.05,True,None,rm)
    tap=1.55;anim(rg,loc=lambda t:(0,-1.5,H-1.95),scale=lambda t:1.9*eo(seg(t,tap,tap+.45)) if tap<t<tap+.45 else 0)
    # rows of phones ripple up
    idx=0
    for r in range(7):
        n=5+r
        for q in range(n):
            x=(q-(n-1)/2)*3.25;y=2.2+r*3.0
            if r==0 and abs(x)<.1:continue
            a=cs+.05*abs(x)*.5+r*.07;idx+=1
            phone((idx*5+r)%6,lambda t,x=x,y=y,a=a:(x,y,H-6.5*(1-back(seg(t,a,a+.45),1.4))+.12*math.sin(t*4+x+y)),lambda t,x=x,a=a:(0,0,-.06*x*.5+(1-eo(seg(t,a,a+.7)))*3),lambda t,a=a:0 if t<a else 1,idx%3)
    for k,s in enumerate((-1,1)):
        phone(1+k,lambda t,s=s:(s*3.1,-.3,H-6.5*(1-back(seg(t,cs-.35,cs+.05),1.4))),lambda t,s=s:(0,0,-s*.28),lambda t:0 if t<cs-.35 else 1,1+k)
    area((-6,-9,12),(0,0,3),2300,6);area((8,-5,6),(0,4,3),1300,5,'#ffb3c7');area((0,14,16),(0,8,2),3500,12,'#ffd9b0')
    camera(lambda t:(mix(-2.6,2.2,eio(seg(t,0,cs)))-2.2*eio(seg(t,cs,D)),mix(-13.5,-15.2,seg(t,.2,1))+4.0*math.sin(math.pi*seg(t,tap-.35,tap+.75))-3.5*eio(seg(t,cs-.1,cs+1)),mix(2.4,3.6,seg(t,0,cs))+6.2*eio(seg(t,cs-.1,cs+1.2))),lambda t:(0,mix(0,3.5,eio(seg(t,cs,cs+1.1))),mix(4.4,3.8,eio(seg(t,cs,cs+1)))-1.2*math.sin(math.pi*seg(t,tap-.35,tap+.75))),40)

# ---------------------------------------------------------------- S6 wall of this video's own frames
def s6(D,br=2.55):
    setup('s6',D);world(INK,.3);R=11;fs=sorted(os.listdir(HERE+'/frames'));ms=[imgplane('f%d'%i,f'{HERE}/frames/{f}',1.42,2.52,1.05,.1) for i,f in enumerate(fs)]
    rnd=random.Random(8);rows=9;cols=17
    for r in range(rows):
        for q in range(cols):
            an=(q-(cols-1)/2)*.142+(.071 if r%2 else 0);z=(r-(rows-1)/2)*2.68;x=R*math.sin(an);y=R*math.cos(an)-R+3.2
            d=Vector((x,y+6,z)).normalized();v=rnd.uniform(9,18);w=[rnd.uniform(-7,7) for _ in range(3)];a=.02*abs(q-8)+.035*abs(r-4);o=obj('fr',ms[(r*7+q*5)%len(ms)])
            def lo(t,x=x,y=y,z=z,d=d,v=v,a=a):
                u=max(0,t-br-.02*abs(z)*.5);k=1-eo(seg(t,a,a+.5));return (x+d.x*v*u*1.1+.0,y+14*k-(v*u*1.2),z+d.z*v*u-2*u*u)
            anim(o,loc=lo,rot=lambda t,an=an,w=w:tuple(w[i]*max(0,t-br)*(.8) +(0,0,-an)[i] for i in range(3)),scale=lambda t,a=a:0 if t<a else back(seg(t,a,a+.4),1.2))
    c=coin(5.);anim(c,loc=lambda t:(0,-2.2-1.6*eio(seg(t,br,D)),0),rot=lambda t:(0,0,6.283*eio(seg(t,br-.45,br+.35))+.35*math.sin(t*2.2)),scale=lambda t:back(seg(t,.35,.75))*(1+.0*t))
    sparks(90,br,(0,-2.2,0),mat('sp',YEL,.4,emit=8),6,(6,15),1.4,2,.05)
    area((-4,-9,5),(0,-2,0),700,3);area((5,-7,-2),(0,-2,0),420,3,MINT)
    camera(lambda t:(mix(-3.2,2.4,eio(seg(t,0,br))),-15+2.6*eio(seg(t,0,br))-2*eo(seg(t,br,br+.5)),mix(-1.6,.8,seg(t,0,br))),lambda t:(0,0,0),40,roll=lambda t:mix(-.10,.05,eio(seg(t,0,br))))

# ---------------------------------------------------------------- S7 bowling: NA TEMPLATE / NA EDITOR
def s7(D,w2=1.95):
    setup('s7',D);world('#ffd9a8',.9);cyc('#ffdcae',12,mt=mat('fl','#ffd7a3',.4,coat=.2));dk=mat('dk',NAVY,.22,coat=.6);rd=mat('rd',RED,.22,coat=.6)
    c=coin(7.6);R=.24*7.6
    def cx(t):
        if t<w2-.02:return mix(-9,9,seg(t,.95,1.65))
        return mix(9,-9,seg(t,w2+1.0,w2+1.62))
    anim(c,loc=lambda t:(cx(t),.0,R),rot=lambda t:(0,cx(t)/R,0))
    rnd=random.Random(2)
    def word(L,t0,dirn,tc):
        for o,p,i in L:
            a=t0+i*.03;th=tc(p[0]);vx,vy,vz=dirn*rnd.uniform(3,7),rnd.uniform(-5.5,-1.5),rnd.uniform(4,9);sp=[rnd.uniform(-7,7) for _ in range(3)]
            def lo(t,p=p,a=a,th=th,vx=vx,vy=vy,vz=vz):
                if t<th:return (p[0],p[1],p[2]+8*(1-seg(t,a,a+.2)**1.5)+abs(math.sin((t-a-.2)*10))*.25*math.exp(-7*max(0,t-a-.2))*(t>a+.2))
                u=t-th;z=p[2]+vz*u-14*u*u;return (p[0]+vx*u,p[1]+vy*u,max(.15,z))
            def ro(t,p=p,th=th,sp=sp,vz=vz):
                u=min(max(0,t-th),(vz+math.sqrt(vz*vz+56*p[2]+.01))/28+.05);return tuple(s*u for s in sp)
            anim(o,loc=lo,rot=ro,scale=lambda t,a=a:0 if t<a else 1)
    word(text('NA',2.6,rd,z=1.75,ext=.35,bev=.07)+text('TEMPLATE',1.38,dk,z=.05,ext=.26,bev=.05),.0,1,lambda x:.95+.7*(x-R*.7+9)/18)
    word(text('NA',2.6,rd,z=2.05,ext=.35,bev=.07)+text('EDITOR',1.85,dk,z=.05,ext=.3,bev=.06),w2,-1,lambda x:w2+1.0+.62*(9-x-R*.7)/18)
    area((-6,-8,11),(0,0,2),1900,4,'#fff1dc');area((7,-5,5),(0,0,2),600,5,'#ffb27a');area((0,2,15),(0,0,2),1200,8)
    camera(lambda t:(mix(-2.2,2.2,eio(seg(t,0,D))),-16.2+1.0*seg(t,0,D),3.3+.2*math.sin(t)),lambda t:(0,0,3.0),39)

# ---------------------------------------------------------------- S8 one prompt + question
def s8(D,ck=1.75,q=2.35):
    setup('s8',D);world('#17a87f',.95);cyc('#1cb088',10,mt=mat('fl','#1cb088',.45));nv=mat('nv',NAVY,.22,coat=.6);cr=mat('cr',CREAM,.25,coat=.6);wh=mat('wh','#ffffff',.3,coat=.5);rd=mat('rd',RED,.22,coat=.6);gr=mat('gr','#5a5880',.5);ye=mat('ye',YEL,.25,coat=.6)
    off=lambda t:ei(seg(t,q-.25,q+.1))
    for o,p,i in text('BAS EK',1.7,cr,z=6.1,ext=.28,bev=.06)+text('PROMPT',1.75,nv,z=4.5,y=-.2,ext=.28,bev=.06):
        a=.05+i*.04+(.18 if p[2]<5 else 0);anim(o,loc=lambda t,p=p,a=a:(p[0],p[1],p[2]+7*(1-back(seg(t,a,a+.38),1.2))+9*off(t)),rot=lambda t,a=a:(0,0,(1-eo(seg(t,a,a+.5)))*1.5),scale=lambda t,a=a:0 if t<a else 1)
    bar=obj('bar');anim(bar,loc=lambda t:(0,-.4,2.75-9*off(t)),rot=lambda t:(1.4*off(t)-.05,0,.05*math.sin(t*2)),scale=lambda t:back(seg(t,.3,.7),1.3)*(1-.05*math.exp(-9*max(0,t-ck))*(t>ck)))
    obj('barb',rbox('bar',7.6,.5,1.55,.1,4,.76),bar,wh);s='ek 3D reel bana do'
    for o,p,i in text(s,.52,gr,x=-3.35,z=-.18,y=-.3,ext=.03,bev=.008,w='700',align='l',track=.0,parent=bar):
        a=.75+i*.05;anim(o,loc=lambda t,p=p:p,scale=lambda t,a=a:0 if t<a else 1)
    c=coin(2.75);anim(c,loc=lambda t:mix((2.95,-.78+.25*math.exp(-14*max(0,t-ck))*(t>ck),2.75),(0,-.6,7.9),eio(seg(t,q-.2,q+.35))),rot=lambda t:(0,0,6.283*eo(seg(t,.4,1.1))+6.283*eio(seg(t,q-.2,q+.6))+.25*math.sin(t*2.4)),scale=lambda t:back(seg(t,.4,.8))*mix(1,2.0,eio(seg(t,q-.2,q+.35))))
    for L,t0 in((text('EDITOR KI',1.22,cr,z=5.35,ext=.22,bev=.05),q),(text('JOB SAFE?',1.18,nv,z=4.0,y=-.1,ext=.22,bev=.05),q+.18)):pop(L,t0,.03,drop=3)
    for k,(w,x,m,m2) in enumerate((('HAAN',-1.95,nv,cr),('NAHI',1.95,rd,cr))):
        h=obj('btn');a=q+.55+k*.18;anim(h,loc=lambda t,x=x:(x,-.8,1.75),rot=lambda t,k=k,a=a:((1-eo(seg(t,a,a+.5)))*2,0,.09*math.sin(t*3+k*3)),scale=lambda t,a=a,k=k:0 if t<a else back(seg(t,a,a+.4),2.2)*(1+.045*math.sin((t-a)*6.283*2+k*3.14)*(t>a+.5)))
        obj('bb',rbox('bb%d'%k,3.5,.6,1.9,.12,4,.6),h,m);text(w,.98,m2,z=-.35,y=-.36,ext=.08,bev=.025,parent=h)
    area((-6,-8,11),(0,0,3),1900,4);area((7,-5,5),(0,0,3),700,5,'#d9fff0');area((0,2,15),(0,0,3),1200,8,'#fff2c4')
    camera(lambda t:(mix(2.6,-1.6,eio(seg(t,0,D))),-16+.8*seg(t,0,D),mix(5.2,4.5,seg(t,0,D))),lambda t:(0,0,4.35),35)

TIM=json.load(open(HERE+'/tim.json')) if os.path.exists(HERE+'/tim.json') else {}
def build(n):
    a=TIM.get(n,{});return globals()[n](**a)
if __name__=='__main__':
    av=sys.argv[sys.argv.index('--')+1:];n=av[0];build(n);s=bpy.context.scene;r=s.render
    if av[1]=='still':
        r.resolution_percentage=int(av[3]) if len(av)>3 else 50;r.image_settings.media_type='IMAGE';r.image_settings.file_format='JPEG';r.image_settings.quality=92
        for f in av[2].split(','):
            s.frame_set(int(f));r.filepath=f'{HERE}/st/{n}_{int(f):03d}.jpg';bpy.ops.render.render(write_still=True)
    elif av[1]=='check':
        for f in (0,s.frame_end//2,s.frame_end):s.frame_set(f)
        print('OK',n,s.frame_end+1,len(bpy.data.objects))
    else:
        r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG';r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.gopsize=15;r.ffmpeg.audio_codec='NONE'
        r.use_file_extension=False;r.filepath=f'{HERE}/out/{n}.mp4';bpy.ops.render.render(animation=True);open(f'{HERE}/out/{n}.done','w').write('1')
