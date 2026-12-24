import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
def TX(n,c,em=.8):
    m=mat(n,c,.35,emit=em,coat=.3);m['nh']=1;m['nw']=1;nt=m.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Normal'],sp.inputs[0]);f=ma(nt,'LESS_THAN',sp.outputs[1],-.80);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(f,mx.inputs['Factor']);mx.inputs[6].default_value=(*[x*.16+y*.5 for x,y in zip(lin(c),lin('#2a0f4a'))],1);mx.inputs[7].default_value=(*lin(c),1);nt.links.new(mx.outputs[2],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Base Color'].default_value=(*[x*.25 for x in lin(c)],1);return m
def camtext(cam,s,size,mt,t0,x=0,z=0,d=9,out=None,step=.03,sc=.35,**k):
    k['bev']=min(k.get('bev',.02),.02);h=obj('ct',None,cam);h.location=(x*sc,z*sc,-d*sc);h.scale=(sc,)*3;h.rotation_euler=(-pi/2,0,0);L=text(s,size,mt,parent=h,**k);slam(L,t0,step,d+3)
    if out:
        for o,p,i in L:anim(o,scale=lambda t,a=t0+i*step:0 if t<a or t>=out else 1-ei(seg(t,out-.14,out)))
def light(kind,loc,tgt,p,c,size=2,parent=None,shadow=True,spec=1.):
    l=bpy.data.lights.new('l',kind);l.energy=p;l.color=lin(c);l.use_shadow=shadow;l.specular_factor=spec
    if kind=='AREA':l.size=size
    if kind=='POINT':l.shadow_soft_size=size
    o=obj('l',l,parent);o.location=loc
    if tgt:o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def bx(n,m,loc,dim,b=.05,par=None,rot=None):o=obj(n,rbox(n,*dim,b,2),par,m);o.location=loc;o.rotation_euler=rot or (0,0,0);return o

P_=lambda *k:V(k)
REST=dict(hl=P_(-.86,-.22,-.40),hr=P_(.86,-.22,-.40));UPA=dict(hl=P_(-.82,-.10,1.32),hr=P_(.82,-.10,1.32));HIP=dict(hl=P_(-.62,-.38,-.40),hr=P_(.62,-.38,-.40));PALM=dict(hl=P_(-.62,-.38,-.40),hr=P_(.10,-.86,.98));PTR=dict(hl=P_(-.80,-.2,-.42),hr=P_(1.20,-.30,.70));PTL=dict(hl=P_(-1.20,-.30,.70),hr=P_(.80,-.2,-.42));SHRUG=dict(hl=P_(-1.02,-.45,.25),hr=P_(1.02,-.45,.25));PTC=dict(hl=P_(-.62,-.38,-.40),hr=P_(.40,-1.25,.40));GRB=dict(hl=P_(-.80,-.2,-.42),hr=P_(.55,-.15,1.38))
def seqp(keys,tr=.20,bob=.05):
    """keys [(t,poseDict)]"""
    def f(t):
        r={k:V(v) for k,v in keys[0][1].items()}
        for a,p in keys[1:]:
            k=back(seg(t,a,a+tr),1.2)
            for h in('hl','hr'):r[h]=r[h].lerp(V(p[h]),k)
        for h,s in(('hl',1),('hr',-1)):r[h]=r[h]+V((0,0,bob*math.sin(t*6.5+s)))
        r['fl']=V((-.34,0,-1.38));r['fr']=V((.34,0,-1.38));r['flat']=1;return r
    return f
def stand(x,y,yaw=0,z=0,sq=lambda t:0):
    yw=yaw if callable(yaw) else (lambda t:yaw)
    return lambda t:Matrix.Translation((x,y,z+1.62+.02*math.sin(t*6.5)-sq(t)))@Matrix.Rotation(yw(t),4,'Z')
def floor(col,col2=None,rough=.5,S=120,scale=.25):
    m=mat('flr',col,rough,coat=.2);o=obj('flr',mesh('flr',[(-S,-S,0),(S,-S,0),(S,S,0),(-S,S,0)],[(0,1,2,3)],False),None,m)
    if col2:
        nt=m.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;g=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],n.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[1].position=.65;e[0].color=(*lin(col),1);e[1].color=(*lin(col2),1);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],bsdf(m).inputs['Base Color'])
    return o
def puff(t0,c,mt,n=26,sp=(1.5,5),life=.9,r=(.35,.9),seed=3):
    R=random.Random(seed);me=sph('pf',1,10);me.materials.append(mt)
    for i in range(n):
        a=R.uniform(0,TAU);u=R.uniform(-.2,1);d=V((math.cos(a)*math.sqrt(1-u*u),math.sin(a)*math.sqrt(1-u*u),u))*R.uniform(*sp);s=R.uniform(*r);L=life*R.uniform(.7,1.2);o=obj('pf',me)
        anim(o,loc=lambda t,d=d:tuple(V(c)+d*(1-math.exp(-3.2*max(0,t-t0)))/3.2),scale=lambda t,s=s,L=L:0 if t<t0 else s*math.sin(pi*min(1,.18+.82*seg(t,t0,t0+L))))
def swaptext(vals,size,mt,loc,**k):
    """vals [(t,str)]: each shows from its time to the next"""
    for i,(a,s) in enumerate(vals):
        b=vals[i+1][0] if i+1<len(vals) else 1e9;h=obj('sw');h.location=loc;text(s,size,mt,parent=h,**k);anim(h,scale=lambda t,a=a,b=b:(1+.10*math.exp(-9*max(0,t-a))) if a<=t<b else 0)
CARD=[('CRICKET','#1fa35a'),('UPI','#7a4be0'),('NEWS','#e5383b'),('AI','#1f8fe0'),('SCAM','#f4811f'),('TIPS','#e0409a')]
# ---------------------------------------------------------------- 1: channel, logo, gone
def s1(D,l=1.25,g=2.25):
    setup('s1',D,.14);world('#1a1440',.55);floor('#2a1f66','#33277a',.25);cyc('#2c2170',y=13,mt=None,z=-.02)
    au=mat('au','#ffc21f',.25,.5,coat=.6);pd=mat('pd','#ff4f7a',.35,coat=.5);w=mat('wh','#fff3dc',.4,coat=.4)
    for i,(r,z) in enumerate(((2.3,.0),(1.85,.45),(1.4,.9))):o=obj('pd',lathe('pd',[(0,0),(r,0),(r+.03,.06),(r+.03,.38),(r-.05,.45),(0,.45)],72),None,(pd,w,pd)[i]);t1=(.12,.52,.92)[i];anim(o,loc=lambda t,z=z,t1=t1:(-1.15,1.2,z+8*(1-ei(seg(t,t1-.12,t1+.12)))**1 if t<t1+.12 else z+.18*math.exp(-9*(t-t1-.12))*abs(math.sin(20*(t-t1-.12)))),rot=lambda t,t1=t1:(.5*(1-seg(t,t1-.12,t1+.12)),0,3*(1-seg(t,t1-.12,t1+.12))));shock(t1+.12,(-1.15,1.2,z+.1),glow('rs%d'%i,'#ff9ac0',5),4.2,.4,(pi/2,0,0),.010);sparks(24,t1+.12,(-1.15,1.2,z+.3),glow('ss%d'%i,'#ffd27a',8),20+i,(3,8),.6,11,.05,.6)
    c=coin(5.0);zc=lambda t:2.65 if t>=l else 2.65+9*(1-ei(seg(t,l-.32,l)));anim(c,loc=lambda t:(-1.15,1.2,zc(t)+.22*math.exp(-6*max(0,t-l))*abs(math.sin(15*max(0,t-l)))),rot=lambda t:(0,0,TAU*1.5*(1-eo(seg(t,l-.3,l+.7)))+(.12*math.sin(t*2))))
    shock(l,(-1.15,1.2,1.42),glow('rg','#ffe08a',7),7,.55,(pi/2,0,0),.012);sparks(90,l,(-1.15,1.2,1.5),glow('sp','#ffd27a',10),2,(4,11),.9,11,.05,.8)
    hx=1.75;gone=lambda t:0 if t>=g+.05 else 1
    jmp=lambda t:-(1.0*math.sin(pi*seg(t,-.18,.24)))-sum(.55*math.sin(pi*seg(t,q,q+.26)) for q in(.36,.76,1.16))-(1.1*math.sin(pi*seg(t,l+.12,l+.5)))-(.5*math.sin(pi*seg(t,l+.55,l+.8)))
    H=Hero(lambda t:Matrix.Translation((hx,.2,1.62-jmp(t)))@Matrix.Rotation(-.45*(1-seg(t,g-.3,g-.1)),4,'Z')@Matrix.Diagonal((*(3*(max(1e-3,gone(t)),)),1)),seqp([(-1,UPA),(.14,PTL),(.34,UPA),(.54,PTL),(.74,UPA),(.94,PTL),(1.16,UPA),(1.5,dict(hl=P_(-.95,-.5,1.15),hr=P_(.62,-.38,-.40))),(l+.05,UPA),(g-.22,REST)]),look=lambda t:(-.35*(1-seg(t,g-.3,g-.1)),-.1),blink=(.6,),floor=0)
    anim(H.h,scale=lambda t:gone(t))
    puff(g,(hx,.2,1.7),mat('smk','#cfc6ff',.9,emit=.15),30,(2,6),.55)
    yr=TX('yr','#ffd02e',1.);swaptext([(-1,'2023'),(g+.28,'2024'),(g+.45,'2025'),(g+.62,'2026')],3.75,yr,(0,6.5,6.0),ext=.35,bev=.05)
    # dust and cobweb creeping over the forgotten coin
    cw=mat('cw','#e9e6ff',.9,emit=.45);gr=lambda t:eio(seg(t,g+.25,g+.75))
    wb=obj('web');wb.location=(-1.15,.95,2.65);anim(wb,scale=lambda t:max(1e-3,gr(t)))
    for k in range(9):a=.35+k*.36;curve('w',[(0,-.35,.0),(2.0*math.cos(a),-.1,2.0*math.sin(a))],.011,False,wb,cw)
    for r in(.5,.9,1.3,1.7):curve('w',[(r*(1-.07*(q%2))*math.cos(.35+q*.18),-.25,r*(1-.07*(q%2))*math.sin(.35+q*.18)) for q in range(17)],.009,False,wb,cw)
    sp=obj('spd',sph('spd',.13,10),None,mat('spd','#0c0b18',.5));anim(sp,loc=lambda t:(.35,.6,4.5-1.7*eio(seg(t,g+.3,g+.9))+.05*math.sin(t*9)),scale=lambda t:1 if t>g+.28 else 0);ln=curve('sl',[(0,0,0),(0,0,4)],.008,False,None,cw);anim(ln,loc=lambda t:(.35,.6,4.6-1.7*eio(seg(t,g+.3,g+.9))),scale=lambda t:1 if t>g+.28 else 0)
    dk=lambda t:1-.62*seg(t,g,g+.35);fk=lambda t:dk(t)*(1+.35*math.sin(t*60)*(g+.25<t<g+.75))
    a=light('AREA',(-4,-6,9),(0,1,2),900,'#ffd9b0',4);bake(a.data,'energy',lambda t:1500*fk(t),1);a=light('AREA',(6,-3,6),(0,1,2),500,'#8f7bff',4);bake(a.data,'energy',lambda t:900*dk(t),1);light('AREA',(0,9,10),(0,2,2),800,'#ff5fa0',5);a=light('SPOT',(-1.15,-3,10),(-1.15,1.2,2),1500,'#fff3dc');a.data.spot_size=.45;a.data.shadow_soft_size=.3
    cp=path([(0,(4.4,-6.4,1.1)),(.9,(1.9,-8.3,2.1)),(l,(.7,-8.9,2.8)),(g,(.2,-9.4,3.1)),(g+.35,(-.2,-8.8,3.2)),(D,(-.9,-7.4,3.0))]);lk=path([(0,(.4,1.4,3.6)),(l,(.1,1.4,3.7)),(g,(.2,1.4,3.8)),(D,(-.45,1.5,4.1))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[l,g],.24,8)+shk(t,[.24,.64,1.04],.13,9)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.13*(1-eio(seg(t,0,1.2)))+.05*math.sin(t*1.6))
# ---------------------------------------------------------------- 2: 145 posts bury him
def s2(D,l=.55,p=1.35,e=4.0):
    setup('s2',D,.12);world('#ffb65c',.75);floor('#ff9a3d','#ffa850',.6);cyc('#ffa54a',y=16,z=-.02)
    root=lambda t:Matrix.Translation((0,0,1.62+14*(1-ei(seg(t,l-.4,l)))-.45*math.exp(-((t-l-.06)/.09)**2)))@Matrix.Rotation(.25*math.sin(t*3)*seg(t,l,l+.3),4,'Z')
    Hero(root,seqp([(0,UPA),(l+.1,HIP),(p,SHRUG),(p+1.0,UPA),(p+2.0,HIP),(e,SHRUG)],bob=.09),look=lambda t:(.35*math.sin(t*2.6)*seg(t,p,p+.4),.0-.18*seg(t,p,p+.4)),blink=(1.,2.2,3.4),floor=0)
    shock(l,(0,0,.1),glow('rg','#fff3dc',6),8,.5,(pi/2,0,0),.012);puff(l,(0,0,.2),mat('smk','#ffe2bd',.9),18,(3,7),.6,(.2,.5))
    me=[];wt=TX('ct','#ffffff',.95)
    for i,(s,c) in enumerate(CARD):
        q=rbox('cd%d'%i,1.5,.12,1.05,.03,2,.16);q.materials.append(mat('cd%d'%i,c,.35,coat=.6));me.append((q,s))
    R=random.Random(11);H={}
    for k in range(145):
        q,s=me[k%6];r=math.sqrt(R.uniform(.55,14.));a=R.uniform(0,TAU);x,y=r*math.cos(a),r*math.sin(a)*.9
        if r<1.15 or (y<-1.2 and abs(x)<.0):x*=1.5;y*=1.5
        ix=(round(x/1.1),round(y/1.1));n=H.get(ix,0);H[ix]=n+1;z=.10+.135*n+.02*R.random();land=p+.12+2.0*(k/145)**.85+(.25 if k%13==0 else 0);z=min(z,2.0)
        yaw=R.uniform(-.8,.8);tx=R.uniform(-.14,.14);ty=R.uniform(-.14,.14);o=obj('cd',q);spn=V((R.uniform(-7,7),R.uniform(-7,7),R.uniform(-3,3)));dr=.55
        def lo(t,x=x,y=y,z=z,a=land):u=max(0,a-t);return (x,y,z+13*u/dr if u else z+.12*math.exp(-10*(t-a))*abs(math.sin(22*(t-a))))
        def ro(t,s_=spn,a=land,yaw=yaw,tx=tx,ty=ty):u=max(0,a-t);return (-pi/2+.12+tx+s_.x*u,ty+s_.y*u,yaw+s_.z*u)
        anim(o,loc=lo,rot=ro,scale=lambda t,a=land:1 if t>a-dr else 0)
        if k%2==0 or r<2.4:h=obj('ch',None,o);h.location=(0,-.07,-.13);text(s,min(.42,1.25/len(s)*1.25),wt,parent=h,ext=.012,bev=.003)
    for i in range(9):   # hero cards that fly past the lens and stand up in the pile
        q,s=me[i%3];a=p+1.36+.47*(i%3)+.05*(i//3);x=(-2.1,2.15,-2.0,2.3,-1.7,1.9,0,0,0)[i]
        if i>5:continue
        o=obj('cdh',q)
        o.scale=(1.5,)*3;z=(1.0,1.5,2.5,2.9,.9,.9)[i];y=(-1.3,-1.2,.2,.3,-2.0,-2.0)[i]
        anim(o,loc=lambda t,x=x,y=y,z=z,a=a:(x+(1-eo(seg(t,a-.3,a)))*x*1.6,y-7*(1-eo(seg(t,a-.3,a))),z+3*(1-eo(seg(t,a-.3,a)))),rot=lambda t,a=a,i=i:(-.15,(.16 if i%2 else -.16)+4*(1-eo(seg(t,a-.3,a))),.1*math.sin(t*3+i)),scale=lambda t,a=a:0 if t<a-.3 else 1.45)
        h=obj('ch',None,o);h.location=(0,-.08,-.13);text(s,min(.44,1.25/len(s)*1.25),wt,parent=h,ext=.02,bev=.004)
    light('AREA',(-6,-8,11),(0,0,1.5),1900,'#fff0d8',5);light('AREA',(7,-2,6),(0,0,1.5),700,'#ff7ab0',4);light('AREA',(0,9,9),(0,0,2),1100,'#ffe08a',5)
    cp=path([(0,(-2.5,-8.5,1.0)),(l,(-1.6,-9.0,1.5)),(p,(.6,-9.8,3.3)),(p+1.3,(1.6,-10.6,5.2)),(D,(.2,-10.0,5.0))]);lk=path([(0,(0,0,3.4)),(l,(0,0,2.6)),(p,(0,0,2.9)),(D,(0,0,2.8))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[l],.3,8)+shk(t,[p+1.36,p+1.83,p+2.3],.10,8)),lambda t:tuple(lk(t)),lambda t:27,roll=lambda t:.07*math.sin(t*1.3))
    n=[(p+.02,'1')]+[(p+.12+.12*i,str(v)) for i,v in enumerate((9,23,41,68,97,121,138,145))]
    h=obj('cnt',None,cam);sc=.35;h.location=(0,3.45*sc,-9*sc);h.scale=(sc,)*3;h.rotation_euler=(-pi/2,0,0);nm=TX('nm','#2a0f4a',.35)
    for i,(a,s) in enumerate(n):
        b=n[i+1][0] if i+1<len(n) else 1e9;q=obj('sw',None,h);text(s,1.75,nm,parent=q,ext=.16,bev=.02);anim(q,scale=lambda t,a=a,b=b:(1+(.3 if b>1e8 else .06)*math.exp(-9*max(0,t-a))) if a<=t<b else 0)
    camtext(cam,'POST',.85,nm,n[-1][0]+.05,z=2.5,d=9,ext=.12);camtext(cam,'MAY 2026',1.02,nm,-.12,z=3.75,d=9,out=p-.02,ext=.14)
# ---------------------------------------------------------------- 3: forty people in one train door
def folk(par,cols,skin,seed):
    R=random.Random(seed);b=lathe('fb',[(0,-.55),(.20,-.52),(.30,-.30),(.33,.0),(.28,.30),(.13,.42),(0,.43)],20);hd=sph('fh',.235,12);hr=sph('fr',.25,12,.8);ar=caps('fa',.075,.62);lg=caps('fl',.10,.55)
    return b,hd,hr,ar,lg
def s3(D,n=.95,j=1.7):
    setup('s3',D,.14);world('#8fd3ff',.95);SPD=17.;X=lambda t:SPD*t
    gd=floor('#7c6a58','#8d7a64',.9);sl=rbox('sl',.5,4.6,.18,.04,1);sl.materials.append(mat('slm','#4a3a30',.8));tr=obj('trk')
    for k in range(60):o=obj('sl',sl,tr);o.location=(k*1.5-30,1.6,.05)
    anim(tr,loc=lambda t:(-(X(t)%1.5),0,0));rl=mat('rl','#c9ccd8',.25,.8)
    for y in(.6,2.6):bx('rl',rl,(0,y,.25),(120,.14,.2),.03)
    # moving background
    cl=['#e98a6a','#f2c14e','#6fb7a8','#c46a8a','#7a86d8','#e0b48a'];W=[facade('f%d'%i,c,1.7,2.1,.15,.5) for i,c in enumerate(cl)];cu=gridcube();cu.materials.append(W[0]);R=random.Random(4);bg=obj('bg');x=-40
    while x<150:
        w=R.uniform(5,9);h=R.uniform(7,17);o=obj('b',cu,bg);o.scale=(w-.3,7,h);o.location=(x+w/2,26+R.uniform(0,4),0);o.material_slots[0].link='OBJECT';o.material_slots[0].material=R.choice(W);x+=w
    lf=mat('lf','#3f9a4f',.8);tk=mat('tk','#6b4a35',.8);tb=sph('tb',1,8)
    for k in range(30):x=-35+k*6.2+R.uniform(-2,2);o=obj('tb',tb,bg,lf);o.scale=(R.uniform(1.3,2.2),)*3;o.location=(x,17+R.uniform(-2,3),3.2)
    anim(bg,loc=lambda t:(-X(t)*.8,0,0))
    # coach
    sh=lambda t:V((.03*math.sin(t*23),.05*math.sin(t*9),.05*abs(math.sin(t*14))));co=obj('coach');anim(co,loc=lambda t:tuple(sh(t)))
    cr,pu,dk,yl=mat('cr_','#f6ead2',.4,coat=.4),mat('pu_','#7a2f8f',.4,coat=.4),mat('dk_','#1a1430',.6),mat('yl_','#ffc21f',.4)
    dw=2.7
    for s in(-1,1):
        bx('w',cr,(s*(dw/2+9),0,4.35),(18,.25,1.7),.05,co);bx('w',pu,(s*(dw/2+9),0,2.1),(18,.27,2.0),.05,co);bx('w',yl,(s*(dw/2+9),-.02,3.25),(18,.28,.22),.02,co);bx('fr',yl,(s*(dw/2+.06),-.05,3.4),(.16,.4,4.7),.05,co)
        for k in range(5):
            x=s*(dw/2+1.9+k*3.0);bx('gl',mat('wn%d'%k,'#ffdca0',.2,emit=.8) if s<0 else bpy.data.materials['wn%d'%k],(x,-.10,4.45),(2.1,.12,1.15),.03,co)
            for q in range(5):bx('gr',dk,(x,-.20,3.98+.23*q),(2.1,.05,.05),.01,co)
        for x in(3.2,9.4):o=obj('wl',lathe('wl',[(0,-.12),(.75,-.12),(.75,.12),(0,.12)],32),co,dk);o.rotation_euler=(pi/2,0,0);o.location=(s*x,.6,.95)
    bx('rf',pu,(0,2,5.85),(40,4.6,.5),.2,co);bx('tp',cr,(0,0,5.45),(dw+.3,.25,.5),.04,co);bx('fl',dk,(0,2,.95),(40,4.2,.3),.05,co);bx('in',dk,(0,3.6,3.3),(dw+3,.2,5),.05,co);bx('pl',yl,(0,-.25,3.4),(.09,.09,4.4),.02,co)
    # forty people
    R=random.Random(7);M=[mat('fc%d'%i,c,.6) for i,c in enumerate(('#ff5a4f','#ffc21f','#23b58a','#2f7de0','#ff8a3d','#e0409a','#f7f2e6','#6a4be0','#17a2b8','#9ccc3c'))];S=[mat('sk%d'%i,c,.6) for i,c in enumerate(('#c98a5e','#a9683f','#8a5230','#d9a077'))];HR=[mat('hr%d'%i,c,.7) for i,c in enumerate(('#17121a','#2a1c18'))];b,hd,hr,ar,lg=folk(co,M,S,1);wm=TX('ey_','#120d18',.05);eye=sph('ey',.032,6)
    pos=[];rows=[(1.75,7,2.25),(2.55,8,2.75),(3.35,9,2.85),(4.15,8,2.45),(4.95,5,1.5),(5.9,2,.7)]
    for z,m,w in rows:
        for i in range(m):u=(i/(m-1)*2-1) if m>1 else 0;pos.append((u*w,-.45-1.25*math.sqrt(max(0,1-u*u))*(1-.35*abs(z-3.3)/2),z))
    pos.append((-.0,-2.3,3.0))
    pos=pos[:39]
    for i,(x,y,z) in enumerate(pos):
        q=obj('f',None,co);ph=R.uniform(0,6);lean=.30*x/2.8;x0,y0,z0=x+R.uniform(-.1,.1),y+R.uniform(-.12,.12),z+R.uniform(-.12,.12);t0=(n+.02*i) if 0 else -1
        anim(q,loc=lambda t,x=x0,y=y0,z=z0,ph=ph:(x+.05*math.sin(t*7+ph),y+.06*math.sin(t*5+ph),z+.04*math.sin(t*14+ph)),rot=lambda t,l=lean,ph=ph,y=y0:(.18+.08*math.sin(t*6+ph),l+.10*math.sin(t*7+ph),.3*math.sin(ph)))
        obj('fb',b.copy(),q,R.choice(M));h=obj('fh',hd.copy(),q,R.choice(S));h.location=(0,0,.62);h=obj('fr',hr.copy(),q,R.choice(HR));h.location=(0,.05,.68)
        for s in(-1,1):
            e=obj('ey',eye.copy(),q,wm);e.location=(s*.085,-.215,.64)
            a=obj('fa',ar.copy(),q,S[i%4]);a.location=(s*.27,0,.25);up=(s*(1 if x<0 else -1)>0);a.rotation_euler=((-.3,s*.35,0) if up else (pi*.85,s*.5,0));l=obj('fl',lg.copy(),q,HR[0] if i%2 else M[3]);l.location=(s*.13,0,-.5);l.rotation_euler=(pi-.25+.2*s,0,0)
    rt=lambda t:Matrix.Translation(sh(t)+V((1.95+.10*math.sin(t*5),-2.35,2.35+.08*math.sin(t*9))))@Matrix.Rotation(.42+.10*math.sin(t*4),4,'Y')@Matrix.Rotation(-.25,4,'Z')@Matrix.Diagonal((.62,.62,.62,1))
    Hero(rt,lambda t:{'hl':V((-.95,.35,1.05)),'hr':V((1.05,-.45,.45)).lerp(V((1.0,-.5,1.25+.15*math.sin(t*13))),eio(seg(t,j+.2,j+.45))),'fl':V((-.30,.30+.15*math.sin(t*7),-1.2)),'fr':V((.42,.10+.25*math.sin(t*6),-1.25))},look=lambda t:(-.15,-.05),blink=(.7,2.3),wind=(-11,3,2),grav=6)
    pl=obj('pole');bx('p',dk,(0,-6.4,4),(.22,.22,9),.03,pl);bx('p',dk,(0,-4.5,8),(.16,4,.16),.03,pl);anim(pl,loc=lambda t:(26-((X(t)*1.3)%52),0,0))
    l=bpy.data.lights.new('sn','SUN');l.energy=3.6;l.color=lin('#fff0d0');l.angle=.03;o=obj('sn',l);o.rotation_euler=V((.45,.75,-.85)).to_track_quat('-Z','Y').to_euler();light('AREA',(-6,-9,3),(0,0,3),700,'#ffc9e0',5,None,False)
    cp=path([(0,(-6.5,-6.0,2.2)),(n,(-2.6,-10.2,2.6)),(j,(-1.0,-10.6,3.0)),(j+1.2,(1.6,-9.3,3.5)),(D,(2.6,-8.8,3.7))]);lk=path([(0,(-.6,0,3.2)),(n,(0,-.5,4.2)),(D,(.2,-.8,4.1))])
    cam=camera(lambda t:tuple(cp(t)+sh(t)*.8),lambda t:tuple(lk(t)),lambda t:27,roll=lambda t:.05*math.sin(t*2.1))
    camtext(cam,'FOLLOWERS?',.82,TX('cw_','#ffffff',.95),.06,z=4.35,d=9,out=n-.03,ext=.12);camtext(cam,'40',2.3,TX('yl4','#ffd02e',.95),n,z=3.35,d=9,ext=.22,step=.05)
# ---------------------------------------------------------------- 4: the curtain
def curt(sd,op,mt,W=6.6,Hh=11.4):
    nx,nz=90,10;v=[];f=[]
    for i in range(nx+1):
        for k in range(nz+1):u=i/nx;v.append((sd*u*W,.28*math.sin(u*62)+.12*math.sin(u*23+k*.3),k/nz*Hh))
    for i in range(nx):
        for k in range(nz):a=i*(nz+1)+k;f.append((a,a+nz+1,a+nz+2,a+1))
    o=obj('cur',mesh('cur',v,f),None,mt);o.location=(0,3,0)
    anim(o,loc=lambda t:(sd*(W+.6)*op(t),3,0),scale=lambda t:(1-.62*op(t),1+1.2*op(t),1));return o
def s4(D,g=.0,a=1.2,b=2.35,d=5.0,y=6.1,o=7.3):
    setup('s4',D,.12);world('#140c2c',.5);floor('#5a2230','#4c1c2a',.25);op=lambda t:eio(seg(t,o,o+.55));vm=mat('vel','#c01636',.75);bsdf(vm).inputs['Sheen Weight'].default_value=.6
    for s in(-1,1):curt(s,op,vm)
    bx('pel',vm,(0,2.6,9.9),(13,.9,1.7),.25);gd=mat('gd','#ffc21f',.25,.6,coat=.5);bx('up',mat('upm','#1c0f33',.9),(0,2.9,17.5),(50,.5,14),.05);[bx('sd',bpy.data.materials['upm'],(q_*12.2,3.1,8),(13,.5,24),.05) for q_ in(-1,1)]
    if 1:pass
    for k in range(15):q=obj('ts',sph('ts',.22,10,1.3),None,gd);q.location=(-6.3+k*.9,2.1,9.0)
    # what everyone has seen
    wt=TX('ct','#ffffff',.95)
    for i,(s,c) in enumerate(CARD[:4]):
        x=(-2.55,-2.55,2.55,2.55)[i];yy=.5;zz=(1.55,3.25)[i%2];q=obj('st');bx('stp',mat('stp%d'%i,'#e0b050',.35,.5),(0,.1,1.6),(.12,.12,3.2),.03,q);cd=obj('cdq',rbox('cdq',1.75,.14,1.3,.04,2,.2),q,mat('cdm%d'%i,c,.35,coat=.6));h=obj('ch',None,cd);h.location=(0,-.09,-.17);text(s,min(.5,1.6/len(s)*1.2),wt,parent=h,ext=.02,bev=.004)
        anim(cd,loc=lambda t,i=i,zz=zz:(0,0,zz+.12*math.exp(-7*max(0,t-a-.18*i))*math.sin(18*max(0,t-a-.18*i))),rot=lambda t,i=i:(0,0,TAU*eo(seg(t,a+.18*i,a+.18*i+.55))));anim(q,loc=lambda t,x=x,yy=yy:(x*(1+1.6*eio(seg(t,d-.3,d+.1))),yy,0))
    hx=lambda t:mix(0,-1.75,eio(seg(t,d-.15,d+.3)));hop=lambda t:.55*math.sin(pi*seg(t,g+.12,g+.42))
    R0=lambda t:Matrix.Translation((hx(t),-.6,1.62+hop(t)+.02*math.sin(t*6.5)))@Matrix.Rotation(mix(.0,.55,eio(seg(t,o-.2,o+.1)))+.1*math.sin(t*2),4,'Z')
    Hero(R0,seqp([(-1,HIP),(g+.12,UPA),(a,PTL),(a+.45,PTR),(b,SHRUG),(b+1.1,dict(hl=P_(-.62,-.38,-.40),hr=P_(.45,.55,.95))),(d,HIP),(y,dict(hl=P_(-.95,-.75,.75),hr=P_(.95,-.75,.75))),(o-.45,GRB),(o-.08,dict(hl=P_(-.80,-.2,-.42),hr=P_(.75,-.35,-.15)))]),look=lambda t:(.35*math.sin(pi*seg(t,a,a+.9)*2)*(a<t<a+.9),-.08),blink=(.9,2.4,4.4,6.0),floor=0)
    # idea bulb
    gl=mat('blb','#ffe9a0',.1,emit=6);bl=obj('bulb');obj('b1',sph('b1',.42,16),bl,gl);q=obj('b2',lathe('b2',[(0,0),(.17,0),(.19,.38),(0,.40)],20),bl,mat('bs','#b9bdd0',.3,.7));q.location=(0,0,.36);cq=curve('bw',[(0,0,.7),(0,0,8)],.025,False,bl,mat('bwm','#0c0b18',.5));anim(bl,loc=lambda t:(.95,-.5,mix(9,4.55,back(seg(t,g-.05,g+.28),1.4))+5*eio(seg(t,b+1.0,b+1.4))),rot=lambda t:(0,.12*math.sin(t*5),0));pl=light('POINT',(.95,-.8,4.4),None,240,'#ffe0a0',.4,None);bake(pl.data,'energy',lambda t:260*seg(t,g+.2,g+.25)*(1-seg(t,b+1.0,b+1.2)),1)
    # rope he pulls
    rp=mat('rp','#e0b050',.7);ro=obj('ro');curve('ro',[(0,0,0),(0,0,9)],.05,False,ro,rp);q=obj('rk',sph('rk',.17,10),ro,gd);anim(ro,loc=lambda t:(mix(4,-1.05,eio(seg(t,d,d+.4))),-1.0,3.45-1.25*eio(seg(t,o-.08,o+.12))+1.25*eio(seg(t,o+.2,o+.6))))
    q=obj('qm');text('?',4.2,TX('qmt','#ffd02e',.9),parent=q,ext=.25,bev=.05);anim(q,loc=lambda t:(0,1.9,4.1),scale=lambda t:0 if t<b+1.0 or t>d-.2 else back(seg(t,b+1.0,b+1.25),1.8)*(1-seg(t,d-.35,d-.2)),rot=lambda t:(0,.12*math.sin(t*4),0))
    # light behind the curtain
    wl=glow('day','#e9fff0',4.);k=obj('day',rbox('day',30,.2,24,.05,1),None,wl);k.location=(0,9,8);bl2=light('AREA',(0,7.5,5),(0,-4,2),10,'#d8ffe4',6);bake(bl2.data,'energy',lambda t:6000*op(t),1)
    a1=light('SPOT',(-3,-9,11),(0,-.6,2),4200,'#fff0dc');a1.data.spot_size=.55;a1.data.shadow_soft_size=.4;light('AREA',(-7,-5,7),(0,1,2),800,'#ff9a6a',4);light('AREA',(7,-5,7),(0,1,2),700,'#8f7bff',4)
    cp=path([(0,(1.9,-7.6,2.0)),(a,(.3,-10.4,2.9)),(b,(-.6,-10.6,3.1)),(b+1.2,(0,-8.6,2.9)),(d,(-.7,-8.2,2.7)),(y,(.2,-9.4,3.0)),(o,(0,-9.8,3.2)),(D-.12,(0,-1.5,4.2)),(D,(0,1.0,4.4))]);lk=path([(0,(.2,-.4,3.5)),(a,(0,0,3.5)),(b+1.2,(0,0,3.8)),(d,(-.2,0,3.7)),(o,(0,.5,3.9)),(D,(0,9,4.6))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[o+.05],.12,7)),lambda t:tuple(lk(t)),lambda t:mix(26,20,eio(seg(t,o,D))),roll=lambda t:.05*math.sin(t*1.4))
    camtext(cam,'DEVELOPER',.86,TX('dv','#6dffce',.95),d+.12,z=4.25,d=9,out=y-.03,ext=.14);camtext(cam,'9 SAAL SE',1.0,TX('dy','#ffd02e',.95),y-.02,z=4.2,d=9,out=o-.25,ext=.16)
# ---------------------------------------------------------------- 5: day 1 against day 3 (real screenshots)
def s5(D,k=.95,m=1.6):
    setup('s5',D,.05);world('#0e2b1c',.6);floor('#1c7a3c','#23894a',.8);R=random.Random(3);bk=[glow('bk%d'%i,c,2.6) for i,c in enumerate(('#ffe9b0','#9fe8ff','#ff9ac0','#b8ffcf'))];bs=sph('bk',.5,10)
    for i in range(46):o=obj('bk',bs.copy(),None,R.choice(bk));o.location=(R.uniform(-22,22),R.uniform(20,30),R.uniform(1,24));o.scale=(R.uniform(.5,1.5),)*3
    ph=obj('ph');cs=mat('cs','#0c0e1c',.25,.4,coat=1.);obj('bd',rbox('bd',3.85,.34,8.2,.08,4,.5),ph,cs)
    sa=obj('sa',imgplane('sa',HERE+'/d1.jpg',3.5,7.78,1.15,.35),ph);sa.location=(0,-.19,0);ims=[]
    for n_ in('d3a','d3b','d3c'):
        q=obj(n_,imgplane(n_,HERE+f'/{n_}.jpg',7.78,3.5,1.15,.35),ph);q.location=(0,-.20,0);q.rotation_euler=(0,pi/2,0);ims.append(q)
    sw_=m-.02;t2=m+(D-m)*.40;t3=m+(D-m)*.72;anim(sa,scale=lambda t:1 if t<sw_ else 0)
    for q,(x0,x1) in zip(ims,((sw_,t2),(t2,t3),(t3,99))):anim(q,scale=lambda t,x0=x0,x1=x1:1 if x0<=t<x1 else 0)
    rz=lambda t:-pi/2*back(seg(t,m-.22,m+.16),1.1)
    big=lambda t:mix(.78,.80,seg(t,0,m))*(1+.0*t)
    anim(ph,loc=lambda t:(0,0,mix(4.15,4.35,seg(t,m-.2,m+.2))+.08*math.sin(t*3)),rot=lambda t:(-.04*math.sin(t*2),rz(t),TAU*eio(seg(t,m-.24,m+.18))+.16*math.sin(t*2.2)*(1-.5*seg(t,m,m+.3))),scale=lambda t:mix(.84,.775,eio(seg(t,m-.2,m+.1)))+.05*math.exp(-6*max(0,t-t2))*(t>t2)+.05*math.exp(-6*max(0,t-t3))*(t>t3))
    Hero(stand(1.95,-1.35,-.25),seqp([(-1,PTL),(k,SHRUG),(m,UPA),(m+.8,PTL)],bob=.07),look=lambda t:(-.35*(1-seg(t,m+.5,m+.7)),-.18),blink=(.5,2.),floor=0)
    sparks(120,m+.1,(0,-.4,4.3),glow('cf','#ffd02e',6),5,(5,13),1.1,9,.07);shock(m+.1,(0,.4,4.3),glow('rg','#eafff6',6),9,.5,(0,0,0),.012)
    light('AREA',(-5,-8,9),(0,0,3),1200,'#fff0dc',4);light('AREA',(6,-4,5),(1,0,3),700,'#7fffc0',4);light('AREA',(0,8,9),(0,0,4),900,'#9fd0ff',5)
    cp=path([(0,(-2.2,-9.4,2.2)),(m-.2,(-.5,-9.7,3.0)),(m+.2,(0,-9.4,3.4)),(D,(.7,-8.9,3.6))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[.05,m+.1],.16,8)),lambda t:(0,0,3.75),lambda t:25,roll=lambda t:.05*math.sin(t*1.7))
    camtext(cam,'DIN 1',1.0,TX('a1','#ff7a6a',.95),k-.55,z=4.5,d=9,out=m-.22,ext=.16);camtext(cam,'DIN 3',1.25,TX('a3','#ffd02e',.95),m+.02,z=3.35,d=9,ext=.18)
# ---------------------------------------------------------------- the ground, with the real players of the game
def ground(yb=24):
    m=mat('grs','#3f9a3a',.9);o=obj('grs',mesh('grs',[(-70,-40,0),(70,-40,0),(70,60,0),(-70,60,0)],[(0,1,2,3)],False),None,m);nt=m.node_tree;g=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs['Position'],sp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;nt.links.new(g.outputs['Position'],n.inputs['Vector']);f=ma(nt,'GREATER_THAN',ma(nt,'FRACT',ma(nt,'DIVIDE',ma(nt,'ADD',sp.outputs[0],sp.outputs[1]),7.)),.5);f=ma(nt,'ADD',ma(nt,'MULTIPLY',f,.6),ma(nt,'MULTIPLY',n.outputs[0],.5));mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(f,mx.inputs['Factor']);mx.inputs[6].default_value=(*lin('#2f8a34'),1);mx.inputs[7].default_value=(*lin('#5cb84a'),1);nt.links.new(mx.outputs[2],bsdf(m).inputs['Base Color'])
    pt=mat('pit','#d9bf8a',.9);bx('pit',pt,(0,4,.01),(5.2,34,.03),.01);wl=mat('wl','#fffaf0',.7,emit=.2)
    bx('cr',wl,(0,-1.4,.035),(5.0,.10,.02),.005);bx('cr',wl,(0,14,.035),(5.0,.10,.02),.005)
    # stands: tiers and fans
    st=mat('std','#3a4a8a',.8);wh=mat('stw','#e9edf7',.6);R=random.Random(6);C=['#ff8a12','#ffc21f','#1f6fe0','#e5383b','#f5f2ea','#23b58a','#e0409a'];M=[mat('fan%d'%i,c,.8) for i,c in enumerate(C)]+[mat('fsk','#a9683f',.7),mat('fsk2','#c98a5e',.7)];v=[];f=[];mi=[]
    def box(c,s,mt):
        k=len(v);x,y,z=c;a,b,d=s
        for q in((-a,-b,-d),(a,-b,-d),(a,b,-d),(-a,b,-d),(-a,-b,d),(a,-b,d),(a,b,d),(-a,b,d)):v.append((x+q[0],y+q[1],z+q[2]))
        for q in((0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)):f.append(tuple(k+z_ for z_ in q));mi.append(mt)
    for r in range(15):
        z=2.6+r*.95+(1.9 if r>6 else 0);y=yb+r*1.0+(1.5 if r>6 else 0);bx('tr',st,(0,y+.6,z-.45),(90,1.1,.9),.03)
        for i in range(88):
            x=-38+i*.87+R.uniform(-.15,.15)
            if R.random()<.93:j=R.uniform(0,.12);box((x,y+.1,z+.42+j),(.27,.16,.36),R.randrange(7));box((x,y+.05,z+.98+j),(.15,.15,.17),7+R.randrange(2));
            if R.random()<.35:box((x-.3,y,z+1.05),(.06,.06,.3),7);box((x+.3,y,z+1.05),(.06,.06,.3),7)
    fa=obj('fans',mesh('fans',v,f,False));[fa.data.materials.append(q) for q in M]
    for p,q in zip(fa.data.polygons,mi):p.material_index=q
    anim(fa,loc=lambda t:(0,0,.10*abs(math.sin(t*8))));bx('mid',wh,(0,yb+7.4,10.3),(90,.5,1.3),.05);bx('rf',wh,(0,yb+13,22.5),(90,12,.5),.1)
    nm=['CHAI ROCKET','GOOGLY GUMS','TUKTUK GO','MANGO BOLT','SKYLARK SODA'];cc=['#e5383b','#7a2f8f','#1f6fe0','#ffb400','#14957a']
    for i in range(9):h=bx('bd',mat('bd%d'%i,cc[i%5],.4,emit=.35),(-32+i*8,yb-1.6,1.05),(7.9,.3,1.9),.05);q=obj('bt',None,h);q.location=(0,-.2,-.38);text(nm[i%5],.95,TX('bdt','#fffaf0',.95) if 'bdt' not in bpy.data.materials else bpy.data.materials['bdt'],parent=q,ext=.02,bev=.004)
    for x in(-26,26):
        bx('ms',wh,(x,yb+16,15),(.8,.8,30),.05);fl=glow('fl%d'%x,'#fffbe8',9)
        for i in range(4):
            for j_ in range(3):bx('fl',fl,(x+(i-1.5)*1.5,yb+15,29+j_*1.4),(1.1,.3,1.0),.05)
    l=bpy.data.lights.new('sn','SUN');l.energy=3.7;l.color=lin('#fff0d4');l.angle=.02;o=obj('sn',l);o.rotation_euler=V((.55,.8,-.95)).to_track_quat('-Z','Y').to_euler();light('AREA',(-7,-9,6),(0,0,2),900,'#fff0dc',5,None,False);light('AREA',(7,-7,5),(0,0,2),500,'#bfe0ff',5,None,False)
_TM=[None]
def player(role,act,loc,yaw,off=0,scale=2.0,speed=1.):
    """yaw 0 faces the camera (-Y); may be a function"""
    fp=HERE+'/cric.blend'
    with bpy.data.libraries.load(fp) as (a,b):b.objects=['Armature',role];b.actions=[act]
    ar,me=b.objects;ac=b.actions[0]
    for o in(ar,me):bpy.context.scene.collection.objects.link(o)
    r=obj('pl');rs=ar.matrix_world.copy();ar.parent=r;s=scale;f=yaw if callable(yaw) else (lambda t:yaw);L_=loc if callable(loc) else (lambda t:loc);anim(r,loc=L_,rot=lambda t:(0,0,f(t)),scale=lambda t:s)
    ad=ar.animation_data_create();ad.action=None;tr=ad.nla_tracks.new();st=tr.strips.new(act,-int(off)-1,ac)
    try:
        if not st.action_slot:st.action_slot=ac.slots[0]
    except Exception as e:print('slot',e)
    st.scale=1/speed;st.repeat=12;st.extrapolation='HOLD';return r
def stumps(x,y,brk=None,seed=1):
    w=mat('stk','#f0c070',.4,coat=.5) if 'stk' not in bpy.data.materials else bpy.data.materials['stk'];m=lathe('stk',[(0,0),(.07,0),(.075,1.4),(.05,1.5),(0,1.5)],14);R=random.Random(seed)
    for i in range(3):
        o=obj('stk',m.copy(),None,w);p=V((x+(i-1)*.30,y,0))
        if brk is None:o.location=p;continue
        vv=V((R.uniform(-3,3)+(i-1)*2,R.uniform(-4.5,-1),R.uniform(5,8)));ww=V((R.uniform(-9,9),R.uniform(-9,9),R.uniform(-6,6)))
        def lo(t,p=p,vv=vv):b=max(0,t-brk);q=p+vv*b-V((0,0,7*b*b));q.z=max(q.z,.08);return tuple(q)
        anim(o,loc=lo,rot=lambda t,vv=vv,ww=ww:tuple(ww*min(max(0,t-brk),vv.z/7)))
    for i in range(2):
        o=obj('bail',rbox('bail',.30,.07,.07,.02,1),None,w);p=V((x+(i-.5)*.30,y,1.54))
        if brk is None:o.location=p;continue
        vv=V(((i-.5)*7,R.uniform(-3,0),R.uniform(7,10)))
        def lo(t,p=p,vv=vv):b=max(0,t-brk);q=p+vv*b-V((0,0,7*b*b));q.z=max(q.z,.05);return tuple(q)
        anim(o,loc=lo,rot=lambda t:(12*max(0,t-brk),9*max(0,t-brk),0))
def s6(D,u=1.3):
    setup('s6',D,.02);world('#8fcfff',.72);ground();B=pi
    player('Batter','Bat_Stance_Loop',(.35,.9,0),B,5);player('Bowler','Celebrate_Loop',(2.1,2.1,0),B+.1,20);player('Umpire','Umpire_Six',(-1.5,3.4,0),B-.1,18);player('FielderB','Clap_Loop',(.55,5.2,0),B,40);player('FielderC','Field_Ready_Loop',(-1.0,7.4,0),B+.15,3);player('Keeper','Keep_Crouch_Loop',(3.0,5.6,0),B-.2,11);stumps(.75,-.7)
    wk=lambda t:mix(-5.2,-1.75,eo(seg(t,.05,u-.35)));ws=lambda t:1-seg(t,u-.5,u-.3)
    base=seqp([(-1,REST),(u-.25,SHRUG),(u+.75,PALM)])
    def ps(t):
        r=base(t);w=ws(t);s=math.sin(t*13);r['fl']=V((-.34,-.45*s*w,-1.38+.18*max(0,math.cos(t*13))*w));r['fr']=V((.34,.45*s*w,-1.38+.18*max(0,-math.cos(t*13))*w));r['hl']=r['hl']+V((0,.35*s*w,0));r['hr']=r['hr']-V((0,.35*s*w,0));return r
    Hero(lambda t:Matrix.Translation((wk(t),-3.0,1.62+.06*abs(math.sin(t*13))*ws(t)))@Matrix.Rotation(mix(1.45,mix(2.5,.10,eio(seg(t,u+.45,u+.7))),eio(seg(t,u-.55,u-.2))),4,'Z'),ps,look=lambda t:(-.05,.10*seg(t,u+.8,u+1.)),blink=(.5,1.9),squint=lambda t:.6*seg(t,u+.8,u+1.),floor=0)
    cp=path([(0,(2.4,-10.6,3.2)),(u-.2,(1.1,-10.2,2.9)),(u+.3,(.6,-9.8,2.8)),(D,(.0,-9.7,2.7))]);lk=path([(0,(0,2,3.4)),(u,(.1,1,3.6)),(D,(.0,0,3.7))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[u],.14,8)),lambda t:tuple(lk(t)),lambda t:mix(26,25,seg(t,0,D)),roll=lambda t:.04*math.sin(t*1.9))
    camtext(cam,'ULTE',1.55,TX('ul','#ffd02e',.95),u,z=4.05,d=9,ext=.2);camtext(cam,'KHADE THE',.72,TX('u2','#ffffff',.95),u+.28,z=3.05,d=9,ext=.12)
def s7(D,a=1.15,b=2.0,q=3.0):
    setup('s7',D,.02);world('#8fcfff',.72);ground();tn=lambda y0,k:(lambda t:y0+pi*(1-back(seg(t,.12+.07*k,.45+.07*k),1.1)))
    player('Batter','Bat_Wait_Loop',(-2.35,1.4,0),tn(.15,0),30);player('Bowler','Celebrate_Loop',(2.35,1.5,0),tn(-.15,1),20);player('Umpire','Clap_Loop',(-1.3,4.0,0),tn(.0,2),18);player('FielderB','Celebrate_C_Loop',(1.35,4.2,0),tn(0,3),40);player('Keeper','Keep_Crouch_Loop',(3.6,3.7,0),tn(-.2,2),11);player('FielderC','Clap_Loop',(-3.7,4.2,0),tn(.2,4),3)
    stumps(1.35,-1.6,b,4);bl=obj('ball',sph('ball',.14,14),None,mat('ball','#d01f2a',.3,coat=.7));hv=V((1.35,-1.6,1.0))
    anim(bl,loc=lambda t:tuple(hv+V((-3.2,9.5,2.5))*max(0,b-t)*1.6) if t<b else tuple(hv+V((1.6*(t-b)*2,-3*(t-b),max(-.9,2*(t-b)-5*(t-b)**2)))),scale=lambda t:1 if t>b-.6 else 0)
    sparks(60,b,tuple(hv),glow('spk','#ffd27a',9),3,(4,10),.7,11,.05)
    Hero(stand(-.25,-1.9,0,sq=lambda t:.16*math.exp(-((t-b-.12)/.12)**2)),seqp([(-1,HIP),(.15,SHRUG),(a,PTC),(b+.05,dict(hl=P_(-.55,-.35,1.05),hr=P_(.55,-.35,1.05))),(q-.1,PTC),(q+.75,SHRUG)]),look=lambda t:(-.55*eio(seg(t,b,b+.12))*(1-eio(seg(t,q-.25,q-.05))),-.10+.05*math.sin(t*5)),blink=(.8,1.8,3.2,4.2),floor=0)
    # three boards rise with the question
    for i,(s,c) in enumerate((('BATTER','#ff8a12'),('BOWLER','#1f6fe0'),('CROWD','#e0409a'))):
        g=obj('sg');x=(i-1)*1.60;bx('sp',mat('spm%d'%i,'#8a5a34',.6),(0,.12,-.9),(.14,.14,1.8),.03,g);bx('sb',mat('sbm%d'%i,c,.35,coat=.6,emit=.25),(0,0,.45),(1.50,.16,.86),.08,g);h=obj('sh',None,g);h.location=(0,-.10,.30);text(s,.30,TX('sbt%d'%i,'#fffaf0',.95),parent=h,ext=.02,bev=.004);h=obj('sn',None,g);h.location=(0,-.10,1.05);t1=q+.55+.14*i
        anim(g,loc=lambda t,x=x,t1=t1:(x-.1,-3.7,mix(-2.6,.95,back(seg(t,t1,t1+.28),1.5))+.03*math.sin(t*5+x)),rot=lambda t,i=i:(0,.05*math.sin(t*4+i*2),0))
    cp=path([(0,(-1.6,-9.6,2.4)),(a,(-.6,-9.0,2.6)),(b,(.5,-9.2,2.6)),(q,(.1,-9.9,2.8)),(D,(0,-10.4,2.9))]);lk=path([(0,(0,0,3.4)),(q,(0,0,3.6)),(D,(0,0,3.55))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[b],.22,8)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.03*math.sin(t*1.6))
    camtext(cam,'PEHLE KYA',.88,TX('q1','#ffffff',.95),q+.02,z=4.45,d=9,ext=.14);camtext(cam,'THEEK KARUN?',.80,TX('q2','#ffd02e',.95),q+.30,z=3.45,d=9,ext=.14)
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
