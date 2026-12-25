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

def pic(fn,sx,sz,par,loc,rot=(0,0,0),e=1.,r=0,n=[0]):
    n[0]+=1;o=obj('pc',imgplane('pc%d'%n[0],HERE+'/'+fn,sx,sz,e,r),par);o.location=loc;o.rotation_euler=rot;return o
def phone(fn,s=1.,e=1.,par=None):
    h=obj('phn',None,par);o=obj('phb',rbox('phb',1.06,.10,2.12,.04,3,.16),h,mat('phb%d'%len(bpy.data.objects),'#10121f',.2,.5,coat=1.));pic(fn,.98,1.96,h,(0,-.056,0),e=e,r=.12);h.scale=(s,)*3;return h
def sad(H,*spans):
    mo=next(o for o in bpy.data.objects if o.name.startswith('mo') and o.parent==H.hd);on=lambda t:any(a<=t<b for a,b in spans)
    anim(mo,scale=lambda t:0 if on(t) else 1);f=curve('mof',[(.11*math.cos(a),-.55,-.24+.08*math.sin(a)) for a in [pi*k/10 for k in range(11)]],.017,False,H.hd,bpy.data.materials['hm']);anim(f,scale=lambda t:1 if on(t) else 0)
def sit(rx=0):return dict(fl=P_(-.36,-.80,-1.0),fr=P_(.36,-.80,-1.0))
def seated(keys,tr=.2,bob=.03):
    f=seqp(keys,tr,bob)
    def g(t):r=f(t);r['fl']=V((-.36,-.82,-1.02));r['fr']=V((.36,-.82,-1.02));return r
    return g
def wood(n,c,c2,s=(1.,8.,1.)):
    m=mat(n,c,.5,coat=.15);nt=m.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=s;nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=5;r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[1].position=.68;e[0].color=(*lin(c),1);e[1].color=(*lin(c2),1);nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],nz.inputs['Vector']);nt.links.new(nz.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],bsdf(m).inputs['Base Color']);return m
def rough_wall(n,c,c2,sc=.8,b=.12):
    m=mat(n,c,.85);nt=m.node_tree;g=nt.nodes.new('ShaderNodeNewGeometry');z=nt.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc;z.inputs['Detail'].default_value=6;nt.links.new(g.outputs['Position'],z.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[1].position=.7;e[0].color=(*lin(c),1);e[1].color=(*lin(c2),1);nt.links.new(z.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],bsdf(m).inputs['Base Color']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=b;z2=nt.nodes.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=9;nt.links.new(g.outputs['Position'],z2.inputs['Vector']);nt.links.new(z2.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],bsdf(m).inputs['Normal']);return m
def tiled(n,c,c2,s=1.6):
    m=mat(n,c,.28,coat=.3);nt=m.node_tree;g=nt.nodes.new('ShaderNodeNewGeometry');b=nt.nodes.new('ShaderNodeTexBrick');b.offset=0;b.inputs['Scale'].default_value=1/s;b.inputs['Brick Width'].default_value=1;b.inputs['Row Height'].default_value=1;b.inputs['Mortar Size'].default_value=.012;b.inputs['Color1'].default_value=(*lin(c),1);b.inputs['Color2'].default_value=(*lin(c2),1);b.inputs['Mortar'].default_value=(*[x*.35 for x in lin(c)],1);nt.links.new(g.outputs['Position'],b.inputs['Vector']);nt.links.new(b.outputs[0],bsdf(m).inputs['Base Color']);return m
def plane(mt,sx,sy,loc=(0,0,0)):o=obj('pn',mesh('pn',[(-sx,-sy,0),(sx,-sy,0),(sx,sy,0),(-sx,sy,0)],[(0,1,2,3)],False),None,mt);o.location=loc;return o
def cyl(n,r,h,m,loc,par=None,seg_=28,r2=None):o=obj(n,lathe(n,[(0,0),(r,0),(r2 or r,h),(0,h)],seg_),par,m);o.location=loc;return o
def bug(par=None,s=1.):
    """a real 'bug': shiny beetle with waving legs"""
    b=obj('bug',None,par);b.scale=(s,)*3;sh=mat('bgs','#8a1420',.15,.2,coat=1.);bl=mat('bgb','#14101c',.3,coat=.6);wh=mat('bgw','#ffffff',.3,emit=.4)
    o=obj('b1',sph('b1',.30,14,.55),b,sh);o.location=(0,.05,.20);o.scale=(.85,1.15,1);o=obj('b2',sph('b2',.17,12,.8),b,bl);o.location=(0,-.36,.20)
    for x in(-.08,.08):o=obj('be',sph('be',.055,8),b,wh);o.location=(x,-.49,.27);o=obj('bp',sph('bp',.026,6),b,bl);o.location=(x,-.54,.275)
    curve('bl',[(0,-.25,.37),(0,.05,.385),(0,.36,.24)],.012,False,b,bl)
    for sd in(-1,1):
        for k in range(3):l=curve('lg',[(0,0,0),(sd*.22,0,.10),(sd*.36,-.03,-.16)],.022,False,b,bl);l.location=(sd*.2,-.18+.2*k,.17);anim(l,rot=lambda t,k=k,sd=sd:(0,0,.38*math.sin(t*22+k*2.1+(sd>0)*1.6)))
        l=curve('an',[(0,0,0),(sd*.10,-.14,.12),(sd*.14,-.26,.10)],.012,False,b,bl);l.location=(sd*.06,-.46,.30);anim(l,rot=lambda t,sd=sd:(.25*math.sin(t*9+sd),0,0))
    return b
def appbox(par,c,label,icon=None,s=1.,n=[0]):
    n[0]+=1;b=obj('ab',None,par);b.scale=(s,)*3;obj('abx',rbox('abx',1.35,1.0,1.35,.06,3),b,mat('abm%d'%n[0],c,.4,coat=.5))
    if icon:pic(icon,.86,.86,b,(0,-.505,.14),e=.95,r=.18)
    h=obj('at',None,b);h.location=(0,-.51,-.53);text(label,min(.30,1.18/len(label)*1.55),TX('at%d'%n[0],'#ffffff',.95),parent=h,ext=.012,bev=.003);return b
# ---------------------------------------------------------------- set: home room at night
def room(night=True):
    w=rough_wall('wl','#c9b49a' if night else '#e8d8bd','#bda68c' if night else '#dfcdb0');plane(tiled('ft','#b9a48c','#c4b098'),14,14)
    bx('bw',w,(0,3.6,5),(22,.2,10),.02);bx('sw',w,(-5.4,-1,5),(.2,10,10),.02);bx('cl',mat('clg','#8f8578' if night else '#efe8dc',.9),(0,-1,8.75),(22,12,.2),.02);bx('sk',mat('skt','#6b4a35',.6),(0,3.45,.2),(22,.1,.4),.02)
    # window with the building opposite
    fr=mat('wfr','#5a3d2a',.5);nx=glow('nx','#141d4a' if night else '#a9dcff',1.);nx['nh']=1
    bx('nt',nx,(2.55,3.42,5.6),(3.0,.06,3.3),.01);R=random.Random(5)
    for i in range(5):
        for j_ in range(5):
            if R.random()<.55:bx('nw',glow('nw%d%d'%(i,j_),R.choice(('#ffd27a','#ffe9b0','#8fd8ff')),2.2 if night else .3),(1.4+i*.58,3.37,4.35+j_*.62),(.30,.03,.34),.01)
    for x in(1.02,2.55,4.08):bx('wf',fr,(x,3.36,5.6),(.13,.14,3.5),.02)
    for z in(3.9,5.6,7.3):bx('wf',fr,(2.55,3.36,z),(3.2,.14,.13),.02)
    for k in range(6):bx('gr',mat('grl','#20202c',.5),(2.55,3.30,4.2+k*.56),(3.0,.04,.04),.01)
    cu=mat('cur','#c4553a',.8)
    for i in range(7):cyl('cu',.13,4.1,cu,(4.2+i*.2,3.25,3.6),seg_=12)
    # shelf, books, clothes on the chair
    wd=wood('wd','#7a4d2c','#9a663c');bx('sh',wd,(-3.0,3.15,5.7),(3.2,.7,.12),.02);R=random.Random(3);x=-4.4
    for i in range(12):h=R.uniform(.7,1.15);bx('bk',mat('bk%d'%i,R.choice(('#e5383b','#1f6fe0','#ffc21f','#23b58a','#f2ead8','#7a2f8f')),.6),(x,3.1,5.76+h/2),(.17,.5,h),.02,None,(0,R.uniform(-.06,.06),0));x+=.21
    cyl('pt',.26,.4,mat('pot','#c4693a',.7),(-1.9,3.1,5.76),r2=.33)
    for i in range(9):a=i*.7;curve('lf',[(-1.9,3.1,6.1),(-1.9+.3*math.cos(a),3.1+.2*math.sin(a),6.5),(-1.9+.55*math.cos(a),3.0+.3*math.sin(a),6.3)],.035,False,None,mat('lef','#2f8f46',.6) if i==0 else bpy.data.materials['lef'])
    # desk
    bx('dt',wd,(0,-1.0,1.72),(7.6,2.6,.16),.04)
    for x in(-3.6,3.6):
        for y in(-2.1,.1):bx('dl',mat('dlg','#e9e6e0',.5) if x<0 and y<0 else bpy.data.materials['dlg'],(x,y,.82),(.16,.16,1.65),.02)
    # laptop (no logo), lamp, chai glass, charger, bottle, earphones
    al=mat('alu','#8d93a3',.3,.8);lp=obj('lap');lp.location=(-1.75,-1.05,1.82);lp.rotation_euler=(0,0,.38);bx('lb',al,(0,0,.03),(1.9,1.3,.07),.02,lp);bx('kb',mat('kb','#14151f',.6),(0,.12,.075),(1.7,.7,.02),.01,lp);ls=bx('ls',al,(0,.78,.68),(1.9,.06,1.3),.02,lp,(-.22,0,0));pic('p_code.png',1.78,1.16,ls,(0,-.04,0),e=.9 if night else .7,r=.03)
    lm=mat('lmp','#ffc21f',.35,coat=.6);L_=obj('lamp');L_.location=(2.75,-.6,1.8);cyl('lb',.38,.09,lm,(0,0,0),L_);curve('la',[(0,0,.05),(.25,.1,1.0),(-.25,-.1,1.75)],.045,False,L_,al);o=obj('lh',lathe('lh',[(.10,.32),(.16,.30),(.42,-.14),(.38,-.14),(.12,.26)],36),L_,lm);o.location=(-.35,-.14,1.72);o.rotation_euler=(-.25,.35,0);o=obj('lbz',sph('lbz',.14,12),L_,glow('lbz','#ffe2a0',14 if night else 4));o.location=(-.38,-.16,1.66)
    gl=mat('gls','#d9f0ea',.05,trans=.0,alpha=.35,coat=1.);cyl('ch',.17,.36,mat('chai','#b5702f',.25,coat=.8),(1.55,-1.75,1.82),r2=.21);cyl('cg',.185,.52,gl,(1.55,-1.75,1.81),r2=.235)
    cyl('bo',.21,1.0,mat('btl','#2f7de0',.2,coat=.8,alpha=1),(3.25,-1.6,1.8));cyl('bc',.13,.2,mat('btc','#f5f2ea',.5),(3.25,-1.6,2.8))
    wh=mat('cbl','#f0eee8',.5);curve('cb',[(-3.6,-1.9,1.83),(-2.9,-2.0,1.83),(-2.3,-1.7,1.83),(-2.0,-2.05,1.83),(-1.2,-2.15,1.83),(-.6,-1.9,1.83),(-.75,-1.6,1.83),(-1.1,-1.75,1.83),(-.4,-2.1,1.83)],.026,False,None,wh);bx('ad',wh,(-3.0,-1.55,1.90),(.42,.42,.2),.05)
    bx('dy',mat('dia','#7a2f8f',.6),(.95,-.75,1.86),(.8,1.05,.12),.03,None,(0,0,-.25));curve('pn',[(.75,-.9,1.95),(1.2,-.55,1.95)],.03,False,None,mat('pen','#1f6fe0',.3))
    # chair back with a shirt thrown on it
    ck=mat('chr','#2b2f45',.6);bx('cb',ck,(0,1.75,2.7),(1.7,.16,1.9),.12);bx('cs',ck,(0,1.05,1.35),(1.7,1.5,.2),.08);cyl('cp',.09,1.2,al,(0,1.05,.1));bx('sr',mat('srt','#1f9fd0',.85),(.5,1.75,3.45),(.75,.36,.7),.12,None,(0,.12,0))
    if night:
        l=light('POINT',(2.35,-.85,3.3),None,230,'#ffb660',.25);l=light('AREA',(2.6,3.0,5.6),(0,-1,2),160,'#6f8dff',2.6);light('AREA',(-5,-6,7),(0,-.5,2.5),260,'#7a86d8',5,None,False);light('AREA',(5,-6,5),(0,-.5,2.5),200,'#ffb27a',4,None,False)
    else:
        light('AREA',(3.2,2.9,6.2),(-.6,-2,1.5),1100,'#fff0d0',2.6);light('AREA',(-5,-7,8),(0,-.5,2.5),1100,'#fff3e0',5);light('AREA',(6,-6,5),(0,-.5,2.5),520,'#ffd9b0',4,None,False)
def s1(D,h=1.55,g=2.2):
    """11:47 pm: the phone buzzes, two apps rise and burst"""
    setup('s1',D,.16);world('#2a2f5a',.5);room(True);wk=.62
    ph=phone('p_mail.png',1.0,1.25);bz=lambda t:(math.sin(t*170)*.018)*(1 if (t%.42)<.24 and t<1.35 else 0)
    anim(ph,loc=lambda t:(.12+bz(t),-1.62+bz(t+.3),1.86),rot=lambda t:(-pi/2,0,-.10+bz(t)*2.2))
    pl=light('POINT',(.1,-1.6,2.5),None,40,'#cfd8ff',.4);bake(pl.data,'energy',lambda t:75*(.75+.25*math.sin(t*20)*(t<1.3))*(1+.8*seg(t,h-.1,h+.1)),1)
    tl=lambda t:.52*(1-back(seg(t,wk,wk+.22),1.6))
    HL=lambda x:dict(hl=P_(-.72,-1.05,-.05+x),hr=P_(.72,-1.05,-.05+x))
    H_=Hero(lambda t:Matrix.Translation((0,.72-.10*seg(t,wk,wk+.2),1.72+.20*seg(t,wk,wk+.2)+.02*math.sin(t*5)))@Matrix.Rotation(tl(t),4,'X'),seated([(-1,HL(.0)),(wk,HL(.55)),(wk+.45,HL(-.1)),(h,dict(hl=P_(-1.0,-.75,.35),hr=P_(1.0,-.75,.35))),(g,dict(hl=P_(-.52,-.62,.92),hr=P_(.52,-.62,.92)))]),look=lambda t:(.0+.30*math.sin((t-h)*7)*(h<t<g)*.6,.42*seg(t,wk+.3,wk+.5)*(1-seg(t,h,h+.2))-.12*seg(t,h,h+.2)),blink=(wk+.1,wk+.32,g+.35),squint=lambda t:1.*(t<wk),floor=0);sad(H_,(wk+.28,99))
    for i,(fn,c) in enumerate((('i_eye.png','#e0409a'),('i_sort.png','#3b2590'))):
        q=obj('ic');bb=obj('icb',rbox('icb',1.25,.26,1.25,.06,3,.30),q,mat('icm%d'%i,c,.3,coat=.7));pic(fn,1.16,1.16,q,(0,-.137,0),e=.95,r=.26);x=(-1.28,1.28)[i];a=h+.10*i;b=g+.14*i
        anim(q,loc=lambda t,x=x,a=a:(.12+(x-.12)*eo(seg(t,a,a+.42)),-1.62-.75*eo(seg(t,a,a+.42)),1.9+2.75*back(seg(t,a,a+.45),1.3)+.05*math.sin(t*6+x)),rot=lambda t,a=a,x=x,b=b:(0,.05*math.sin(t*5)+.12*math.sin(t*75)*seg(t,b-.25,b),TAU*(1-eo(seg(t,a,a+.6)))),scale=lambda t,a=a,b=b:0 if t<a or t>=b else back(seg(t,a,a+.3),1.4)*(1+.18*seg(t,b-.12,b)))
        puff(b,(x,-2.3,4.65),mat('smk%d'%i,'#cfc6ff',.9,emit=.25),22,(1.5,5),.6,(.12,.42),3+i);sparks(46,b,(x,-2.3,4.65),glow('spk%d'%i,('#ff9ac0','#8f9bff')[i],7),5+i,(3,9),.8,9,.05);shock(b,(x,-2.3,4.65),glow('shk%d'%i,'#ffffff',4),2.2,.3,(0,0,0),.004)
    cp=path([(0,(.35,-3.15,3.55)),(.45,(.30,-3.7,3.9)),(wk+.35,(.25,-7.4,4.0)),(h+.25,(-.15,-8.9,3.9)),(D,(-.45,-8.2,3.8))]);lk=path([(0,(.10,-1.55,1.95)),(.4,(.10,-1.4,2.1)),(wk+.35,(.05,-.4,3.2)),(h+.25,(0,-.6,3.75)),(D,(0,-.6,3.8))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[g,g+.14],.22,8)+V((bz(t)*.5,0,0))),lambda t:tuple(lk(t)),lambda t:mix(30,31,seg(t,.3,1.2)),roll=lambda t:.05*math.sin(t*1.7)+.06*(1-eio(seg(t,0,1))))
    camtext(cam,'GAYAB',1.30,TX('gy','#ffd02e',.95),g+.02,z=-2.95,d=9,ext=.2)
# ---------------------------------------------------------------- set: the app store, as a kirana shop
def shop():
    plane(rough_wall('rdm','#8b7a68','#9c8a76',.5),40,40);wl=rough_wall('wsh','#e9c46a','#dfb45a');gr=rough_wall('wgr','#5aa9a0','#4c988f');pk=rough_wall('wpk','#d97a6a','#cc6c5e')
    for x,m in((-9.4,gr),(9.4,pk)):bx('nb',m,(x,3.2,5.5),(9.2,5,11),.05);bx('sd',mat('sdr%d'%x,'#7d8595',.4,.5),(x,.66,2.5),(5.5,.1,5),.02);[bx('sr',bpy.data.materials['sdr%d'%x],(x,.58,.2+k*.33),(5.5,.09,.05),.02) for k in range(15)];bx('ba',m,(x,.2,6.6),(7.5,1.4,.2),.03)
    bx('up',wl,(0,3.2,9.0),(9.6,5,4.6),.05);[bx('pl',wl,(s*4.4,1.0,3.4),(.8,.9,6.8),.05) for s in(-1,1)]
    inn=mat('inn','#7a5a3a',.7);bx('ibk',inn,(0,4.4,3.4),(8.4,.2,6.8),.02);bx('ifl',inn,(0,2.6,.55),(8.2,3.6,1.1),.02);wd=wood('wd','#8a5a34','#a87446')
    # board
    bx('sb',mat('sbb','#c8102e',.35,coat=.6),(0,.55,7.65),(8.6,.25,1.7),.06);h=obj('st');h.location=(0,.40,7.22);text('APP STORE',1.22,TX('sbt','#fff3dc',1.),parent=h,ext=.06,bev=.01);[bx('se',mat('sbe','#ffc21f',.4,emit=.3) if s<0 else bpy.data.materials['sbe'],(0,.42,7.65+s*.86),(8.7,.3,.09),.02) for s in(-1,1)]
    aw=[mat('aw0','#f5f2ea',.8),mat('aw1','#1f9f8a',.8)]
    for i in range(14):o=bx('aw',aw[i%2],(-4.03+i*.62,-.35,6.35),(.62,2.1,.07),.02,None,(.38,0,0));cyl('as',.31,.06,aw[i%2],(-4.03+i*.62,-1.31,5.95)).rotation_euler=(pi/2,0,0)
    # shelves with other people's boxes
    R=random.Random(8);M=[mat('bx%d'%i,c,.5) for i,c in enumerate(('#2f7de0','#23b58a','#ff8a3d','#7a4be0','#f2c14e','#e0409a','#17a2b8','#f2ead8'))]
    for r in range(4):
        z=2.35+r*1.08;bx('sf',wd,(0,3.9,z),(8.2,.9,.09),.02);x=-3.8
        while x<3.8:w=R.uniform(.45,.85);hh=R.uniform(.5,.85);bx('it',R.choice(M),(x+w/2,3.75,z+.05+hh/2),(w-.07,.55,hh),.04);x+=w
    for s in(-1,1):
        for k in range(8):o=obj('pk',sph('pk',.17,8,1.25),None,M[(k*3+s)%8]);o.location=(s*3.55,.55,5.75-k*.36)
        curve('st',[(s*3.55,.55,6.3),(s*3.55,.55,3.0)],.012,False,None,inn)
    bx('ct',wd,(0,.35,1.98),(7.6,1.7,.14),.04);bx('cf',mat('cfr','#1f6f8a',.5,coat=.3),(0,-.28,.98),(7.4,.2,1.9),.04);[bx('cs',bpy.data.materials['sbe'],(-3.1+k*1.24,-.40,.98),(.08,.06,1.9),.01) for k in range(6)]
    gl=mat('jar','#dff2ee',.05,alpha=.28,coat=1.)
    for i in range(3):
        x=-3.25+i*.68;cyl('jr',.29,.72,gl,(x,.15,2.06));cyl('jl',.30,.10,mat('jl%d'%i,('#e5383b','#ffc21f','#1f6fe0')[i],.4),(x,.15,2.78))
        for k in range(16):a=R.uniform(0,6.28);q=R.uniform(0,.19);o=obj('cd',sph('cd',.075,6),None,M[(i*2+k%2)%8]);o.location=(x+q*math.cos(a),.15+q*math.sin(a),2.13+.035*k)
    bx('tb',glow('tub','#f4fbff',7),(0,1.9,6.0),(3.4,.1,.1),.03);light('AREA',(0,1.6,5.8),(0,2.6,2),260,'#eef6ff',3)
    for k in range(3):bx('cr',mat('crt%d'%k,('#e5383b','#1f6fe0','#23b58a')[k],.5),(-3.4+.1*k,-1.55,.32+k*.62),(1.5,1.05,.58),.05,None,(0,0,.06*k))
    for z,sag in((10.3,.9),(10.8,1.2)):curve('wr',[(-16+i*2,-1.2,z-sag*math.sin(pi*i/16)) for i in range(17)],.025,False,None,inn)
    l=bpy.data.lights.new('sn','SUN');l.energy=3.3;l.color=lin('#ffe6b8');l.angle=.03;o=obj('sn',l);o.rotation_euler=V((.55,.85,-.8)).to_track_quat('-Z','Y').to_euler();light('AREA',(-6,-9,5),(0,0,3),700,'#ffe9c8',5,None,False);light('AREA',(7,-7,5),(0,0,3),380,'#9fd0ff',5,None,False)
def s2(D,a=1.5,b=2.1):
    """september: two of my apps on the shelf"""
    setup('s2',D,.04);world('#a9dcff',.8);shop()
    for i,(c,l,ic) in enumerate((('#e0409a','GAZEWELL','i_eye.png'),('#4a2fb0','SORT MASTER','i_sort.png'))):
        t0=(a,a+.32)[i];x=(-.72,.98)[i];q=obj('q');appbox(q,c,l,ic,1.06);anim(q,loc=lambda t,x=x,t0=t0:(x,.2,2.78+5*(1-ei(seg(t,t0-.22,t0)))*(t<t0)+.25*math.exp(-7*max(0,t-t0))*abs(math.sin(14*max(0,t-t0)))),rot=lambda t,i=i,t0=t0:(0,0,(.08,-.10)[i]+2.5*(1-eo(seg(t,t0-.22,t0+.15)))),scale=lambda t,t0=t0:0 if t<t0-.24 else 1);sparks(30,t0,(x,-.3,2.2),glow('sq%d'%i,'#ffe08a',7),i+3,(2,6),.6,9,.045)
    Hero(stand(2.25,-1.95,lambda t:mix(.15,-.55,eio(seg(t,a-.3,a)))),seqp([(-1,HIP),(.35,dict(hl=P_(-.62,-.38,-.40),hr=P_(.95,-.35,1.15))),(a-.1,PTL),(b+.35,HIP)]),look=lambda t:(-.35*seg(t,a-.2,a),-.05),blink=(.6,1.9),floor=0)
    cp=path([(0,(-5.2,-9.6,1.6)),(a-.1,(-1.2,-10.2,3.0)),(a+.6,(.5,-9.4,3.2)),(D,(.8,-8.4,3.2))]);lk=path([(0,(0,1,5.6)),(a-.1,(.3,0,4.3)),(a+.6,(.8,0,3.3)),(D,(.9,0,3.2))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[a,a+.32],.10,9)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.05*math.sin(t*1.5+.5))
def s3(D,p=1.35,f=2.25):
    """there is a bug on the box; a stamp says: fix it"""
    setup('s3',D,.04);world('#a9dcff',.8);shop();q=obj('q');appbox(q,'#4a2fb0','MERI APP',None,1.5);q.location=(0,-.05,3.08);q.rotation_euler=(0,0,.06)
    anim(q,loc=lambda t:(0,-.05,3.08),scale=lambda t:(1+.10*math.exp(-9*max(0,t-f))*(t>f),1,1-.12*math.exp(-9*max(0,t-f))*(t>f)))
    b=bug(None,1.45);wp=path([(0,(-.62,-.82,2.62)),(p-.1,(-.28,-.82,3.22)),(D,(.20,-.82,3.50))]);anim(b,loc=lambda t:tuple(wp(t)),rot=lambda t:(pi/2,pi+.35+.22*math.sin(t*6),0),scale=lambda t:1.45*(1+.35*back(seg(t,p,p+.15),2)*(1-seg(t,p+.2,p+.45))))
    # the stamp comes down on the counter slip
    rd=mat('rdw','#d3122a',.45);wd2=wood('hnd','#5a3520','#7a4a2c');s=obj('stp');bx('s1',mat('srb','#2b0d12',.7),(0,0,.10),(2.5,1.0,.2),.04,s);bx('s2',wd2,(0,0,.36),(2.3,.9,.34),.08,s);o=obj('s3',lathe('s3',[(0,.5),(.22,.5),(.16,.95),(.30,1.35),(.22,1.65),(0,1.7)],28),s,wd2)
    zt=lambda t:3.9*(1-ei(seg(t,f-.16,f)))+4.6*eio(seg(t,f+.12,f+.38));anim(s,loc=lambda t:(.0,-1.25,2.10+zt(t)),rot=lambda t:(-.55,0,.05),scale=lambda t:1 if t>f-.35 else 0)
    sl=obj('slp');bx('sp',mat('slip','#fff8ea',.8),(0,0,0),(3.0,.03,1.25),.01,sl);anim(sl,loc=lambda t:(-7*(1-eo(seg(t,f-.62,f-.25))),-1.50,2.18));sl.rotation_euler=(-.95,0,.03);k=obj('stx',None,sl);k.location=(0,-.03,-.20);text('THEEK KARO',.44,TX('stt','#d3122a',.75),parent=k,ext=.008,bev=.002);bake(k,'scale',lambda t:(1,1,1) if t>=f else (1e-4,)*3,3)
    cp=path([(0,(1.6,-6.2,3.3)),(p,(-.2,-5.0,3.7)),(f,(.1,-6.6,4.1)),(D,(.1,-6.9,4.1))]);lk=path([(0,(-.3,0,3.0)),(p,(-.35,0,3.35)),(f,(0,-.4,2.95)),(D,(0,-.4,2.9))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[f],.20,9)+shk(t,[p],.08,9)),lambda t:tuple(lk(t)),lambda t:mix(30,27,seg(t,p,f)),roll=lambda t:-.05*math.sin(t*1.8))
def s4(D,w=1.05,d=2.2,e=3.1):
    """same box, now with a ribbon and a party hat on the bug"""
    setup('s4',D,.04);world('#a9dcff',.8);shop();q=obj('q');appbox(q,'#4a2fb0','WAHI APP',None,1.25);rb=mat('rib','#ffc21f',.3,.3,coat=.6);bx('r1',rb,(0,0,0),(.20,1.30,1.74),.02,q);bx('r2',rb,(0,0,.0),(1.74,1.30,.18),.02,q)
    for s in(-1,1):o=torus(.24,.075,rb,q,32);o.location=(s*.27,-.1,1.02);o.scale=(1.25,1,.8)
    b=bug(q,1.05);b.location=(-.46,-.30,.84);b.rotation_euler=(0,0,.25);hat=obj('hat',lathe('hat',[(0,.42),(.02,.40),(.17,0),(0,0)],20),b,mat('hatm','#23b58a',.5,emit=.2));hat.location=(0,-.36,.34);o=obj('hp',sph('hp',.05,8),b,rb);o.location=(0,-.36,.78)
    xx=lambda t:mix(3.9,1.75,eo(seg(t,0,w)));push=lambda t:eio(seg(t,d-.35,d));hp=lambda t:.10*abs(math.sin(t*13))*(1-seg(t,w-.2,w))
    B=lambda t:V((xx(t)-.05-.75*push(t),-2.45+2.1*push(t),2.55+.42*push(t)+hp(t)));anim(q,loc=lambda t:tuple(B(t)),rot=lambda t:(0,0,.10*math.sin(t*3)*(1-push(t))+.03))
    hh=lambda t,s:V((s*.70,-.92-.55*math.sin(pi*seg(t,d-.35,d+.1)),.62+.02*math.sin(t*9)))
    ps=seqp([(-1,HIP),(d+.18,HIP),(e,SHRUG)])
    def pose(t):
        r=ps(t);k=1-seg(t,d+.02,d+.2);r['hl']=r['hl'].lerp(hh(t,-1),k);r['hr']=r['hr'].lerp(hh(t,1),k);w_=1-seg(t,w-.2,w);s=math.sin(t*13);r['fl']=V((-.34,-.40*s*w_,-1.38+.15*max(0,math.cos(t*13))*w_));r['fr']=V((.34,.40*s*w_,-1.38+.15*max(0,-math.cos(t*13))*w_));return r
    Hero(lambda t:Matrix.Translation((xx(t)+.25+1.05*eio(seg(t,d+.05,d+.4)),-1.55,1.62+hp(t)))@Matrix.Rotation(mix(-.15,.10,seg(t,d,d+.3)),4,'Z'),pose,look=lambda t:(-.35*seg(t,d,d+.2)*(1-seg(t,e-.1,e+.1)),.05-.15*seg(t,d,d+.2)),blink=(.5,1.7,e+.2),squint=lambda t:.6*seg(t,e,e+.2),smile=lambda t:1,floor=0)
    sparks(40,d,(1.0,-.3,2.4),glow('cf','#ffd02e',6),3,(2,6),.8,9,.05)
    cp=path([(0,(-1.2,-8.8,2.5)),(w,(1.1,-9.4,3.2)),(d,(1.3,-8.6,3.3)),(D,(1.45,-8.0,3.4))]);lk=path([(0,(2.2,-1,3.0)),(w,(1.5,-1,3.3)),(d,(1.55,-.8,3.25)),(D,(1.6,-.6,3.3))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[d],.12,9)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.05*math.sin(t*1.6))
# ---------------------------------------------------------------- set: classroom
def s5(D,a=.95,b=2.25,c=2.9):
    setup('s5',D,.05);world('#cfe6ff',.7);wl=rough_wall('wl','#f0dca8','#e8d096');gn=rough_wall('wg','#4f9a86','#448c79');plane(tiled('ft','#a8785a','#b38465',1.3),16,16);bx('cl',mat('clg','#f4ecd8',.9),(0,0,10.1),(26,12,.2),.02);bx('bw',wl,(0,4.6,6.5),(24,.2,8.4),.02);bx('bg',gn,(0,4.6,1.2),(24,.24,2.4),.02);bx('sw',wl,(-6.2,0,6.5),(.2,10,8.4),.02);bx('sg',gn,(-6.2,0,1.2),(.24,10,2.4),.02);wd=wood('wd','#8a5a34','#a87446')
    bx('bf',wd,(.2,4.44,5.35),(7.6,.12,3.9),.03);pic('p_board.png',7.2,3.6,None,(.2,4.36,5.35),e=.75);bx('tr',wd,(.2,4.25,3.35),(7.2,.35,.1),.02);[bx('ck',mat('chk','#ffffff',.9) if k==0 else bpy.data.materials['chk'],(-1+k*.7,4.2,3.44),(.3,.08,.08),.02) for k in range(3)]
    # side window light, benches in front corner, fan, clock
    bx('wn',glow('wng','#eaf6ff',2.2),(-6.05,-.5,5.6),(.05,3.6,3.2),.01);[bx('wb',wd,(-5.98,-.5+k*.9,5.6),(.1,.1,3.3),.01) for k in(-2,-1,0,1,2)]
    al=mat('fan','#e9ecf2',.4,.2);fn=obj('fn');fn.location=(1.6,1.8,9.1);cyl('fc',.35,.25,al,(0,0,0),fn);[bx('fb',al,(1.35*math.cos(k*TAU/3),1.35*math.sin(k*TAU/3),.05),(2.2,.42,.05),.02,fn,(0,.08,k*TAU/3)) for k in range(3)];anim(fn,rot=lambda t:(0,0,t*13))
    # teacher's table with copies
    bx('pf',wood('w3','#7a4d2c','#8f5f38'),(0,2.2,.25),(9,4.2,.5),.04);bx('tt',wd,(0,-1.2,1.82),(6.4,2.1,.16),.04);bx('tf',wood('w2','#6f4526','#865531'),(0,-.45,.9),(6.0,.12,1.7),.03);[bx('tl',wd,(s*3.0,-2.0,.9),(.18,.18,1.75),.02) for s in(-1,1)]
    R=random.Random(2);cc=('#e5383b','#1f6fe0','#ffc21f','#23b58a','#7a4be0','#ff8a3d')
    for k in range(9):bx('cp',mat('cp%d'%k,cc[k%6],.6),(-2.35+R.uniform(-.06,.06),-1.1,1.96+k*.12),(1.15,1.45,.11),.02,None,(0,0,R.uniform(-.12,.12)))
    cyl('cu',.22,.5,mat('mug','#1f6f8a',.4,coat=.6),(2.45,-.9,1.9));[curve('pn',[(2.45+R.uniform(-.1,.1),-.9,2.0),(2.45+R.uniform(-.25,.25),-.85,2.9)],.03,False,None,mat('pc%d_'%k,cc[k],.4)) for k in range(4)]
    # the notebook: comes in, gets a cross, goes out, comes back the same, gets a bigger one
    nb=obj('nb');bx('nc',mat('ncv','#1f6fe0',.6),(0,.05,0),(2.16,.08,2.78),.02,nb);pic('p_hw.png',2.05,2.66,nb,(0,0,0),e=.92)
    X=lambda t:0 if t<a+.42 else (mix(0,5.5,eio(seg(t,a+.42,a+.75))) if t<a+.8 else mix(5.5,0,eo(seg(t,a+.95,b-.05))))
    anim(nb,loc=lambda t:(X(t)*.9+mix(-5,0,eo(seg(t,0,.35))),-1.55,3.18+.06*math.sin(t*4)+.5*math.sin(pi*seg(t,a+.95,b-.05))),rot=lambda t:(-.16,.10*math.sin(t*3)+.35*math.sin(pi*seg(t,a+.42,a+.8))-.35*math.sin(pi*seg(t,a+.95,b)),0))
    red=TX('rx','#e0142c',.9)
    def cross(t0,s,x,z,t1=99):
        h=obj('x',None,nb);h.location=(x,-.06,z)
        for q in(-1,1):bx('xb',red,(0,0,0),(2.1,.05,.27),.02,h,(0,q*.8,0))
        anim(h,scale=lambda t:0 if t<t0 or t>t1 else s*(1+1.6*(1-eo(seg(t,t0,t0+.10)))))
    cross(a,.62,.25,.15,a+.9);cross(c,1.28,0,-.05)
    k=obj('nt',None,None);yy=lambda t:mix(-.2,.0,seg(t,b,b+.2))
    H_=Hero(stand(2.15,.75,-.25,.55),seqp([(-1,dict(hl=P_(-1.0,-.95,.55),hr=P_(.62,-.38,-.40))),(a+.05,SHRUG),(a+.45,dict(hl=P_(-.3,-1.0,.5),hr=P_(1.05,-.6,.55))),(b-.35,dict(hl=P_(-1.10,-.95,.62),hr=P_(.62,-.38,-.40))),(b+.1,HIP),(c+.02,dict(hl=P_(-.52,-.62,.92),hr=P_(.52,-.62,.92)))]),look=lambda t:(-.35+.5*math.sin(pi*seg(t,a+.42,b-.2)),-.02),blink=(.5,1.6,2.6),floor=.5);sad(H_,(a,a+.6),(c,99))
    sparks(26,c,(0,-2.1,3.2),glow('sr','#ff5a5a',6),3,(2,6),.5,9,.045)
    light('AREA',(-5.6,-1,6.5),(0,-1,2.5),1300,'#fff0d0',3.4);light('AREA',(4,-8,8),(0,0,3),900,'#ffe9d0',5);light('AREA',(6,2,7),(0,0,3),300,'#bfe0ff',4,None,False)
    cp=path([(0,(-1.8,-8.8,3.2)),(a,(-.1,-9.6,3.7)),(b,(.6,-10.2,3.9)),(c,(.35,-9.6,3.8)),(D,(.3,-8.4,3.7))]);lk=path([(0,(.2,0,3.9)),(b,(.55,0,4.0)),(D,(.40,0,3.8))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[a],.10,9)+shk(t,[c],.26,8)),lambda t:tuple(lk(t)),lambda t:31,roll=lambda t:.05*math.sin(t*1.5))
# ---------------------------------------------------------------- set: school gate
def s6(D,k=.55,l=1.45,g=1.75):
    setup('s6',D,.02);world('#9fd8ff',.85);plane(rough_wall('rdm','#7f7a78','#8c8683',.5),50,50);wl=rough_wall('ws','#f2b56b','#e8a85c');rd=rough_wall('wr_','#b5483a','#a43f33');wh=mat('wh_','#f7f2e6',.6);dk=mat('ir','#1f3a5a',.35,.5,coat=.4)
    bx('bl',wl,(0,16,6.2),(26,5,12.4),.05);bx('pr',rd,(0,13.2,12.6),(27,1.2,.7),.05)
    gz=mat('wg_','#35506e',.15,.3)
    for r in range(3):
        for i in range(7):bx('wi',gz,(-10.5+i*3.5,13.45,2.6+r*3.7),(1.9,.15,1.9),.03);bx('wl_',wh,(-10.5+i*3.5,13.3,1.5+r*3.7),(2.3,.5,.16),.02)
    tk=mat('tk','#6b4a35',.8);lf=mat('lf','#3f9a4f',.85);R=random.Random(5)
    for x in(-6.6,6.8):
        cyl('tk',.3,4,tk,(x,9,0));[setattr(obj('tb',sph('tb',R.uniform(1.0,1.6),10),None,lf),'location',(x+R.uniform(-1.2,1.2),9+R.uniform(-1,1),4.6+R.uniform(0,1.8))) for _ in range(6)]
    for s in(-1,1):bx('wa',rd,(s*9.6,3,1.9),(12,.5,3.8),.05);bx('wc',wh,(s*9.6,3,3.9),(12.2,.8,.24),.03);bx('pl',wl,(s*3.3,3,2.9),(1.1,1.1,5.8),.08);bx('pc',wh,(s*3.3,3,5.9),(1.4,1.4,.28),.05)
    bx('ar',dk,(0,3,7.25),(8.0,.22,1.5),.06);h=obj('sc');h.location=(0,2.86,6.86);text('SCHOOL',1.15,TX('sct','#ffd02e',1.),parent=h,ext=.05,bev=.01);[bx('ap',dk,(s*3.3,3,6.4),(.16,.16,1.2),.02) for s in(-1,1)]
    op=lambda t:1-ei(seg(t,g-.22,g))*(1+.0*t)+.06*math.exp(-9*max(0,t-g))*abs(math.sin(24*max(0,t-g)))
    for s in(-1,1):
        lv=obj('lv');anim(lv,loc=lambda t,s=s:(s*2.7,2.9,0),rot=lambda t,s=s:(0,0,s*1.35*op(t)))
        [bx('gb',dk,(-s*(.12+q*.36),0,2.3),(.09,.09,4.2),.02,lv) for q in range(8)];[bx('gh',dk,(-s*1.33,0,z),(2.7,.12,.14),.02,lv) for z in(.5,2.4,4.2)];[setattr(obj('gt',lathe('gt',[(0,.35),(.10,.05),(0,0)],8),lv,dk),'location',(-s*(.12+q*.36),0,4.4)) for q in range(8)]
    # he flies out, lands on his seat, the bag follows onto his head
    pth=path([(0,(-.2,7.0,3.2)),(k,(0,2.6,4.8)),(l,(.1,-3.2,1.18)),(D,(.1,-3.7,1.18))]);sp=lambda t:-(1-seg(t,0,l))*TAU*1.0
    lk_=lambda t:seg(t,l-.12,l+.02);FLY=dict(hl=P_(-1.0,-.4,.95),hr=P_(1.0,-.5,.95))
    ps=seqp([(-1,FLY),(l,dict(hl=P_(-.80,.25,-.55),hr=P_(.80,.25,-.55))),(g+.42,dict(hl=P_(-.80,.25,-.55),hr=P_(.42,-.42,1.45)))])
    def pose(t):
        r=ps(t);q=lk_(t);w=math.sin(t*22);r['fl']=V((-.42,-.35-.35*w,-1.15)).lerp(V((-.40,-.93,-.72)),q);r['fr']=V((.42,-.35+.35*w,-1.15)).lerp(V((.40,-.93,-.72)),q);r['flat']=0;return r
    H_=Hero(lambda t:Matrix.Translation(pth(t)+V((0,0,.22*math.exp(-7*max(0,t-l))*abs(math.sin(13*max(0,t-l)))*(t>l))))@Matrix.Rotation(sp(t),4,'X')@Matrix.Rotation(-.12*q_(t,l),4,'X'),pose,look=lambda t:(.45*math.sin((t-g)*6)*(g<t<g+.5),-.05-.15*seg(t,g+.4,g+.5)),blink=(l,l+.3,g+.42),squint=lambda t:.8*(l-.05<t<l+.25),floor=0);sad(H_,(0,99))
    puff(l,(.1,-3.2,.2),mat('dst','#d9cbb4',.95),26,(2,6),.7,(.15,.5))
    bg=obj('bag');bc=mat('bgc','#e0409a',.6);bx('b1',bc,(0,0,0),(1.0,.55,1.2),.18,bg);bx('b2',mat('bgd','#7a2f8f',.6),(0,-.3,-.18),(.7,.2,.55),.08,bg);hb=g+.42;p0=V((.5,3,4.6));p1=V((.1,-3.65,3.55));p2=V((1.75,-4.3,.62))
    def bl(t):
        u=seg(t,hb-.55,hb)
        if t<hb:return tuple(p0.lerp(p1,u)+V((0,0,2.2*math.sin(pi*u))))
        u=seg(t,hb,hb+.35);return tuple(p1.lerp(p2,u)+V((0,0,.8*math.sin(pi*u))))
    anim(bg,loc=bl,rot=lambda t:(7*min(t-hb,.35)+.15,0,.4),scale=lambda t:1 if t>hb-.55 else 0)
    l_=bpy.data.lights.new('sn','SUN');l_.energy=3.6;l_.color=lin('#fff0d0');l_.angle=.02;o=obj('sn',l_);o.rotation_euler=V((.6,.75,-.85)).to_track_quat('-Z','Y').to_euler();light('AREA',(-7,-9,5),(0,0,2),800,'#fff0dc',5,None,False);light('AREA',(7,-8,4),(0,0,2),400,'#bfe0ff',5,None,False)
    cp=path([(0,(1.6,-9.4,1.2)),(k,(1.0,-10.6,1.7)),(l,(.2,-11.4,2.2)),(D,(0,-10.4,2.3))]);lk=path([(0,(0,4,4.8)),(k,(0,2,4.3)),(l,(.1,0,3.1)),(D,(.1,0,2.9))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[l],.26,8)+shk(t,[g],.16,9)+shk(t,[hb],.10,9)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.08*(1-seg(t,0,l)))
def q_(t,l):return seg(t,l-.1,l+.1)
# ---------------------------------------------------------------- set: terrace at night
def s7(D,a=.4):
    setup('s7',D,.20);world('#1a2358',.7);cn=rough_wall('cn','#8f8a90','#7f7a82',.7);plane(cn,14,9,(0,2,0));mo=glow('mon','#fff3cf',3.2);mo['nh']=1;o=obj('mo',sph('mo',2.4,24),None,mo);o.location=(-9.5,62,27)
    R=random.Random(9);st=glow('str','#dfe6ff',3);sm=sph('sr',.09,5);sm.materials.append(st)
    for i in range(110):o=obj('sr',sm);o.location=(R.uniform(-45,45),70,R.uniform(14,62));o.scale=(R.uniform(.6,1.9),)*3
    W=[facade('f%d'%i,c,1.5,1.9,l,2.6) for i,(c,l) in enumerate((('#3a3f73',.38),('#5a4668',.30),('#2f3a66',.46),('#6b4f5a',.28)))];cu=gridcube();cu.materials.append(W[0])
    for row,(y,h0,h1) in enumerate(((20,5,11),(34,9,18),(50,12,27))):
        x=-32
        while x<32:w=R.uniform(4,8);o=obj('b',cu);o.scale=(w-.4,7,R.uniform(h0,h1)+8);o.location=(x+w/2,y,-8);o.material_slots[0].link='OBJECT';o.material_slots[0].material=R.choice(W);x+=w
    for s,l,d in(((0,8.2,.75),(26,.4,1.5),0),((-7.5,0,.75),(.4,17,1.5),0)):bx('pw',cn,s,l,.05)
    tk=mat('tank','#0f1118',.35,coat=.4);[bx('tl',cn,(x,6.2,.5),(.4,2.0,1.0),.03) for x in(3.4,5.0)];o=obj('tk',lathe('tk',[(0,0),(1.35,0),(1.4,.2),(1.4,.9),(1.34,1.0),(1.4,1.1),(1.4,1.9),(1.34,2.0),(1.4,2.1),(1.35,2.7),(.7,3.1),(.5,3.1),(.5,3.3),(0,3.3)],40),None,tk);o.location=(4.2,6.2,1.0);curve('pi',[(4.2,4.9,1.3),(4.2,4.3,1.3),(4.2,4.3,.1),(1,4.3,.1)],.06,False,None,mat('pvc','#cfd4dc',.4))
    # washing line
    [cyl('pl',.06,5.0,tk,(x,3.6,0)) for x in(-5.6,2.4)];curve('ln',[(-5.6+i,3.6,4.9-.28*math.sin(pi*i/8)) for i in range(9)],.018,False,None,mat('rop','#e9e6df',.8))
    for i,(x,c,w,h) in enumerate(((-4.7,'#1f9fd0',1.25,1.6),(-3.1,'#ff8a3d',1.0,1.9),(-1.7,'#f2ead8',1.35,1.5),(-.1,'#e0409a',.95,1.25))):
        q=obj('cl');z=4.9-.28*math.sin(pi*(x+5.6)/8);bx('c',mat('clt%d'%i,c,.9),(0,0,-h/2),(w,.06,h),.03,q)
        if i in(0,2):[bx('sl',bpy.data.materials['clt%d'%i],(s*(w/2+.2),0,-.28),(.5,.06,.42),.03,q,(0,s*.5,0)) for s in(-1,1)]
        [bx('pg',mat('pgg','#ffc21f',.5) if i==0 and s<0 else bpy.data.materials['pgg'],(s*w*.35,-.03,.02),(.07,.12,.22),.02,q) for s in(-1,1)];anim(q,loc=lambda t,x=x,z=z:(x,3.6,z),rot=lambda t,i=i:(.20+.14*math.sin(t*2.1+i),0,.05*math.sin(t*1.7+i)))
    # plastic chair, chai, robot with a phone
    pc=mat('plc','#c23a2a',.4,coat=.4);bx('se',pc,(0,.35,1.28),(1.5,1.4,.12),.05);bx('bk',pc,(0,1.05,2.4),(1.5,.12,2.0),.06);[bx('lg',pc,(x,y,.62),(.13,.13,1.24),.03) for x in(-.65,.65) for y in(-.2,.95)];[bx('ar',pc,(s*.82,.35,2.0),(.14,1.3,.1),.03) for s in(-1,1)]
    cyl('ch',.16,.34,mat('chai','#b5702f',.25,coat=.8),(1.5,-.6,.02),r2=.20)
    ph=phone('p_wait.png',.98,1.35);H=lambda t:V((1.08,-1.02,2.92+.03*math.sin(t*1.8)));anim(ph,loc=lambda t:tuple(H(t)),rot=lambda t:(-.10,.05*math.sin(t*1.5),.18))
    H_=Hero(lambda t:Matrix.Translation((0,.35,1.78+.015*math.sin(t*2)))@Matrix.Rotation(.05,4,'X'),lambda t:{'hl':V((-.80,-.30,-.05)),'hr':V((.98,-1.12,.55+.03*math.sin(t*1.8))),'fl':V((-.36,-.85,-1.06)),'fr':V((.36,-.85,-1.06)),'flat':1},look=lambda t:(.42-.5*eio(seg(t,1.3,1.6))+.42*eio(seg(t,2.2,2.5)),.02-.16*eio(seg(t,1.3,1.6))*(1-eio(seg(t,2.2,2.5)))),blink=(.7,1.45,1.8),wind=(5,0,0),floor=0);sad(H_,(0,99))
    light('POINT',(.65,-2.3,3.1),None,38,'#cfe0ff',.4);light('AREA',(-8,14,14),(0,0,2),900,'#9fb0ff',5);light('AREA',(-5,-7,6),(0,0,2),700,'#8f9ff0',5);light('AREA',(6,-5,3.5),(0,0,2),480,'#ffb27a',3);bl=glow('blb','#ffd48a',9);o=obj('blb',sph('blb',.16,10),None,bl);o.location=(2.4,3.6,5.1);light('POINT',(2.4,3.3,5.0),None,160,'#ffc070',.2)
    cp=path([(0,(1.9,-8.0,2.5)),(D,(-.7,-6.9,3.2))]);cam=camera(lambda t:tuple(cp(t)),lambda t:(mix(.45,.35,t/D),0,mix(3.7,3.45,t/D)),lambda t:28,roll=lambda t:.02*math.sin(t))
# ---------------------------------------------------------------- the game itself: the real players
def s9(D,h=.95):
    setup('s9',D,.02);world('#8fcfff',.72);ground();player('Batter','Bat_Loft',(0,-.2,0),.12,-(h-.62)*30,2.15);player('Keeper','Keep_Crouch_Loop',(1.25,3.6,0),0,11);player('FielderB','Clap_Loop',(-2.9,5.4,0),.15,40);player('Umpire','Umpire_Six',(3.1,6.0,0),-.15,2);player('FielderC','Field_Ready_Loop',(-1.2,8.6,0),0,3);stumps(.95,1.3)
    bl=obj('ball',sph('ball',.15,14),None,mat('ball','#d01f2a',.3,coat=.7));hv=V((-.35,-1.5,1.7));anim(bl,loc=lambda t:tuple(hv+V((-1.2,-9.,.8))*max(0,h-t)*1.5) if t<h else tuple(hv+V((.45,-7.2,3.5))*(t-h)*1.25),scale=lambda t:1 if h-.7<t<h+.95 else 0)
    sparks(60,h,tuple(hv),glow('spk','#ffd27a',9),3,(4,10),.7,11,.05);shock(h,tuple(hv),glow('sk','#fff3dc',5),3.2,.35,(0,0,0),.012)
    cp=path([(0,(2.8,-8.6,1.3)),(h,(.9,-8.0,1.8)),(D,(-.4,-9.4,2.6))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[h],.22,8)),lambda t:tuple(path([(0,(0,1,2.5)),(h,(0,1,2.9)),(D,(0,1,3.7))])(t)),lambda t:26,roll=lambda t:.07*(1-seg(t,0,h)))
    camtext(cam,'CRICKET',1.28,TX('c1','#ffd02e',.95),h+.03,z=3.05,d=9,ext=.18);camtext(cam,'GAME',1.28,TX('c2','#ffffff',.95),h+.22,z=1.75,d=9,ext=.18)
def s10(D,q=.9):
    """morning, same desk"""
    setup('s10',D,-.28);world('#cfe3ff',.6);room(False);wb=obj('wb');bx('w1',mat('wbf','#8d93a3',.3,.6),(0,0,0),(2.9,.1,1.7),.04,wb);bx('w2',mat('wbw','#ffffff',.4,emit=.15),(0,-.05,0),(2.72,.06,1.52),.02,wb);wb.location=(-3.0,3.35,4.45);h=obj('w3',None,wb);h.location=(0,-.10,.18);text('LIVE APPS',.42,TX('wt','#2a2f5a',.2),parent=h,ext=.004,bev=.001);h=obj('w4',None,wb);h.location=(0,-.10,-.58);text('0',.85,TX('wz','#e5383b',.6),parent=h,ext=.004,bev=.001)
    ph=phone('p_wait.png',.8,.8);ph.location=(.75,-1.9,1.86);ph.rotation_euler=(-pi/2,0,-.2)
    Hero(lambda t:Matrix.Translation((0,.62,1.95+.02*math.sin(t*6)))@Matrix.Rotation(.06,4,'X'),seated([(-1,dict(hl=P_(-.72,-1.05,-.05),hr=P_(.72,-1.05,-.05))),(.12,dict(hl=P_(-.72,-1.05,-.05),hr=P_(.45,-1.30,.45))),(q,dict(hl=P_(-.95,-.75,.5),hr=P_(.95,-.75,.5))),(D-1.1,dict(hl=P_(-.72,-1.05,-.05),hr=P_(.45,-1.30,.45)))]),look=lambda t:(.12*math.sin(t*3),-.06),blink=(.6,1.5,2.4),floor=0)
    cp=path([(0,(1.6,-8.0,3.4)),(q+.2,(.1,-9.4,3.7)),(D,(-.2,-9.9,3.8))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[q],.10,8)),lambda t:(-.15,-.4,4.05),lambda t:31,roll=lambda t:.03*math.sin(t*1.6))
    camtext(cam,'SABSE MEHNGI',.68,TX('q1','#2a1a5e',.5),q-.35,z=2.95,d=9,ext=.10);camtext(cam,'GALTI?',1.35,TX('q2','#e0142c',.75),q,z=1.62,d=9,ext=.16)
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
