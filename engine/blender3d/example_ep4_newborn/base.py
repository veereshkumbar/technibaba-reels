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
GEAR=(5,7,8,9,10,11,13,14,15,17,18)
def fixgear(me):
    """gear faces wear the gear texture (the import had put everything on the shirt's, so pads showed the jersey number upside down)"""
    d=me.data;s=d.uv_layers['Slot'].data
    if len(d.materials)>1:
        for p in d.polygons:p.material_index=1 if int(s[p.loop_start].uv.x+.5) in GEAR else 0
_TM=[None]
def player(role,act,loc,yaw,off=0,scale=2.0,speed=1.):
    """yaw 0 faces the camera (-Y); may be a function"""
    fp=HERE+'/cric.blend'
    with bpy.data.libraries.load(fp) as (a,b):b.objects=['Armature',role];b.actions=[act]
    ar,me=b.objects;fixgear(me);ac=b.actions[0]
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
def shop(sign='APP STORE'):
    plane(rough_wall('rdm','#8b7a68','#9c8a76',.5),40,40);wl=rough_wall('wsh','#e9c46a','#dfb45a');gr=rough_wall('wgr','#5aa9a0','#4c988f');pk=rough_wall('wpk','#d97a6a','#cc6c5e')
    for x,m in((-9.4,gr),(9.4,pk)):bx('nb',m,(x,3.2,5.5),(9.2,5,11),.05);bx('sd',mat('sdr%d'%x,'#7d8595',.4,.5),(x,.66,2.5),(5.5,.1,5),.02);[bx('sr',bpy.data.materials['sdr%d'%x],(x,.58,.2+k*.33),(5.5,.09,.05),.02) for k in range(15)];bx('ba',m,(x,.2,6.6),(7.5,1.4,.2),.03)
    bx('up',wl,(0,3.2,9.0),(9.6,5,4.6),.05);[bx('pl',wl,(s*4.4,1.0,3.4),(.8,.9,6.8),.05) for s in(-1,1)]
    inn=mat('inn','#7a5a3a',.7);bx('ibk',inn,(0,4.4,3.4),(8.4,.2,6.8),.02);bx('ifl',inn,(0,2.6,.55),(8.2,3.6,1.1),.02);wd=wood('wd','#8a5a34','#a87446')
    # board
    bx('sb',mat('sbb','#c8102e',.35,coat=.6),(0,.55,7.65),(8.6,.25,1.7),.06);h=obj('st');h.location=(0,.40,7.22);text(sign,1.22,TX('sbt','#fff3dc',1.),parent=h,ext=.06,bev=.01);[bx('se',mat('sbe','#ffc21f',.4,emit=.3) if s<0 else bpy.data.materials['sbe'],(0,.42,7.65+s*.86),(8.7,.3,.09),.02) for s in(-1,1)]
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
def folk(par,cols,skin,seed):
    R=random.Random(seed);b=lathe('fb',[(0,-.55),(.20,-.52),(.30,-.30),(.33,.0),(.28,.30),(.13,.42),(0,.43)],20);hd=sph('fh',.235,12);hr=sph('fr',.25,12,.8);ar=caps('fa',.075,.62);lg=caps('fl',.10,.55)
    return b,hd,hr,ar,lg
def train(D):
    SPD=17.;X=lambda t:SPD*t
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
    return sh,co

# ---------------------------------------------------------------- the glued batter: both real hands follow the bat
def BM(top,d,face):
    z=-V(d).normalized();y=-V(face);y=(y-z*y.dot(z)).normalized();x=y.cross(z);m=Matrix((x,y,z)).transposed().to_4x4();m.translation=V(top);return m
def poleang(bb,ib,pl):
    from mathutils import Vector
    a=bb.head_local;d=bb.tail_local-a;n=(ib.tail_local-a).cross(pl-a);p=n.cross(d);x=bb.matrix_local.to_3x3().col[0];g=x.angle(p);return -g if x.cross(p).angle(d)<1 else g
def aim(ar,H):
    """H(t)->(yaw,pitch): turns the head, on top of nothing else"""
    pb=ar.pose.bones['head'];r=pb.bone.matrix_local.to_3x3().to_4x4();e=obj('gH',None,ar);animM(e,lambda t:Matrix.Rotation(H(t)[0],4,'Z')@Matrix.Rotation(H(t)[1],4,'X')@r);k=pb.constraints.new('COPY_ROTATION');k.target=e
def glued(role,act,M,B,off=0,scale=2.0,speed=1.,goo=True,nobat=False,on=None,elbow=None):
    """M(t): where the player stands; B(t): the bat in the player's own space (handle top, blade down its -z)"""
    with bpy.data.libraries.load(HERE+'/cric.blend') as (a,b):b.objects=['Armature',role];b.actions=[act,'Bat_Stance_Loop']
    ar,me=b.objects;fixgear(me);ac,sa=b.actions
    for o in(ar,me):bpy.context.scene.collection.objects.link(o)
    sa=sa.copy();ad=ar.animation_data_create();ad.action=sa;ad.action_slot=sa.slots[0];sc=bpy.context.scene;sc.frame_set(1);bpy.context.view_layer.update();pb=ar.pose.bones
    bi=pb['bat'].matrix.inverted();off_={s:bi@pb['hand.'+s].matrix for s in'RL'};ad.action=None
    bag=sa.layers[0].strips[0].channelbags[0];keep=('index_','middle_','ring_','pinky_','thumb_','"bat"')
    for f in list(bag.fcurves):
        if not any(k in f.data_path for k in keep):bag.fcurves.remove(f)
        else:
            v=f.evaluate(1)
            while len(f.keyframe_points)>1:f.keyframe_points.remove(f.keyframe_points[-1],fast=True)
            f.keyframe_points[0].co=(1,v)
    r=obj('gl');ar.parent=r;animM(r,lambda t:M(t),scale=(lambda t:scale) if on is None else (lambda t:scale if on(t) else 0))
    for i,(c,o_,re_) in enumerate(((ac,int(off),12),(sa,0,1))):
        t_=ad.nla_tracks.new();s_=t_.strips.new(c.name,-o_-1,c)
        try:
            if not s_.action_slot:s_.action_slot=c.slots[0]
        except Exception as e:print('slot',e)
        s_.scale=1/speed if i==0 else 1;s_.repeat=re_;s_.extrapolation='HOLD';s_.blend_type='REPLACE'
    for s in'RL':
        e=obj('gE'+s,None,ar);animM(e,lambda t,s=s:B(t)@off_[s]);k=pb['forearm.'+s].constraints.new('IK');k.target=e;k.chain_count=2;k.iterations=60
        if elbow:
            pl=V((elbow[0]*(1 if pb['hand.'+s].bone.head_local.x>0 else -1),elbow[1],elbow[2]));pe=obj('gP'+s,None,ar);pe.location=pl;k.pole_target=pe;k.pole_angle=poleang(pb['upper_arm.'+s].bone,pb['forearm.'+s].bone,pl)
        k=pb['hand.'+s].constraints.new('COPY_ROTATION');k.target=e
    if nobat:
        z=obj('zz');z.scale=(.001,)*3;k=pb['bat'].constraints.new('COPY_SCALE');k.target=z
    h=obj('gB',None,ar);animM(h,B)
    if goo:
        gm=mat('goo','#8fe01e',.08,coat=1.,emit=.12) if 'goo' not in bpy.data.materials else bpy.data.materials['goo'];R=random.Random(3)
        mb=bpy.data.metaballs.new('gm');mb.resolution=.02;mb.render_resolution=.012;mb.threshold=.35;mo=bpy.data.objects.new('gm',mb);bpy.context.scene.collection.objects.link(mo)
        for i in range(12):a=i*2.4;el=mb.elements.new();el.radius=R.uniform(.075,.105);el.co=(.045*math.cos(a)-.02,.042*math.sin(a)+.008,.035-.017*i)
        for i in range(5):
            a=i*1.3+.4
            for j in range(4):el=mb.elements.new();el.radius=.05-.006*j;el.co=(.06*math.cos(a)-.02,.055*math.sin(a),-.06-.035*j-.01*i)
        bpy.context.view_layer.update();me_=bpy.data.meshes.new_from_object(mo.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(mo);me_.materials.clear();[p.__setattr__('use_smooth',True) for p in me_.polygons];obj('goo',me_,h,gm)
    r['B']=1;return r,ar,h
AT=lambda x,y,yaw=0,z=0:Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')
def heat(D):pass
def s1(D,c=1.9):
    """he cannot let go"""
    setup('s1',D,.02);world('#8fcfff',.72);ground();w=lambda t:math.sin(t*15);k=lambda t:.55+.45*math.sin(t*3.1)
    glued('Batter','Bat_Wait_Loop',lambda t:AT(.10*w(t)*k(t),-1.0,.30*w(t)*k(t),.10*abs(math.sin(t*7.5))*k(t))@Matrix.Rotation(.10*w(t+.1),4,'Y'),lambda t:BM((.10*w(t),-.36-.03*math.sin(t*9),1.22+.10*math.sin(t*7)),(.75*w(t)*k(t)+.10,-.55,-.62+.5*math.sin(t*3.3)),(0,-.6,.8)),40)
    player('FielderB','Idle_Glance',(-2.5,3.4,0),.45,20);player('Umpire','Idle_Glance',(2.6,3.8,0),-.45,60);player('FielderC','Idle_Glance',(-.7,6.4,0),.1,90);stumps(.1,2.0)
    sp=mat('swt','#bfe8ff',.1,emit=.4)
    for q in range(5):sparks(9,.15+q*.42,(0,-1.3,3.4),sp,q,(1.5,3.5),.6,8,.045)
    cp=path([(0,(.5,-4.6,2.7)),(.55,(.3,-5.4,2.7)),(c,(-.3,-8.4,2.6)),(D,(-.6,-8.0,2.7))]);lk=path([(0,(0,-1.2,2.55)),(.55,(0,-1,2.5)),(c,(0,-.6,2.75)),(D,(0,-.6,2.8))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[c],.2,8)),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.05*math.sin(t*2.1))
    camtext(cam,'CHIPAK',1.32,TX('c1','#9bf02a',.95),c,z=3.05,d=9,ext=.18);camtext(cam,'GAYE',1.32,TX('c2','#ffffff',.95),c+.16,z=1.72,d=9,ext=.18)
def s2(D,j=.35):
    """six: arms up, bat still there"""
    setup('s2',D,.02);world('#8fcfff',.72);ground();h=lambda t:.6*abs(math.sin((t-.1)*5.2));glued('Batter','Bat_Celebrate_Loop',lambda t:AT(0,-.6,.25*math.sin(t*2.6),h(t)),lambda t:BM((.05*math.sin(t*10),-.14,1.76),(.35*math.sin(t*10.4),-.05,1.),(0,-1,0)),15)
    player('FielderB','Clap_Loop',(-2.6,4.2,0),.2,40);player('Umpire','Umpire_Six',(2.7,4.6,0),-.2,2);player('FielderC','Clap_Loop',(-.4,7.2,0),0,80)
    for q,cc in enumerate(('#ffd02e','#e0409a','#2f7de0','#23b58a')):sparks(34,.05+q*.1,((q-1.5)*1.8,-1,7.5),mat('cf%d'%q,cc,.5,emit=.5),q+3,(1,4),2.2,3.2,.08)
    cp=path([(0,(1.4,-6.9,1.0)),(D,(-.5,-6.3,1.4))]);cam=camera(lambda t:tuple(cp(t)),lambda t:(0,-.4,3.35),lambda t:24,roll=lambda t:.08*math.sin(t*1.8))
def s3(D,w=.18):
    """out: walks off, bat still there"""
    setup('s3',D,-.10);world('#8fb0d8',.6);ground();glued('Batter','Dejected',lambda t:AT(.55-.30*t,-1.6-.45*t,-.30+.03*math.sin(t*7),.04*abs(math.sin(t*6))),lambda t:BM((.02,-.33,1.02),(.10*math.sin(t*3),-.42,-1.),(0,-1,.3)),20)
    stumps(1.0,2.4,w,4);player('Bowler','Celebrate_C_Loop',(-2.4,4.6,0),.3,12);player('Keeper','Celebrate_Loop',(2.9,4.2,0),-.3,30);player('FielderC','Celebrate_Loop',(-.5,6.6,0),0,70)
    cp=path([(0,(-1.7,-8.2,2.5)),(D,(-.6,-7.0,2.7))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[w],.10,9)),lambda t:(0,-1,2.55),lambda t:26,roll=lambda t:-.04)
# ---------------------------------------------------------------- local train
def s4(D):
    setup('s4',D,.10);world('#8fd3ff',.95);sh,co=train(D);sw=lambda t:.16*math.sin(t*3.4)
    rod=mat('rod_','#d9dde6',.2,.8);bx('rd',rod,(0,-.35,5.02),(2.9,.09,.09),.03,co)
    # he hangs from the bat; the bat hangs in the two hand loops
    for x in(-.72,.55):
        for q in(-1,1):o=curve('lp',[(x,-.35,5.0),(x+q*.20,-.36,4.72),(x+q*.17,-.38,4.42),(x,-.40,4.34)],.035,False,co,mat('lps','#ffc21f',.4) if 'lps' not in bpy.data.materials else bpy.data.materials['lps'])
    S=1.80
    def M(t):p=V((.10,-.42,4.62));return Matrix.Translation(sh(t)+p)@Matrix.Rotation(sw(t),4,'Y')@Matrix.Rotation(-.10+.05*math.sin(t*5),4,'X')@Matrix.Translation(-V((-.0,-.10,1.80))*S)
    glued('Batter','Idle_Glance',M,lambda t:BM((-.34,-.10,1.80),(1,0,-.02),(0,-1,.2)),30,S)
    pa,pr,_=glued('FielderB','Idle_Glance',lambda t:Matrix.Translation(sh(t)+V((-1.0,1.3,1.10)))@Matrix.Rotation(.45,4,'Z'),lambda t:BM((.1,-.1,1.5),(0,0,-1),(0,-1,0)),50,S,goo=False) if 0 else (None,None,None)
    for role,x,y,yaw,o_ in(('FielderB',-1.05,1.2,.55,20),('Umpire',1.25,1.5,-.6,70)):r=player(role,'Idle_Glance',(x,y,1.10),yaw,o_,S);r.parent=co
    pl=obj('pole');dk=bpy.data.materials['dk_'];bx('p',dk,(0,-6.4,4),(.22,.22,9),.03,pl);anim(pl,loc=lambda t:(20-((17*t*1.3)%44),0,0))
    l=bpy.data.lights.new('sn','SUN');l.energy=3.6;l.color=lin('#fff0d0');l.angle=.03;o=obj('sn',l);o.rotation_euler=V((.45,.75,-.75)).to_track_quat('-Z','Y').to_euler();light('AREA',(-6,-9,3),(0,0,3),900,'#ffe0c9',5,None,False);light('AREA',(0,.6,5.2),(0,1.2,2),120,'#fff0d0',1.5,None,False)
    cp=path([(0,(-4.6,-7.2,2.4)),(.55,(-1.9,-7.4,2.9)),(D,(1.0,-6.3,3.3))]);cam=camera(lambda t:tuple(cp(t)+sh(t)*.8),lambda t:tuple(V((0,0,3.35)).lerp(V((.05,0,3.3)),t/D)),lambda t:25,roll=lambda t:.05*math.sin(t*2.1))
# ---------------------------------------------------------------- chai
def s5(D,a=.55,b=1.25):
    """chai on the blade: he tips it to drink, the glass slides"""
    setup('s5',D,.04);world('#a9dcff',.8);shop('CHAI');al=mat('ket','#c9ced8',.22,.85);k=obj('kt');k.location=(-1.7,-.1,2.06);o=obj('k1',lathe('k1',[(0,0),(.42,0),(.50,.18),(.42,.5),(.2,.66),(0,.68)],36),k,al);curve('k2',[(.42,0,.2),(.70,0,.42),(.80,0,.62)],.07,False,k,al);curve('k3',[(-.38,0,.45),(-.3,0,.95),(.2,0,.98),(.34,0,.5)],.035,False,k,mat('kth','#3a2418',.6))
    puff(.0,(-1.0,-.1,2.8),mat('stm','#ffffff',.9,emit=.3,alpha=.5),10,(.3,.9),2.2,(.08,.22),5);ch=mat('chai','#b5702f',.25,coat=.8);gl=mat('gls','#e6f4f0',.05,alpha=.35,coat=1.)
    for i in range(4):cyl('ch',.13,.30,ch,(-.55+i*.34,-.25,2.06),r2=.16);cyl('cg',.145,.42,gl,(-.55+i*.34,-.25,2.05),r2=.18)
    P=AT(1.35,-2.6,-1.05);ang=lambda t:-.03+.62*eio(seg(t,a,b))+.02*math.sin(t*9)
    def B(t):q=ang(t);return BM((0,-.27,1.30-.03*q),(0,-math.cos(q),math.sin(q)),(0,math.sin(q),math.cos(q)))
    r,ar,h=glued('Batter','Idle_Glance',lambda t:P@Matrix.Rotation(-.10*seg(t,a,b)+.22*seg(t,b,b+.12)*(1-seg(t,b+.25,b+.6)),4,'X'),B,60)
    g=obj('cup');cyl('c1',.13,.28,ch,(0,0,.02),g,r2=.16);cyl('c2',.145,.42,gl,(0,0,0),g,r2=.18);S=Matrix.Scale(2,4)
    def G(t):
        s=mix(.74,.16,ei(seg(t,b-.38,b)));m=P@S@B(min(t,b))@Matrix.Translation((0,-.045,-s));p=m.translation;d=(P@S@B(min(t,b))).to_3x3();up=(d@V((0,-1,0))).normalized();q=Matrix.Translation(p)@up.to_track_quat('Z','Y').to_matrix().to_4x4()
        if t>b:u=t-b;q=Matrix.Translation(p+V((1.6*u,1.0*u,3.2*u-7*u*u)))@Matrix.Rotation(9*u,4,'Y')@q.to_3x3().to_4x4()
        return q
    animM(g,G);hp=P@V((0,-.35,3.1));sparks(70,b+.02,tuple(hp),mat('spl','#a8612a',.2,coat=.9),4,(1.5,5),.8,9,.075);sparks(20,b+.02,tuple(hp),mat('stw_','#fff2dc',.4),7,(1,3),.6,8,.05)
    Hero(stand(-2.35,1.75,.55,1.1),seqp([(-1,HIP),(b+.06,SHRUG)]),look=lambda t:(.45,-.02),blink=(.4,b+.05),floor=1.1)
    cp=path([(0,(-1.0,-9.6,2.6)),(b,(-.3,-8.3,3.0)),(D,(.1,-7.5,3.2))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[b],.10,9)),lambda t:tuple(V((.1,-1,3.35)).lerp(V((.45,-1.2,3.3)),t/D)),lambda t:26,roll=lambda t:.03*math.sin(t*2))
# ---------------------------------------------------------------- bedroom at night
def bedroom():
    w=rough_wall('wl','#7f93b8','#7488ae');plane(tiled('ft','#a08a76','#ab9684'),14,14);bx('bw',w,(0,4.6,5),(22,.2,10),.02);bx('sw',w,(-5.6,0,5),(.2,12,10),.02);bx('cl',mat('clg','#8f95a8',.9),(0,-1,9.3),(22,14,.2),.02);wd=wood('wd','#6b4128','#8a5836')
    fr=mat('wfr','#e9e2d2',.5);nx=glow('nx','#141d4a',1.);nx['nh']=1;bx('nt',nx,(-3.6,4.45,6.1),(2.6,.06,3.0),.01);R=random.Random(5)
    for i in range(4):
        for j_ in range(4):
            if R.random()<.55:bx('nw',glow('nw%d%d'%(i,j_),R.choice(('#ffd27a','#ffe9b0','#8fd8ff')),2.0),(-4.55+i*.6,4.40,5.0+j_*.66),(.30,.03,.34),.01)
    for x in(-4.95,-3.6,-2.25):bx('wf',fr,(x,4.38,6.1),(.13,.14,3.2),.02)
    for z in(4.55,6.1,7.65):bx('wf',fr,(-3.6,4.38,z),(2.8,.14,.13),.02)
    # clock: ten past three
    ck=obj('ck');ck.location=(1.3,4.45,7.0);o=obj('c0',lathe('c0',[(0,-.05),(.72,-.05),(.72,.05),(0,.05)],40),ck,mat('ckf','#fff8ea',.5,emit=.25));o.rotation_euler=(pi/2,0,0);o=torus(.72,.06,mat('ckr','#c4553a',.4),ck,40);dk=mat('ckd','#1a1430',.5);bx('h1',dk,(.17,-.09,0),(.36,.03,.07),.01,ck);bx('h2',dk,(.22,-.10,.13),(.52,.03,.05),.01,ck,(0,-.52,0))
    # bed
    bx('b0',wd,(0,1.1,.55),(3.9,5.9,.7),.06);bx('b1',mat('mt_','#f2ece0',.9),(0,1.1,1.1),(3.7,5.7,.55),.14);bx('b2',wd,(0,4.15,1.9),(4.1,.22,2.9),.10);pw=mat('pw_','#ffffff',.9)
    for x in(-.95,.95):bx('pw',pw,(x,3.15,1.55),(1.6,1.1,.42),.18)
    bx('t0',wd,(3.05,3.4,.95),(1.3,1.2,1.9),.05);L_=obj('lmp');L_.location=(3.05,3.4,1.9);cyl('l1',.12,.7,wd,(0,0,0),L_);o=obj('l2',lathe('l2',[(.28,.75),(.50,.15),(.47,.15),(.26,.72)],30),L_,mat('lsh','#ffd9a0',.7,emit=1.3));o.location=(0,0,.45)
    light('POINT',(3.0,2.9,3.2),None,210,'#ffb870',.3);light('AREA',(-3.4,3.6,6.4),(0,0,1.5),240,'#7f98ff',2.6);light('AREA',(-4,-7,8),(0,1,2),420,'#8d9be0',5,None,False);light('AREA',(5,-6,6),(0,1,2),240,'#ffbd8a',4,None,False)
def blanket(y0,y1,h=1.02,X0=0):
    m=mat('blk','#e5553b',.9);m2=mat('blk2','#ffc21f',.9);o=obj('bk',mesh('bk',*grid(y0,y1,h,X0)),None,m);[bx('bs',m2,(0,y,1.42+h*.98),(1.5,.16,.05),.02) for y in()];return o
def grid(y0,y1,h,X0=0):
    nx,ny=30,34;v=[];f=[]
    for i in range(nx+1):
        for j in range(ny+1):
            u=i/nx*2-1;w=j/ny;x=u*2.05;y=y0+(y1-y0)*w;b=math.exp(-abs((u-X0)*2.0)**3);z=1.42+h*b*(.80+.20*math.cos(w*4.2))+.05*math.sin(y*5+x*3)*b+.03*math.sin(x*9+y*2);z-=.75*max(0,abs(u)-.90)*10*.9;v.append((x,y,max(z,.75)))
    for i in range(nx):
        for j in range(ny):a=i*(ny+1)+j;f.append((a,a+ny+1,a+ny+2,a+1))
    return v,f
LIE=lambda t,x=0:Matrix.Translation((x,-.62,1.66+.02*math.sin(t*2.2)))@Matrix.Rotation(-pi/2,4,'X')
def s6(D):
    """three at night, the bat stands up out of the bed"""
    setup('s6',D,.12);world('#1c2450',.5);bedroom();blanket(-1.95,1.35);light('AREA',(1.5,-4,7),(0,1.5,2),420,'#a9b6ff',3,None,False);glued('Batter','Idle_Glance',lambda t:LIE(t),lambda t:BM((0,-.30,1.16),(.10*math.sin(t*2.2),-1.,.05*math.sin(t*1.7)),(0,0,-1)),30)
    cp=path([(0,(4.4,-3.9,5.2)),(D,(3.5,-2.9,4.8))]);cam=camera(lambda t:tuple(cp(t)),lambda t:(-.05,1.75,3.15),lambda t:27,roll=lambda t:.02*math.sin(t))
def s7(D,p=.75):
    """the glue lets go"""
    setup('s7',D,.02);world('#8fcfff',.72);ground();w=lambda t:math.sin(t*26);u=lambda t:seg(t,0,p)
    glued('Batter','Bat_Wait_Loop',lambda t:AT(.05*w(t)*u(t),-1.0,.10*w(t),0),lambda t:BM((.03*w(t)*u(t),-.36,1.16+.10*u(t)),(.3*w(t)*u(t),-.5,-.7),(0,-.6,.8)),40,on=lambda t:t<p)
    r=player('Batter','Bat_Celebrate_Loop',(0,-1.0,0),0,20);anim(r,scale=lambda t:2.0 if t>=p else 0)
    player('FielderB','Clap_Loop',(-2.5,3.4,0),.3,40);player('Umpire','Clap_Loop',(2.6,3.8,0),-.3,60);player('FielderC','Celebrate_Loop',(-.5,6.4,0),0,30);stumps(.9,2.2)
    gm=bpy.data.materials['goo'];sparks(80,p,(0,-1.7,2.4),gm,5,(3,8),1.0,9,.10);shock(p,(0,-1.8,2.4),glow('sk','#d9ff8a',5),2.6,.35,(0,0,0),.006);puff(p,(0,-1.7,2.4),mat('gpf','#d6ff9a',.9,emit=.3),8,(1.5,4),.32,(.08,.22),4)
    for q,cc in enumerate(('#ffd02e','#e0409a','#2f7de0')):sparks(26,p+.1+q*.1,((q-1)*2.2,-1,7.0),mat('cf%d'%q,cc,.5,emit=.5),q+3,(1,4),2.2,3.2,.08)
    cp=path([(0,(.2,-5.0,2.7)),(p,(.1,-4.7,2.6)),(p+.4,(0,-8.4,2.7)),(D,(-.4,-7.8,2.8))]);lk=path([(0,(0,-1.2,2.35)),(p,(0,-1.2,2.4)),(p+.4,(0,-.6,2.75)),(D,(0,-.6,2.8))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[p],.25,8)+V((.02*w(t)*u(t),0,0))),lambda t:tuple(lk(t)),lambda t:26,roll=lambda t:.04*math.sin(t*2))
def bat(par=None):
    b=obj('bt_',None,par);bx('b1',mat('wlw','#e3c48c',.5,coat=.3),(0,0,-.95),(.42,.14,1.35),.06,b);cyl('b2',.055,.62,mat('grp_','#1f6fe0',.7),(0,0,-.32),b);return b
def s8(D,f=2.2,u=1.6):
    """first thing the free hands do; then the phone lands on his face"""
    setup('s8',D,.12);world('#1c2450',.5);bedroom();blanket(-1.95,1.75,1.02,-.27);light('AREA',(2.5,-3,7),(0,1.5,2),420,'#a9b6ff',3,None,False)
    glued('Batter','Idle_Glance',lambda t:LIE(t,-.55)@Matrix.Rotation(.0,4,'Z'),lambda t:BM(tuple(V((0,-.20,1.02)).lerp(V((0,-.34,1.36)),eio(seg(t,u,u+.28)))),(0,.35,1.),(0,-1,.35)),30,goo=False,nobat=True)
    b=bat();b.location=(1.05,3.55,1.98);b.rotation_euler=(-pi/2,0,.06);bx('bb',mat('blk3','#ffc21f',.9),(1.05,1.95,1.98),(.72,1.0,.13),.06)
    ph=obj('ph');obj('p1',rbox('p1',.62,.06,1.24,.03,3,.10),ph,mat('phb','#10121f',.2,.5,coat=1.));o=obj('p2',rbox('p2',.57,.02,1.18,.005,2,.08),ph,glow('psc','#a9d4ff',2.6));o.location=(0,.035,0);bx('cm',mat('cmr','#2b2f45',.2,.6,coat=1.),(-.17,-.04,.42),(.18,.03,.30),.02,ph)
    A=V((-.55,2.42,2.95));Z=V((-.55,2.72,2.25))
    def P(t):
        q=ei(seg(t,f-.20,f));e=.05*math.exp(-9*max(0,t-f))*abs(math.sin(24*max(0,t-f)))*(t>f);return Matrix.Translation(A.lerp(Z,q)+V((.02*math.sin(t*5)*(1-q),0,e+.25*math.sin(pi*q)*.3)))@Matrix.Rotation(mix(-.62,-pi/2+.05,q),4,'X')
    P0=P;P=lambda t:Matrix.Translation(V((0,-1.1,-1.0))*(1-back(seg(t,u,u+.3),1.3)))@P0(t)
    animM(ph,P,scale=lambda t:0 if t<u else 1);l=light('POINT',(-.55,2.62,2.72),None,30,'#a9d0ff',.25);bake(l.data,'energy',lambda t:(26+5*math.sin(t*9))*seg(t,u,u+.2)*(1-.85*seg(t,f-.05,f)),1);sparks(12,f,(-.55,2.7,2.5),glow('st_','#ffe08a',6),3,(1.5,3),.5,5,.05)
    cp=path([(0,(4.2,-4.2,4.9)),(f-.3,(3.6,-2.2,4.3)),(f+.15,(2.6,-1.0,3.9)),(D,(2.4,-.9,3.85))]);lk=path([(0,(-.1,1.7,2.9)),(f-.3,(-.3,2.2,2.6)),(f+.15,(-.5,2.45,2.35)),(D,(-.5,2.45,2.35))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[f],.08,9)),lambda t:tuple(lk(t)),lambda t:28,roll=lambda t:.02*math.sin(t))
def s9(D,q=1.3,n=2.0):
    """my own desk: the real screens, and a game with no name"""
    setup('s9',D,-.28);world('#cfe3ff',.6);room(False);h=obj('ph');h.location=(0,-1.95,2.80);h.rotation_euler=(-.10,0,.0);obj('p1',rbox('p1',4.50,.16,2.10,.05,3,.18),h,mat('phb','#10121f',.2,.5,coat=1.));k=D/3.2
    for i,fn in enumerate(('g3.png','g2.png','g4.png','g1.png')):
        o=pic(fn,4.28,1.926,h,(0,-.09-.002*i,0),e=.95,r=.10);a=i*k*.75;b=(i+1)*k*.75 if i<3 else 99;anim(o,scale=lambda t,a=a,b=b:1 if a<=t<b else 0)
    Hero(lambda t:Matrix.Translation((0,.35,3.05+.03*math.sin(t*6)))@Matrix.Rotation(.04,4,'X'),seated([(-1,dict(hl=P_(-1.0,-1.0,.35),hr=P_(1.0,-1.0,.35))),(q,dict(hl=P_(-1.0,-1.0,.35),hr=P_(.95,-.85,1.0))),(n,SHRUG),(D-.7,dict(hl=P_(-1.0,-1.0,.35),hr=P_(.45,-1.30,.75)))]),look=lambda t:(.12*math.sin(t*3),.10),blink=(.6,1.7,2.9),floor=0)
    cp=path([(0,(.9,-7.6,3.0)),(q,(.2,-9.5,3.7)),(D,(-.1,-9.9,3.8))]);lk=path([(0,(0,-1,2.9)),(q,(0,-.4,3.9)),(D,(0,-.4,4.0))]);cam=camera(lambda t:tuple(cp(t)+shk(t,[n],.10,8)),lambda t:tuple(lk(t)),lambda t:31,roll=lambda t:.02*math.sin(t*1.6))
    camtext(cam,'GAME KA',.78,TX('q1','#4526c8',.7),q,z=3.05,d=9,ext=.10);camtext(cam,'NAAM?',1.22,TX('q2','#e0142c',.75),n,z=1.86,d=9,ext=.16)
