import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
from premium import premium,surface
def M_(n,*a,**k):return bpy.data.materials.get(n) or mat(n,*a,**k)
# ---------------------------------------------------------------- the baby's room (2 units = 1 metre)
def cloth(n,c,c2=None,s=9.,w=.35):
    """woven cloth: fine bump, light passes through it"""
    m=mat(n,c,.9);nt=m.node_tree;L=nt.links.new;b=bsdf(m);tc=nt.nodes.new('ShaderNodeTexCoord')
    a=nt.nodes.new('ShaderNodeTexWave');a.inputs['Scale'].default_value=s*4;b_=nt.nodes.new('ShaderNodeTexWave');b_.bands_direction='Z';b_.inputs['Scale'].default_value=s*4
    for q in(a,b_):L(tc.outputs['Object'],q.inputs['Vector'])
    bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.02;L(ma(nt,'ADD',a.outputs[1],b_.outputs[1]),bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if c2:
        g=nt.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],g.inputs[0]);r=nt.nodes.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*lin(c),1);r.inputs[7].default_value=(*lin(c2),1)
        L(ma(nt,'GREATER_THAN',ma(nt,'SINE',ma(nt,'MULTIPLY',g.outputs[0],s)),.35),r.inputs['Factor']);L(r.outputs[2],b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value=w;b.inputs['Subsurface Radius'].default_value=(1,.6,.4);b.inputs['Subsurface Scale'].default_value=.12;return m
def star(n,r,m,par,loc,d=.07):
    v=[];k=10
    for z in(-d,d):v+=[((r if i%2==0 else r*.45)*math.sin(2*pi*i/k),z,(r if i%2==0 else r*.45)*math.cos(2*pi*i/k)) for i in range(k)]
    f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)];o=obj(n,mesh(n,v,f,False),par,m);o.location=loc;return o
def nursery(night=False):
    w=rough_wall('wl','#8fb8a8','#86b0a0',.7,.10);fl=wood('flr','#8a5a38','#b07a4c',(.35,2.6,1.));wh=mat('whi','#f3ead9',.5);wd=wood('crw','#c98f55','#dba870',(1.,1.,7.))
    plane(fl,14,14)
    for k in range(-9,10):bx('gp',mat('gpm','#3f2716',.9) if k==-9 else bpy.data.materials['gpm'],(k*.72,0,.004),(.02,24,.01),.001)
    # back wall with a window opening on the left
    X0,X1,Z0,Z1=-4.3,-1.9,3.5,6.9;Y=4.4
    bx('w1',w,((X0-12)/2,Y,5),(X0+12,.3,10),.01);bx('w2',w,((X1+12)/2,Y,5),(12-X1,.3,10),.01);bx('w3',w,((X0+X1)/2,Y,Z0/2),(X1-X0,.3,Z0),.01);bx('w4',w,((X0+X1)/2,Y,(Z1+10)/2),(X1-X0,.3,10-Z1),.01)
    bx('sw',w,(6.4,0,5),(.3,14,10),.01);bx('sw2',w,(-6.6,0,5),(.3,14,10),.01);bx('cl',mat('clg','#efe6d6',.95),(0,-1,9.4),(16,14,.2),.01)
    bx('wa',wh,(0,Y-.17,.75),(13,.06,1.5),.01);bx('wr',wh,(0,Y-.20,1.55),(13,.12,.12),.02)
    for x in(X0,(X0+X1)/2,X1):bx('wf',wh,(x,Y-.12,(Z0+Z1)/2),(.12,.22,Z1-Z0+.2),.02)
    for z in(Z0,(Z0+Z1)/2,Z1):bx('wf',wh,((X0+X1)/2,Y-.12,z),(X1-X0+.2,.22,.12),.02)
    bx('sk',glow('sky_','#bfe3ff' if not night else '#1b2a66',2.6 if not night else .7),((X0+X1)/2,Y+1.6,5.4),(7,.05,7),.01).visible_shadow=False
    cu=cloth('cur','#f6e7c4',None,8,.6)
    for s,xx in((-1,X0-.25),(1,X1+.25)):
        n=26;v=[];h=(Z1+.35,Z0-1.2)
        for i in range(n+1):
            for z in h:v.append((xx+s*.0+(i/n-.5)*.95,Y-.42+.10*math.sin(i*1.5),z))
        obj('cu',mesh('cu',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]),None,cu)
    curve('cr',[(X0-.9,Y-.42,Z1+.40),(X1+.9,Y-.42,Z1+.40)],.04,False,None,M_('brs','#b98a3a',.3,.8))
    # shelf, toys, frames, lamp
    bx('sf',wd,(2.7,Y-.45,4.9),(3.0,.7,.10),.02);R=random.Random(5);T=['#e5574a','#f2b632','#3f8fd0','#58b08a','#efe3cf']
    for i in range(6):bx('bk',M_('bk%d'%(i%5),T[i%5],.6),(1.5+i*.19,Y-.45,5.32+.03*(i%3)),(.16,.5,.75+.06*(i%3)),.02,None,(0,.0,0))
    o=obj('tb',sph('tb',.30,14),None,cloth('ted','#b9824f',None,14,.3));o.location=(3.2,Y-.5,5.28);o=obj('th',sph('th',.23,14),None,bpy.data.materials['ted']);o.location=(3.2,Y-.55,5.72)
    for s in(-1,1):o=obj('te',sph('te',.08,8),None,bpy.data.materials['ted']);o.location=(3.2+s*.17,Y-.52,5.92);o=obj('ty',sph('ty',.028,6),None,M_('blk_','#120d0a',.15,coat=1.));o.location=(3.2+s*.08,Y-.76,5.76)
    o=obj('bl',sph('bl',.22,14),None,M_('rbl','#b3201c',.35,coat=.5));o.location=(3.85,Y-.5,5.17)
    for x,z,sx,sz,c in((.6,6.6,1.0,1.25,'#f2b632'),(1.95,7.0,.9,.9,'#e5574a')):
        bx('f1',wd,(x,Y-.20,z),(sx,.08,sz),.02);bx('f2',M_('mat_','#fbf5e8',.9),(x,Y-.245,z),(sx-.14,.02,sz-.14),.005);star('fs',.27,M_('st'+c[1:],c,.7),None,(x,Y-.27,z),.012)
    # chest of drawers with a lamp
    bx('dr',wh,(4.4,Y-.95,1.15),(2.3,1.3,2.3),.05)
    for k in range(3):bx('dd',wh,(4.4,Y-1.62,.48+k*.70),(2.1,.05,.60),.03);[setattr(obj('kn',sph('kn',.055,8),None,M_('brs','#b98a3a',.3,.8)),'location',(4.4+q*.45,Y-1.68,.48+k*.70)) for q in(-1,1)]
    cyl('lb',.20,.08,M_('brs','#b98a3a',.3,.8),(4.5,Y-.95,2.3));cyl('ls',.035,.75,bpy.data.materials['brs'],(4.5,Y-.95,2.35));sh=cloth('lsh','#ffdca0',None,10,.8);bsdf(sh).inputs['Emission Color'].default_value=(*lin('#ffb45a'),1);bsdf(sh).inputs['Emission Strength'].default_value=1.4 if not night else 3.2
    obj('lsd',lathe('lsd',[(.48,0),(.30,.62)],36),None,sh).location=(4.5,Y-.95,2.95);light('POINT',(4.5,Y-.95,3.25),None,70 if not night else 190,'#ffb060',.2)
    rg=cloth('rug','#e7d6b8','#c9714f',2.2,.1);o=obj('rg',lathe('rg',[(0,.03),(3.3,.03),(3.35,.0)],60),None,rg);o.location=(0,-.9,.01);o.scale=(1,.62,1)
def crib(cut=False):
    wd=bpy.data.materials['crw'];h=obj('crib');sheet=cloth('sht','#fdf6e6','#f3d9b0',7.,.35)
    for x in(-1.75,1.75):
        for y in(-.85,.85):bx('po',wd,(x,y,1.45),(.16,.16,2.9),.04,h);o=obj('pb',sph('pb',.12,10),h,wd);o.location=(x,y,2.95)
    for y in(-.85,.85):
        if cut=='both' or (cut and (y<0)==(cut!='back')):continue
        bx('rt',wd,(0,y,2.62 if y>0 else 2.35),(3.5,.12,.16),.04,h);bx('rb',wd,(0,y,1.05),(3.5,.12,.14),.04,h)
        for i in range(13):cyl('sl',.040,1.55 if y>0 else 1.3,wd,(-1.5+i*.25,y,1.07),h,12)
    for x in(-1.75,1.75):bx('eh',wd,(x,0,1.75),(.09,1.6,1.5),.04,h);bx('et',wd,(x,0,2.62),(.14,1.75,.16),.04,h)
    bx('mt',sheet,(0,0,1.32),(3.35,1.55,.36),.14,h);bx('pl',cloth('plw','#ffffff',None,12,.5),(-1.05,0,1.56),(.85,1.1,.20),.09,h);return h
def mobile(c,t0=0,col=True):
    """hanging toy: black and white shapes, which newborns notice best, and a few colours"""
    h=obj('mob');h.location=c;anim(h,rot=lambda t:(0,0,t*.5));wd=bpy.data.materials['crw'];bx('m1',wd,(0,0,0),(2.0,.05,.05),.01,h);bx('m2',wd,(0,0,0),(.05,2.0,.05),.01,h);curve('ms',[(0,0,0),(0,0,4)],.012,False,h,M_('thr','#e8e0d0',.8))
    bk,wt=M_('mbk','#16131a',.5),M_('mwt','#ffffff',.6)
    for i,(x,y,l) in enumerate(((-.95,0,.65),(.95,0,.75),(0,-.95,.70),(0,.95,.60))):
        curve('mt',[(x,y,0),(x,y,-l)],.008,False,h,M_('thr','#e8e0d0',.8));q=(x,y,-l-.16)
        if i%2==0:star('ms',.24,[M_('my','#ffc21f',.6),M_('mr','#e5383b',.6)][i//2],h,q)
        else:
            o=obj('mb',sph('mb',.20,16),h,wt);o.location=q
            for k in range(3):g=torus(.20*math.cos(-.7+k*.7)+.004,.032,bk,h,24);g.rotation_euler=(pi/2,0,0);g.location=(q[0],q[1],q[2]+.20*math.sin(-.7+k*.7))
# ---------------------------------------------------------------- baby
def baby(M,cry=lambda t:0.,wide=lambda t:0.,look=lambda t:(0,0),blink=(),wrap=True,wig=1.,sc=1.):
    """M(t): head centre, face to -Y, crown +Z. Our own clay-style baby."""
    r=obj('bab');animM(r,M,scale=lambda t:sc);sk=M_('bsk','#d9986c',.5);b=bsdf(sk);b.inputs['Subsurface Weight'].default_value=.45;b.inputs['Subsurface Radius'].default_value=(1,.32,.18);b.inputs['Subsurface Scale'].default_value=.10
    hd=obj('bh',None,r);anim(hd,rot=lambda t:(.10*math.sin(t*2.3)*wig+look(t)[1]-.12*cry(t),0,.12*math.sin(t*1.7)*wig+look(t)[0]+.10*cry(t)*math.sin(t*22)))
    v=[];o=obj('b0',sph('b0',.36,28,.95),hd,sk);o.scale=(1.05,1,1);o=obj('b1',sph('b1',.24,20,.8),hd,sk);o.location=(0,-.10,-.17);o.scale=(1.18,1,1)
    ck=M_('bck','#e08466',.6);bsdf(ck).inputs['Subsurface Weight'].default_value=.4;bsdf(ck).inputs['Subsurface Scale'].default_value=.08
    for s in(-1,1):
        o=obj('bc',sph('bc',.105,14,.9),hd,sk);o.location=(s*.185,-.235,-.13);o=obj('bcr',sph('bcr',.052,12,.8),hd,ck);o.location=(s*.205,-.300,-.115);o.scale=(1,.45,1)
        o=obj('be',sph('be',.085,14,1.1),hd,sk);o.location=(s*.37,.02,-.04);o.scale=(.45,.8,1)
        ey=obj('bey',None,hd);ey.location=(s*.135,-.322,.005);w=obj('bw',sph('bw',.082,18),ey,M_('bwh','#fffaf2',.12,coat=1.));p=obj('bp',sph('bp',.058,16),ey,M_('bpu','#1d0f0a',.06,coat=1.));p.location=(0,-.036,0);g=obj('bg',sph('bg',.014,8),ey,glow('bgl','#ffffff',4) if 'bgl' not in bpy.data.materials else bpy.data.materials['bgl']);g.location=(.020,-.092,.026);w.scale=(1,.62,1.05)
        anim(ey,scale=lambda t:((1+.18*wide(t))*(1 if cry(t)<.5 else .01),1 if cry(t)<.5 else .01,max(.10,(1+.24*wide(t))*(1 if cry(t)<.5 else .02)*(1-max([0]+[1-abs(t-q)/.08 for q in blink if abs(t-q)<.08])))))
        cc=curve('bcl',[(s*.215,-.330,.045),(s*.15,-.365,.018),(s*.075,-.385,-.005),(s*.15,-.365,-.030),(s*.215,-.330,-.055)],.015,False,hd,M_('bhr','#1c120d',.8));anim(cc,scale=lambda t:1 if cry(t)>=.5 else .001)
        br=curve('bbr',[(s*(.135-.07*math.cos(a)),-.350+.012*abs(math.cos(a)),.132+.028*math.sin(a)) for a in [pi*k/12 for k in range(13)]],.011,False,hd,M_('bhr','#1c120d',.8));anim(br,loc=lambda t,s=s:(0,0,.035*wide(t)+.045*cry(t)),rot=lambda t,s=s:(0,s*.42*cry(t),0))
    o=obj('bn',sph('bn',.040,12,.8),hd,sk);o.location=(0,-.365,-.075)
    mo=obj('bm',sph('bm',.060,16),hd,M_('bmo','#6b1620',.35,coat=.5));mo.location=(0,-.318,-.185);anim(mo,scale=lambda t:(.75+1.0*cry(t)-.25*wide(t),.40,.22+1.45*cry(t)*(.86+.14*math.sin(t*22))+.55*wide(t)))
    tg=obj('btg',sph('btg',.036,10),hd,M_('btn','#e07a78',.4,coat=.6));tg.location=(0,-.330,-.232);anim(tg,scale=lambda t:max(.001,cry(t)))
    for k in range(7):a=k*.9;curve('bha',[(.0+.02*math.cos(a),-.02,.345),(.05*math.cos(a),-.05+.03*math.sin(a),.43),(.09*math.cos(a+.6),-.10+.03*math.sin(a),.46)],.011,False,hd,M_('bhr','#1c120d',.8))
    if wrap:
        cl=cloth('swd','#fff3d8','#f2a63c',26.,.4) if 'swd' not in bpy.data.materials else bpy.data.materials['swd']
        o=obj('bs',lathe('bs',[(0,-1.62),(.17,-1.60),(.30,-1.44),(.39,-1.1),(.41,-.75),(.36,-.44),(.29,-.33),(.25,-.36),(0,-.40)],36),r,cl);o.location=(0,.06,0);o.scale=(1.05,.86,1);o=torus(.285,.055,cl,r,36);o.location=(0,.045,-.335);o.scale=(1.05,.9,1.1)
    if any(cry(t/10)>.4 for t in range(80)):
        dr=M_('tea','#bfe6ff',.03,coat=1.);bsdf(dr).inputs['Emission Strength'].default_value=.25;bsdf(dr).inputs['Emission Color'].default_value=(.6,.85,1,1)
        for s in(-1,1):
            o=curve('tst',[(s*.19,-.375,-.05),(s*.225,-.375,-.14),(s*.245,-.33,-.24),(s*.25,-.27,-.33)],.022,False,hd,dr);anim(o,scale=lambda t:1 if cry(t)>.7 else .001)
        for i in range(18):
            s=1 if i%2 else -1;o=obj('td',sph('td',.022,8,1.3),r,dr);t0=[t/30 for t in range(300) if cry(t/30)>.5][0]+i*.06
            def lo(t,s=s,t0=t0,i=i):u=(t-t0)%1.05 if t>t0 else 0;return (s*(.17+.9*u+.1*(i%3)*u),-.36-.35*u,.02+1.5*u-2.9*u*u)
            anim(o,loc=lo,scale=lambda t,t0=t0:1 if t>t0 else 0)
    return r
# ---------------------------------------------------------------- papa
RAIL=V((0,.85,2.72))
def papa(act,M,hold=None,off=0,head=None):
    """hold(t): where both hands are, in his own space. None = the clip's own hands (with his bat)."""
    if hold is None:
        r=player('Batter',act,(0,0,0),0,off);animM(r,M,scale=lambda t:2.0);ar=[o for o in r.children if o.type=='ARMATURE'][0]
    else:r,ar,h=glued('Batter',act,M,hold,off,2.0,1.,goo=False,nobat=True,elbow=(.62,-.02,.80))
    if head:aim(ar,head)
    return r
def lean(y,a,z=0.,x=0.):return Matrix.Translation((x,y,z))@Matrix.Translation((0,0,1.9))@Matrix.Rotation(a,4,'X')@Matrix.Translation((0,0,-1.9))
def daylight(e=9.):return ((-6.6,9.5,10.6),(.4,-.6,1.6),e,'#ffd9a0',.012)
SF={'bsk':dict(w=.45,rad=(1,.32,.18),sc=.10),'P_':dict(w=.10,rad=(1,.35,.2),sc=.04)}
CLEAN=('b','sw','sh','pl','cu','ls','te','ra','m','st','wh','sky','hw','hj','co','T','q')
NOP=('bwh','bpu','bgl','tea','sky_','swd','sht','plw','cur','lsh','ted','rug','bck','bsk','brs')
def finish(focus,night=False,fst=.55,fog=.0,**k):
    a=dict(key=None if night else daylight(),fill=1.,amb=1.,expo=1.12,look='AgX - Punchy',fstop=fst,fog=fog,fogbox=((-.5,.6,4.6),(11.4,7.2,9.0)),fogcol='#ffe9c4',skip=NOP,clean=CLEAN);a.update(k);premium(focus,**a)
def fills(p=1.,c='#ffe6c8'):
    light('AREA',(2.5,-6.5,5.5),(0,.5,2.4),260*p,c,4.5,None,True);light('AREA',(-3.1,3.6,5.2),(0,-.5,2.2),190*p,'#cfe6ff',2.2,None,True)
# ---------------------------------------------------------------- shots
def pv(n,D,act,M,hold,off,mob=(0,.55,4.35),cam_=((0,-.42,2.02),(0,1.1,3.55),23),head=None):
    """what the baby sees: rendered sharp, blurred later by age"""
    setup(n,D,.1);world('#cfe0ea',.42);nursery();crib('back');papa(act,M,hold,off,head)
    if mob:mobile(mob)
    fills(.95);a,b,l=cam_;camera(lambda t:tuple(V(a)+V((.03*math.sin(t*1.3),0,.02*math.sin(t*1.9)))),lambda t:tuple(V(b)+V((.05*math.sin(t*.9),0,.04*math.sin(t*1.1)))),lambda t:l,roll=lambda t:.05*math.sin(t*1.2))
    finish(lambda t:(0,1.4,3.4),fst=6.)
def p1(D):pv('p1',D,'Bat_Celebrate_Loop',lambda t:Matrix.Translation((.05,2.35,0)),None,8,(-.1,.9,5.0),((0,-.62,1.98),(0,1.9,3.25),24),head=lambda t:(.10*math.sin(t*2.6),.22))
def p2(D,a=.0,b=.9):pv('p2',D,'Idle_Glance',lambda t:lean(mix(2.0,1.42,eio(seg(t,a,b))),mix(.10,.62,eio(seg(t,a,b)))),lambda t:railhold(t,mix(2.0,1.42,eio(seg(t,a,b))),mix(.10,.62,eio(seg(t,a,b)))),20,None,((0,-.62,1.98),(0,.75,3.12),27),head=lambda t:(.16*math.sin(t*1.9),.12+.10*math.sin(t*2.7)))
def railhold(t,y,a,x=0.):
    I=lean(y,a,0,x).inverted();p=I@V((x-.16,RAIL.y-.02,1.98))/2;d=(I.to_3x3()@V((1,0,0)));f=(I.to_3x3()@V((0,-.4,1)));return BM(tuple(p),tuple(d),tuple(f))
LYB=lambda t:Matrix.Translation((-.62,0,1.98))@Matrix.Rotation(-pi/2,4,'Y')@Matrix.Rotation(pi/2,4,'Z')
def s1(D):
    """wide: a new papa, in full kit"""
    setup('s1',D,.1);world('#cfe0ea',.42);nursery();crib();papa('Bat_Celebrate_Loop',lambda t:Matrix.Translation((.45,1.9,0)),None,6,lambda t:(-.35,.25));mobile((-.75,.1,5.1));fills(.8)
    baby(LYB,look=lambda t:(0,0),blink=(.5,1.6));cp=path([(0,(2.7,-6.4,3.5)),(D,(1.2,-5.3,3.45))]);camera(lambda t:tuple(cp(t)),lambda t:(-.02,.9,3.0),lambda t:28,roll=lambda t:.012*math.sin(t*2));finish(lambda t:(.3,1.2,2.8),fst=.35,fog=.006)
def s2(D,a=.15,b=1.1):
    """side: he leans in, helmet almost touching"""
    setup('s2',D,.1);world('#cfe0ea',.42);nursery();crib('both');A=lambda t:mix(.10,.74,eio(seg(t,a,b)));Y=lambda t:mix(1.9,1.34,eio(seg(t,a,b)));papa('Idle_Glance',lambda t:lean(Y(t),A(t),0,-.62),lambda t:railhold(t,Y(t),A(t),-.62),40,lambda t:(0,.05+.2*eio(seg(t,a,b))));fills(.9)
    baby(lambda t:Matrix.Translation((-.62,-.16,1.96))@Matrix.Rotation(-pi/2+.35,4,'X'),blink=(.9,),wide=lambda t:.5*eio(seg(t,b-.2,b+.1)));cp=path([(0,(2.9,-5.6,3.9)),(D,(1.7,-4.3,3.55))]);camera(lambda t:tuple(cp(t)),lambda t:tuple(V((-.35,.75,2.9)).lerp(V((-.5,.35,2.55)),eio(seg(t,a,b)))),lambda t:33);finish(lambda t:(-.62,.1,2.4),fst=.22)
def lap(t):return Matrix.Translation((0,.0,0))
def held(x=0.,y=0.,yaw=0.,look=lambda t:(0,0),wide=lambda t:0,cry=lambda t:0,blink=(.7,2.1),off=70,head=None):
    """he holds the bundle in front of his chest"""
    R=lambda t:Matrix.Translation((x,y,.02*math.sin(t*2.2)))@Matrix.Rotation(yaw+.05*math.sin(t*1.6),4,'Z');papa('Idle_Glance',R,lambda t:BM((-.16,-.27,1.03),(1,0,.02),(0,-.55,.8)),off,head or (lambda t:(-.28,.30)))
    return baby(lambda t:R(t)@Matrix.Translation((-.38,-.60,2.50))@Matrix.Rotation(-1.05,4,'Y')@Matrix.Rotation(-.30,4,'X')@Matrix.Rotation(0,4,'X'),sc=.60,look=look,wide=wide,cry=cry,blink=blink)
def s3(D):
    """in his arms, by the lamp"""
    setup('s3',D,.1);world('#33406e',.35);nursery(True);held(1.3,1.1,-.25,look=lambda t:(.35,-.15));light('AREA',(-3.1,3.4,5.6),(1,1,2.6),190,'#8fb0ff',2.,None,True);light('AREA',(5.0,-2.6,4.6),(1.2,.8,2.9),420,'#ffb872',1.6,None,True)
    cp=path([(0,(.3,-3.1,3.45)),(D,(.62,-2.3,3.25))]);camera(lambda t:tuple(cp(t)),lambda t:(1.10,.8,2.98),lambda t:36);finish(lambda t:(.75,.5,2.85),True,fst=.16,expo=1.25)
def s5(D,a=.35):
    """now it's clear; the baby's verdict"""
    setup('s5',D,.1);world('#cfe0ea',.5);nursery();crib();c=lambda t:eio(seg(t,a,a+.22));baby(lambda t:Matrix.Translation((0,-.05,1.99))@Matrix.Rotation(-pi/2+.42,4,'X'),wide=lambda t:(1-c(t)),cry=c,wig=.4);fills(1.)
    cp=path([(0,(.10,-.62,4.15)),(a,(.08,-.72,3.75)),(D,(.0,-.85,3.35))]);camera(lambda t:tuple(cp(t)+shk(t,[a],.05,9)),lambda t:(0,-.10,1.98),lambda t:33,roll=lambda t:.05*math.sin(t*3));finish(lambda t:(0,-.2,2.30),fst=.30)
def s6(D,q=1.4):
    """the app: half the room as you see it, half as the baby does"""
    setup('s6',D,.1);world('#cfe0ea',.42);nursery();crib();h=obj('ph');h.location=(.80,-2.35,2.75);h.rotation_euler=(-.05,.0,-.10);obj('p1',rbox('p1',1.62,.12,3.16,.05,3,.17),h,mat('phb','#10121f',.2,.5,coat=1.))
    o=pic('app.png',1.47,3.01,h,(0,-.075,0),e=.95,r=.10)
    Hero(lambda t:Matrix.Translation((-1.02,-1.9,1.62+.02*math.sin(t*6)))@Matrix.Rotation(.18,4,'Z'),seqp([(-1,PTR),(q,SHRUG),(q+1.3,PTR)]),look=lambda t:(.35 if t<q or t>q+1.3 else .0,-.05),blink=(.6,1.9),floor=0);fills(.9)
    cp=path([(0,(1.3,-7.0,3.2)),(D,(-.1,-7.9,3.1))]);camera(lambda t:tuple(cp(t)),lambda t:(.02,-1.9,2.60),lambda t:31);finish(lambda t:(0,-2.3,3.0),fst=.35)
def s7(D):
    """send it to a new papa"""
    setup('s7',D,.1);world('#cfe0ea',.42);nursery();held(.25,-.3,.0,look=lambda t:(-.25+.25*eio(seg(t,.9,1.3)),.0),wide=lambda t:.35*eio(seg(t,.9,1.3)),blink=(.5,1.7));fills(1.)
    cp=path([(0,(-1.0,-4.6,3.7)),(D,(.05,-3.9,3.5))]);camera(lambda t:tuple(cp(t)),lambda t:(.15,-.4,3.10),lambda t:33);finish(lambda t:(0,-.8,3.0),fst=.20,fog=.006)
TIM=json.load(open(HERE+'/tim.json')) if os.path.exists(HERE+'/tim.json') else {}
def build(n):globals()[n](**TIM.get(n,{}))
if __name__=='__main__':
    av=sys.argv[sys.argv.index('--')+1:];n=av[0];build(n);s=bpy.context.scene;r=s.render
    if av[1]=='still':
        r.resolution_percentage=int(av[3]) if len(av)>3 else 50;r.image_settings.media_type='IMAGE';r.image_settings.file_format='JPEG';r.image_settings.quality=92
        for f in av[2].split(','):s.frame_set(int(f));bpy.context.view_layer.update();r.filepath=f'{HERE}/st/{n}_{int(f):03d}.jpg';bpy.ops.render.render(write_still=True)
    elif av[1]=='check':
        for f in(0,s.frame_end//2,s.frame_end):s.frame_set(f)
        print('OK',n,s.frame_end+1,len(bpy.data.objects))
    else:
        r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG';r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.gopsize=15;r.ffmpeg.audio_codec='NONE'
        r.use_file_extension=False;r.filepath=f'{HERE}/out/{n}.mp4';bpy.ops.render.render(animation=True);open(f'{HERE}/out/{n}.done','w').write('1')
