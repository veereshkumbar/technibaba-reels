import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
NH='#2b2468'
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
# ------------------------------------------------ gali (street 44 long, half width 5)
def gali(T,rain=True,clip=False,seed=5,lamps=True,tr=1e9):
    R=random.Random(seed);par=obj('gali');W=[facade('f%d'%i,c,pw,ph,l,2.6) for i,(c,pw,ph,l) in enumerate((('#3f6f78',1.7,2.5,.34),('#a5566a',1.9,2.6,.3),('#c98a4a',1.6,2.4,.36),('#5a55a0',2.0,2.7,.32),('#7fa07a',1.8,2.5,.3)))];cube=gridcube();cube.materials.append(W[0]);tr_=mat('trim','#2b2844',.5);wood=mat('sh','#5c3b2a',.6);met=mat('met','#7a83a8',.35,.6)
    cols=[('#ff4f9a','#3a0a22'),('#45e6ff','#062a36'),('#ffc21f','#3a2404'),('#5de0b0','#05301f'),('#ff6a2b','#3a1204'),('#b98cff','#1d0f3a')];names=['CHAI','PAAN','DOSA','KIRANA','XEROX','LASSI','SAMOSA','MOBILE','TAILOR','BAKERY'];R.shuffle(names);k=0
    for sd in(-1,1):
        y=-22.
        while y<21.5:
            d=min(R.uniform(5.4,7.4),22-y);d=22-y if 22-y-d<3 else d;hh=R.uniform(8.5,13.5);cy=y+d/2;o=obj('b',cube,par);o.scale=(6,d-.12,hh);o.location=(sd*8,cy,0);o.material_slots[0].link='OBJECT';o.material_slots[0].material=R.choice(W)
            bx('pa',tr_,(sd*8,cy,hh+.15),(6.3,d,.4),.06,par);c,dk=cols[k%len(cols)];gm=glow('sg%d'%k,c,3.2)
            q=obj('in',rbox('in',.12,d*.72,2.3,.03,1),par,glow('in%d'%k,('#ffb65c','#ffd9a0','#ff9d5c')[k%3],2.6));q.location=(sd*4.98,cy,1.35);bx('fr',wood,(sd*4.9,cy,2.62),(.35,d*.80,.22),.04,par);bx('cn',wood,(sd*4.55,cy,.55),(.8,d*.7,1.1),.05,par)
            for j in range(6):bx('jar',mat('jar%d'%j,R.choice(('#e5383b','#ffc21f','#5de0b0','#ff8a2a','#f2efe6')),.3,coat=.5) if 'jar%d'%j not in bpy.data.materials else bpy.data.materials['jar%d'%j],(sd*4.5,cy+(j-2.5)*d*.11,1.32),(.3,.32,R.uniform(.35,.6)),.08,par)
            aw=mat('aw%d'%k,c,.7);aw2=bpy.data.materials.get('awc') or mat('awc','#fff1d8',.7)
            for j in range(8):bx('aw',aw if j%2 else aw2,(sd*4.25,cy+(j-3.5)*d*.105,2.95),(1.5,d*.105,.07),.02,par,(0,sd*.32,0))
            b=bx('sb',mat('sb%d'%k,dk,.4,coat=.5),(sd*4.86,cy,3.95),(.22,d*.78,1.1),.08,par);h=obj('tx',None,par);h.location=(sd*4.72,cy,3.62);h.rotation_euler=(0,0,-pi/2 if sd>0 else pi/2);nm=names[k%len(names)];text(nm,min(.95,d*.95/len(nm)),gm,parent=h,ext=.05,bev=.01)
            if R.random()<.75:
                z=5.6;bx('bf',tr_,(sd*4.6,cy,z),(1.0,d*.6,.14),.03,par)
                for j in range(9):bx('br',met,(sd*4.14,cy+(j-4)*d*.07,z+.45),(.05,.05,.85),.01,par)
                bx('br',met,(sd*4.14,cy,z+.9),(.08,d*.6,.08),.02,par)
                for j in range(3):bx('cl',mat('cl%d%d'%(k,j),R.choice(('#e5383b','#ffc21f','#5de0b0','#f2efe6','#3a7be0')),.9),(sd*4.12,cy+(j-1)*d*.17,z+.5),(.04,.62,.8),.02,par)
            if R.random()<.7:bx('ac',met,(sd*4.75,cy-d*.28,7.2),(.55,1.0,.7),.06,par)
            if R.random()<.6:o=obj('tk',lathe('tk',[(0,0),(.8,0),(.8,1.3),(.6,1.5),(0,1.6)],24),par,mat('tkm','#15182c',.4));o.location=(sd*8,cy,hh+.3)
            y+=d;k+=1
    rd=obj('road',mesh('road',[(-5.2+10.4*i/12,-22+44*j/44,0) for j in range(45) for i in range(13)],[(j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i) for j in range(44) for i in range(12)],False),par);m=mat('road','#1b1a30',.3,.0,coat=.5);rd.data.materials.append(m);nt=m.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;tc=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(tc.outputs['Position'],n.inputs['Vector']);f=ma(nt,'SUBTRACT',.62,ma(nt,'MULTIPLY',n.outputs[0],.95));nt.links.new(ma(nt,'MAXIMUM',f,.04),bsdf(m).inputs['Roughness'])
    for sd in(-1,1):bx('kb',tr_,(sd*4.4,0,.09),(1.3,44,.18),.04,par)
    bm=glow('bulb','#ffcf7a',11);bb=sph('bb',.11,8);wm=mat('wire','#0c0b18',.6)
    for q,(y0,z0) in enumerate(((-15,7.4),(-8,8.2),(-3.2,7.9),(4,8.4),(9.5,7.6),(16,8.0))):
        P=[(-5+10*i/16,y0+math.sin(q*2+i*.3)*.25,z0-1.1*(1-((i-8)/8)**2)) for i in range(17)];curve('w',P,.022,False,par,wm)
        for p in P[1:-1]:o=obj('bl',bb,par);o.location=(p[0],p[1],p[2]-.14)
    bb.materials.append(bm)
    for q in range(5):curve('w',[(-5+10*i/12,-18+q*8.5+i*.35,9.4+q%2*.7-.7*(1-((i-6)/6)**2)) for i in range(13)],.018,False,par,wm)
    for x,y in((3.4,-9),(-3.5,10.5)):   # fruit carts
        bx('ct',wood,(x,y,1.0),(1.5,2.6,.16),.04,par)
        for a in(-1,1):
            for b in(-.8,.8):o=obj('wh',lathe('wh',[(.10,-.06),(.42,-.06),(.46,0),(.42,.06),(.10,.06)],24),par,met);o.rotation_euler=(0,pi/2,0);o.location=(x+a*.72,y+b,.46)
        for j in range(46):o=obj('fr',bpy.data.meshes.get('frt') or sph('frt',.17,8),par);o.data.name='frt';o.location=(x+R.uniform(-.55,.55),y+R.uniform(-1.05,1.05),1.2+R.uniform(0,.28));o.data.materials.append(mat('orng','#ff8c1a',.45)) if not o.data.materials else 0
        bx('pl',met,(x,y,2.0),(.07,.07,2.0),.02,par);o=obj('um',lathe('um',[(1.6,0),(1.1,.38),(.5,.6),(0,.68)],12),par,mat('umb','#e5383b',.7));o.location=(x,y,2.75)
    if lamps:
        for x,y,c,p in((-3.6,-6,'#ffb060',190),(3.6,3,'#ff5fa0',150),(-3.6,8,'#4fdcff',150),(3.4,-14,'#ffc070',200),(-3.2,16,'#ffb060',190)):light('POINT',(x,y,3.4),None,p,c,.4,par)
    cd=mat('cloud','#8f94c8',.95,emit=.06);R2=random.Random(2)
    if not rain:return par
    # rain: one mesh, falls with sim time
    v=[];f=[];N=6500;top=62
    for i in range(N):
        x,y,z=R2.uniform(-5.6,5.6),R2.uniform(-22,22),R2.uniform(0,top);r=.017*R2.uniform(.8,1.7);l=r*3.2;s=len(v);v+=[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z),(x,y,z-l*.6),(x,y,z+l*1.5)];f+=[(s,s+1,s+5),(s+1,s+2,s+5),(s+2,s+3,s+5),(s+3,s,s+5),(s+1,s,s+4),(s+2,s+1,s+4),(s+3,s+2,s+4),(s,s+3,s+4)]
    rm=mat('rain','#cfe4ff',.08,.0,emit=.62,coat=1.)
    if clip:
        nt=rm.node_tree;ou,sk=outnode(rm);g=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs['Position'],sp.inputs[0]);tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(ma(nt,'GREATER_THAN',sp.outputs[2],17.2),mx.inputs[0]);nt.links.new(sk,mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0])
    o=obj('rain',mesh('rain',v,f,True),par,rm);anim(o,loc=lambda t:(0,0,-min(46.,13*T(t))));return par
def shards(pot,hv,T,th,par,scale=1.):
    """pot profile split into voronoi pieces that fly out; painted bands"""
    R=random.Random(8);nu,nv=150,64;prof=[(.0,-.92),(.45,-.86),(.80,-.62),(1.0,-.22),(1.02,.10),(.88,.42),(.62,.62),(.50,.70),(.50,.80),(.66,.92)]
    def pr(u):x=u*(len(prof)-1);i=min(len(prof)-2,int(x));k=x-i;return mix(prof[i],prof[i+1],k)
    G=[[V((pr(j/nv)[0]*math.cos(TAU*i/nu),pr(j/nv)[0]*math.sin(TAU*i/nu),pr(j/nv)[1])) for i in range(nu)] for j in range(nv+1)];S=[];
    for _ in range(46):j=R.uniform(.05,1);a=R.uniform(0,TAU);r,z=pr(j);S.append(V((r*math.cos(a),r*math.sin(a),z)))
    ter=mat('mk','#c4512a',.55);wh=mat('mkw','#fff3dc',.5);ye=mat('mky','#ffc21f',.5);ins=mat('mki','#7a2d16',.8);gr={}
    def band(z,a):
        if .04<z<.16 or -.34<z<-.24:return 1
        if -.22<z<.03:return 2 if int((a/TAU)*18)%2 else 0
        return 0
    for j in range(nv):
        for i in range(nu):
            q=[G[j][i],G[j][(i+1)%nu],G[j+1][(i+1)%nu],G[j+1][i]];c=sum(q,V((0,0,0)))/4;g=min(range(46),key=lambda s:(S[s]-c).length);gr.setdefault(g,[]).append((q,band(c.z,TAU*i/nu)))
    whole=obj('matka',None,par);whole.location=pot;whole.scale=(scale,)*3
    for g,qs in gr.items():
        cen=sum((sum(q,V((0,0,0)))/4 for q,_ in qs),V((0,0,0)))/len(qs);v=[];f=[];mi=[];ix={}
        def vid(p,inn):
            k=(round(p.x,4),round(p.y,4),round(p.z,4),inn)
            if k not in ix:n=V((p.x,p.y,p.z*.8)).normalized();ix[k]=len(v);v.append(tuple(p-n*.075*inn-cen))
            return ix[k]
        ed={}
        for q,b in qs:
            o=[vid(p,0) for p in q];n=[vid(p,1) for p in q];f.append(tuple(o));mi.append(b);f.append(tuple(reversed(n)));mi.append(3)
            for a in range(4):e=(o[a],o[(a+1)%4]);ed[e]=(o[a],n[a],n[(a+1)%4],o[(a+1)%4])
        for (a,b),q in ed.items():
            if (b,a) not in ed:f.append(q);mi.append(3)
        me=mesh('sh',v,f,False);[me.materials.append(m) for m in(ter,wh,ye,ins)]
        for p,m in zip(me.polygons,mi):p.material_index=m
        o=obj('sh',me,whole);d=(cen+V((0,.12,0))).normalized();vel=d*R.uniform(7,17)+hv*.6+V((0,0,R.uniform(0,3)));w=V((R.uniform(-16,16),R.uniform(-16,16),R.uniform(-16,16)))
        def lo(t,c=cen,vel=vel):b=max(0,T(t)-th);e=(1-math.exp(-2.6*b))/2.6;p=c+vel*e-V((0,0,4.6*b*b));p.z=max(p.z,-pot[2]+.1);return tuple(p)
        anim(o,loc=lo,rot=lambda t,w=w:tuple(w*(1-math.exp(-2*max(0,T(t)-th)))/2))
    return whole
def curd(pot,hv,T,th,par):
    R=random.Random(12);mb=bpy.data.metaballs.new('dahi');mb.render_resolution=.06;mb.resolution=.3;mb.threshold=.35;o=obj('dahi',mb,par,mat('dahi','#fffaf0',.22,emit=.10,coat=1.));o.location=pot
    for i in range(150):
        e=mb.elements.new();e.type='BALL';far=R.random();a=R.uniform(0,TAU);u=R.uniform(-.25,1);d=V((math.cos(a)*math.sqrt(1-u*u),math.sin(a)*math.sqrt(1-u*u),u));s=mix(2.5,19,far)*R.uniform(.8,1.1);r=mix(.36,.095,far)*R.uniform(.8,1.2);vel=d*s+hv*.75
        def co(t,d=d,vel=vel):b=max(0,T(t)-th);x=(1-math.exp(-2.8*b))/2.8;p=d*.25+vel*x-V((0,0,4.6*b*b));p.z=max(p.z,-pot[2]+.08);return tuple(p)
        bake(mb,f'elements[{i}].co',co,3);bake(mb,f'elements[{i}].radius',lambda t,r=r:r if T(t)>=th else .05,1)
    ms=sph('dr',1,8);ms.materials.append(bpy.data.materials['dahi'])
    for i in range(190):
        a=R.uniform(0,TAU);u=R.uniform(-.6,1);d=V((math.cos(a)*math.sqrt(1-u*u),math.sin(a)*math.sqrt(1-u*u),u));vel=d*R.uniform(8,24)+hv*.6;q=obj('dr',ms,par);r=R.uniform(.018,.055)
        def lo(t,d=d,vel=vel):b=max(0,T(t)-th);x=(1-math.exp(-2.8*b))/2.8;p=V(pot)+d*.3+vel*x-V((0,0,4.6*b*b));p.z=max(p.z,.03);return tuple(p)
        anim(q,loc=lo,scale=lambda t,r=r:r if T(t)>=th else 0)
POT=V((0,.15,6.55))
def handi(T,th,par):
    rp=mat('rope','#d8b27a',.9);ob=mat('mg1','#ff8a12',.8);yb=mat('mg2','#ffc21f',.8);lf=mat('lf','#2f8a3a',.7);b1=sph('m1',.13,8);b2=b1.copy();b1.materials.append(ob);b2.materials.append(yb);Zr=lambda x:8.55-.95*(1-(x/5)**2)
    curve('rp',[(-5+10*i/24,.15,Zr(-5+10*i/24)) for i in range(25)],.04,False,par,rp)
    for i in range(61):
        x=-4.9+9.8*i/60;o=obj('m',b1 if i%2 else b2,par);o.location=(x,.15,Zr(x)-.10)
        if i%5==0 and abs(x)>.9:
            for j in range(4):o=obj('m',b2 if j%2 else b1,par);o.location=(x,.15,Zr(x)-.30-.2*j)
        if i%5==2:o=obj('lf',rbox('lfm',.16,.03,.42,.012,1),par,lf);o.location=(x,.15,Zr(x)-.36)
    for a in range(3):
        c=curve('hr',[(.52*math.cos(TAU*a/3),.15+.52*math.sin(TAU*a/3),POT.z+.85),(0,.15,Zr(0))],.028,False,par,rp)
HV=V((0,4.6,1.2))
def heroM(T,th):
    P0=V((-.15,-1.02,4.72))
    def f(t):
        b=T(t)-th;p=P0+HV*b-V((0,0,6*b*b));z=p.z;p.z=max(z,.95);p.y=min(p.y,P0.y+4.6*.95);ld=eo(seg(b,.80,.90));up=back(seg(b,1.25,1.7),1.1);p.z=p.z+(1.62-.95)*up;pit=mix(-.30,.10,seg(b,-.6,.25));pit=mix(pit,-.40*(1-up),ld)
        M=orient(V((0,1,0)),V((0,0,1))).to_4x4()@Matrix.Rotation(-pit*-1,4,'X')@Matrix.Rotation(-.18*(1-ld),4,'Z');M.translation=p;return M
    return f
def heropose(T,th):
    def f(t):
        b=T(t)-th;w=eio(seg(b,-.34,-.02));ld=eo(seg(b,.72,.88));pu=V((.30,-.34,1.55));hr=V((.95,.75,.10)).lerp(V((.75,.35,1.35)),eio(seg(b,-.7,-.3))).lerp(pu,w).lerp(V((.62,-.62,-.72)),ld);hl=V((-1.0,-.35,.35)).lerp(V((-.92,.62,-.25)),w).lerp(V((-1.0,.65,.65)),ld)
        fl=V((-.32,-.72,-.62)).lerp(V((-.36,.55,-1.0)),w).lerp(V((-.42,-.62,-.70)),ld);fr=V((.32,.75,-1.0)).lerp(V((.34,-.62,-.55)),w).lerp(V((.42,.62,-.70)),ld);return {'hl':hl,'hr':hr,'fl':fl,'fr':fr}
    return f
def s1(D,h=1.32,r=6.0,q=.12,w2=1.45):
    setup('s1',D,.16);sky(.55,.9,NH,'#241d5c','#0c0a26');th=.62;rm=remap([(0,.47),(h,.47),(h+.14,.62),(h+.34,.03),(h+.5,.006),(r,.006),(r+.22,1.05),(D,1.05)]);k0=th-rm(h);T=lambda t:k0+rm(t);TA=lambda t:T(t)+.6
    par=gali(TA);handi(T,th,par);shards(POT,HV,T,th,par);curd(POT,HV,T,th,par);Mr=heroM(T,th);Hero(Mr,heropose(T,th),lambda t:T(t)+2,look=lambda t:(.0,-.38*(1-eo(seg(T(t)-th,.5,.8)))),blink=(.4,3.2,5.0),squint=lambda t:.4,grav=7,floor=0)
    R=random.Random(4);pm=[mat('pt%d'%i,c,.8) for i,c in enumerate(('#ff8a12','#ffc21f','#ff5a2a'))]
    for i in range(90):
        a=R.uniform(0,TAU);u=R.uniform(-.3,1);d=V((math.cos(a),math.sin(a),u));vel=d*R.uniform(5,15);o=obj('pt',rbox('pt',.13,.02,.17,.008,1),par,R.choice(pm));w=R.uniform(-14,14)
        def lo(t,d=d,vel=vel):b=max(0,T(t)-th);x=(1-math.exp(-3.4*b))/3.4;p=POT+V((0,0,1.0))+d*.5+vel*x-V((0,0,1.8*b*b));return tuple(p)
        anim(o,loc=lo,rot=lambda t,w=w,a=a:(a+w*T(t),w*.7*T(t),a),scale=lambda t:1 if T(t)>=th else 0)
    gm=glow('rg','#eafff6',7);tor=torus(1,.014,gm);tor.location=POT;tor.rotation_euler=(.5,.2,0);anim(tor,scale=lambda t:0 if not h<t<h+.5 else 9*eo(seg(t,h,h+.5)))
    fl=light('POINT',tuple(POT),None,900,'#ffe6b0',.5,None,False);bake(fl.data,'energy',lambda t:1600*math.exp(-9*max(0,t-h))*(t>=h),1)
    C0=V((0,-.2,5.35))
    kp=path([(0,(14,7.0,-2.9)),(h,(4,6.6,-1.7)),(h+.35,(-16,6.0,-.9)),(2.6,(-105,4.7,-.4)),(3.5,(-190,6.8,2.0)),(4.4,(-282,4.7,-1.0)),(5.2,(-350,6.0,-2.0)),(r,(-372,6.2,-2.6)),(D,(-366,7.2,-3.4))])
    def pos(t):
        a,d,z=kp(t);a=math.radians(a);return V((max(-4.1,min(4.1,d*math.sin(a))),C0.y+d*math.cos(a),max(.7,C0.z+z)))
    def lk(t):b=eio(seg(t,r+.05,r+.8));return C0.lerp(Mr(t).to_translation()+V((0,0,.6)),max(b,.45*(1-seg(t,h-.3,h+.2))))
    cam=camera(lambda t:tuple(pos(t)+shk(t,[h,r+.92],.22,7)),lambda t:tuple(lk(t)),lambda t:mix(mix(21,20,eio(seg(t,h,h+.5))),20,eio(seg(t,r,D))),roll=lambda t:.10*math.sin(t*1.7)+.22*math.sin(pi*seg(t,2.2,4.6)))
    light('AREA',(0,-9,10),tuple(C0),900,'#8fa8ff',4);light('AREA',(2.5,8,7.5),tuple(C0),520,'#ffd9b0',3,None,True,.4)
    cr=TX('cr',CREAM);ye=TX('ye','#ffd02e');mi=TX('mi','#6dffce');camtext(cam,'TIME',1.75,ye,q,z=4.1,d=8.4,out=h-.02,ext=.2);camtext(cam,'ROK SAKTE HO?',.74,cr,q+.22,z=2.95,d=8.4,out=h-.02,ext=.12,step=.02)
    camtext(cam,'ROK DIYA',1.15,mi,w2+.18,z=4.0,d=8.4,sc=.10,out=2.95,ext=.18)
    hazeall(NH,8,90,.88)
# ------------------------------------------------ desk world
DZ=-1.3
def wood_mat():
    m=mat('desk','#5a3320',.38,coat=.35);nt=m.node_tree;w=nt.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=.10;w.inputs['Distortion'].default_value=9;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=.6;g=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],w.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*lin('#4f2d1b'),1);e[1].color=(*lin('#68402a'),1);nt.links.new(w.outputs[1 if len(w.outputs)>1 else 0],r.inputs[0]);nt.links.new(r.outputs[0],bsdf(m).inputs['Base Color']);return m
KY=lambda r:-44.5-6.1*r
def desk(tank=True,keys=True,wm=None):
    dk=wood_mat();o=bx('desk',dk,(0,-20,DZ-3),(420,300,6),.5);al=mat('alu','#b9bdd0',.28,.55);bk=mat('kb','#14142a',.45);kc=mat('kc','#23233f',.42,coat=.3)
    if tank:
        bs=mat('base','#2a1a14',.4,coat=.6);bx('base',bs,(0,0,-.68),(25,47,1.24),.3);fr=mat('tfr','#e9c46a',.25,.4,emit=.12);gl=mat('tgl','#cfe9ff',.03,alpha=.07,coat=1.)
        for x in(-12.2,12.2):
            for y in(-23.2,23.2):bx('fr',fr,(x,y,8.6),(.45,.45,17.6),.1)
            bx('fr',fr,(x,0,17.4),(.45,46.8,.45),.1);bx('gl',gl,(x,0,8.6),(.08,46,17),.02)
        for y in(-23.2,23.2):bx('fr',fr,(0,y,17.4),(24.8,.45,.45),.1);bx('gl',gl,(0,y,8.6),(24,.08,17),.02)
        cd=mat('cloud','#b9bde8',.95,emit=.12);R=random.Random(3)
        for i in range(70):o=obj('cd',sph('cd',1,12,.75),None,cd);o.location=(R.uniform(-9.5,9.5),R.uniform(-20,20),R.uniform(17.6,20));o.scale=(R.uniform(1.6,3.8),)*3
        pl=mat('plq','#e9c46a',.3,.4,emit=.1);bx('plq',pl,(0,23.75,-.66),(9.5,.3,.95),.08);h=obj('ph');h.location=(0,23.95,-.90);h.rotation_euler=(0,0,pi);text('TECHNIBABA GALI',.62,mat('pq','#2a1a14',.5),parent=h,ext=.03,bev=.005)
    bx('lb',al,(0,-67,DZ+1.2),(100,66,2.4),1.0);bx('kbd',bk,(0,-58,DZ+2.45),(90,36,.25),.1);bx('pad',mat('pad','#a4a8bd',.35,.4),(0,-37,DZ+2.45),(30,1.2,.1),.04)
    H=obj('hinge');H.location=(0,-99.5,DZ+2.2);H.rotation_euler=(.20,0,pi);o=obj('lid',rbox('lid',100,1.6,66,1.2,4),H,al);o.location=(0,.9,33);o=obj('bez',rbox('bez',97,.4,63,.8,4),H,bk);o.location=(0,0,33)
    K={}
    if keys:
        lb=TX('kl','#dfe4ff',.5);rows=['1234567890','QWERTYUIOP','ASDFGHJKL','ZXCVBNM'];rows=rows[::-1]
        for r in range(4):
            n=14;row=rows[r]
            for i in range(n):
                x=(i-6.5)*6.15+(r%2)*1.2;ko=obj('k',rbox('k',5.5,5.4,1.3,.45,3),None,kc);ko.location=(x,KY(r+1),DZ+3.1);K[(r,i)]=ko;j=n-1-i-(n-len(row))//2
                if 0<=j<len(row):h=obj('kh',None,ko);h.rotation_euler=(-pi/2,0,pi);h.location=(1.6,-1.2,.66);text(row[j],1.9,lb,parent=h,ext=.02,bev=.004)
        for x,w in((-34,20),(34,20)):ko=obj('k',rbox('k',w,5.4,1.3,.45,3),None,kc);ko.location=(x,KY(0),DZ+3.1)
    g=mat('gls','#e9f4ff',.03,alpha=.16,coat=1.);te=mat('tea','#b5622a',.12,emit=.10,coat=1.);h=obj('chai');h.location=(37,8,DZ);o=obj('gl',lathe('gl',[(0,0),(6,0),(7.8,20),(7.3,20),(5.6,1),(0,1)],48,lambda a,z:.16*math.cos(a*14)*(z>1.2)),h,g);o=obj('te',lathe('te',[(0,1.1),(5.5,1.1),(7.0,16.5),(0,16.6)],48),h,te);bx('cst',mat('cst','#c9306a',.8),(37,8,DZ+.3),(20,20,.5),.2)
    pt=mat('pot','#e8e2d4',.6);o=obj('pl',lathe('pl',[(0,0),(9,0),(12,18),(10.8,18),(10,15),(0,15)],40),None,pt);o.location=(-66,-52,DZ);gm=mat('leaf','#2f8f55',.5,coat=.3);R=random.Random(5)
    for i in range(20):
        a=TAU*i/20+R.uniform(-.2,.2);o=obj('lf',lathe('lf',[(0,0),(1.6,5),(2.5,12),(1.7,20),(0,27)],12),None,gm);o.scale=(1,.22,R.uniform(.8,1.25));o.location=(-66,-52,DZ+15);o.rotation_euler=(R.uniform(.25,.85),0,a)
    for i,(c,rz) in enumerate((('#ffc21f',.2),('#5de0b0',-.15))):o=bx('nt',mat('nt%d'%i,c,.8),(-34-i*3,16+i*13,DZ+.2+.2*i),(13,13,.3),.05,None,(0,0,rz))
    o=obj('pen',lathe('pen',[(0,0),(.25,1.2),(.8,3.4),(.8,34),(0,34)],10),None,mat('pen','#ff6a2b',.5));o.rotation_euler=(pi/2,0,2.4);o.location=(-28,38,DZ+.9)
    wl=mat('wall','#2d2a5e',.9);bx('wall',wl,(0,-190,120),(700,4,360),.5);bm=glow('fb','#ffc46a',7);bs_=sph('fbs',1.3,10);bs_.materials.append(bm);wm_=mat('fw','#0c0b18',.7)
    for q in range(3):
        P=[(-150+300*i/22,-185,118+q*30-26*(1-((i-11)/11)**2)) for i in range(23)];curve('fw',P,.25,False,None,wm_)
        for p in P:o=obj('fb',bs_);o.location=p
    light('AREA',(-95,60,130),(0,-20,0),230000,'#ffcf9a',50,None,True,.15);light('AREA',(110,-120,120),(0,-40,10),150000,'#7f8dff',60,None,False,.15);light('AREA',(20,170,90),(0,-30,10),60000,'#ffe9d0',60,None,False,.1)
    return H,K
def screen(H,D,t0,prev=None,code=True,step=.16):
    """laptop UI: code typing left, preview right. H local: x right (seen from the front), -y to viewer, z up"""
    bg=TX('ubg','#0a0c22',.75);bsdf(bg).inputs['Coat Weight'].default_value=0
    for m in(bg,):
        for l in list(m.node_tree.links):
            if l.to_socket.name=='Emission Color':m.node_tree.links.remove(l)
        bsdf(m).inputs['Emission Color'].default_value=(*lin('#0a0c22'),1)
    o=obj('ubg',rbox('ubg',93,.1,59,.2,2),H,bg);o.location=(0,-.30,33)
    if not code:return
    ed=mat('ued','#070a1c',1.,emit=.9);ed['nw']=1;cv=TX('ucv','#080919',.9)
    bsdf(cv).inputs['Coat Weight'].default_value=0;[cv.node_tree.links.remove(l) for l in list(cv.node_tree.links) if l.to_socket.name=='Emission Color'];bsdf(cv).inputs['Emission Color'].default_value=(.0023,.0028,.010,1);bsdf(cv).inputs['Emission Strength'].default_value=1.35;bsdf(cv).inputs['Base Color'].default_value=(0,0,0,1)
    mg=TX('ucu',MINT,2.);
    for q,c in enumerate(('#ff5f57','#ffbd2e','#28c840')):o=obj('dt',sph('dt',.8,10),H,TX('dt%d'%q,c,1.));o.location=(-43+2.6*q,-.5,59)
    h=obj('ut',None,H);h.location=(-8,-.5,57.8);text('BLENDER + CLAUDE',2.4,TX('uh','#dfe4ff',.8),parent=h,ext=.03,bev=.004)
    for i in range(7):
        z=51-5.6*i;im=obj('ln',imgplane('ln%d'%i,f'{HERE}/code{i}.png',56,4.26,1.35),H);im.location=(-16.5,-.45,z)
        for m in im.data.materials:m['nh']=1;m['nw']=1
        a=t0+step*i;d=step*1.5;c=obj('cv',rbox('cv',56,.02,4.6,.002,1),H,cv);anim(c,loc=lambda t,a=a,z=z,d=d:(-16.5+28*seg(t,a,a+d),-.55,z),scale=lambda t,a=a,d=d:(1-seg(t,a,a+d),1,1) if t<a+d else 0);k=obj('cu',rbox('cu',1.2,.02,3.8,.002,1),H,mg);anim(k,loc=lambda t,a=a,z=z,d=d:(-44.5+56*seg(t,a,a+d),-.6,z),scale=lambda t,a=a,d=d:1 if a<=t<a+d else 0)
    if prev:
        im=obj('pv',imgplane('pv',prev,27,48,1.25),H);im.location=(30,-.45,29);m=im.data.materials[0];m['nh']=1;m['nw']=1
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE':n.image.source='MOVIE';u=n.image_user;u.frame_duration=400;u.frame_start=1;u.frame_offset=30;u.use_auto_refresh=True;u.use_cyclic=True
        bd=obj('pb',rbox('pb',28,.06,49,.2,3),H,mg);bd.location=(30,-.36,29)
    return
def dcam():pass
def s2(D,w=1.55):
    setup('s2',D,.10);sky(.5,.8,'#2b2760','#241d5c','#0c0a26');T=lambda t:1.2+t;gali(lambda t:.5+t,clip=True,seed=5);H,K=desk();screen(H,D,D-.6,HERE+'/prev.mp4');th=-5
    root=lambda t:Matrix.Translation((0,3.2,1.62))@orient(V((.15,1,0)),V((0,0,1))).to_4x4();Hero(root,lambda t:{'hl':V((-.8,-.2,-.42)),'hr':V((.95+.18*math.sin(t*13),-.3,1.2)),'fl':V((-.34,0,-1.38)),'fr':V((.34,0,-1.38)),'flat':1},T,look=lambda t:(0,-.2),blink=(1.,),floor=0)
    cp=path([(0,(.6,9.5,1.9)),(.5,(1.2,15,3.2)),(1.1,(2.5,34,9)),(1.9,(8,80,33)),(2.8,(14,110,49)),(D,(10,116,51))]);lk=path([(0,(0,2,2.6)),(.6,(0,0,3.6)),(1.2,(0,-2,5)),(2.0,(1,-24,13)),(D,(1,-28,17))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[1.0],.05,7)),lambda t:tuple(lk(t)),lambda t:mix(20,30,eio(seg(t,.8,2.4))),roll=lambda t:.16*math.sin(pi*seg(t,.2,2.4)))
    cam.data.clip_end=2000;camtext(cam,'POORI GALI',.98,TX('cr',CREAM),w,z=4.3,d=9.5,ext=.16);camtext(cam,'TABLE PE!',1.12,TX('ye','#ffd02e'),w+.35,z=3.05,d=9.5,ext=.18)
def s3(D,c=1.35,f=2.7):
    setup('s3',D,.10);sky(.5,.8,'#2b2760','#241d5c','#0c0a26');gali(lambda t:.5+t,clip=True,seed=5);H,K=desk();screen(H,D,c-.15,HERE+'/prev.mp4',step=.15)
    root=lambda t:Matrix.Translation((0,3.2,1.62))@orient(V((.15,1,0)),V((0,0,1))).to_4x4();Hero(root,lambda t:{'hl':V((-.8,-.2,-.42)),'hr':V((.95,-.3,1.2)),'fl':V((-.34,0,-1.38)),'fr':V((.34,0,-1.38)),'flat':1},lambda t:t,floor=0)
    cp=path([(0,(-30,64,30)),(c-.25,(-20,50,27)),(c+.35,(8,8,42)),(f-.1,(12,-6,38)),(f+.45,(-24,-42,33)),(D,(-28.5,-50,31.5))]);lk=path([(0,(0,0,7)),(c-.25,(0,-4,8)),(c+.35,(10,-99,34)),(f-.1,(9,-101,34)),(f+.45,(-29,-102,30.5)),(D,(-30,-102,30.5))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[.35,f+.3],.25,8)),lambda t:tuple(lk(t)),lambda t:mix(27,24,eio(seg(t,c-.2,c+.4))),roll=lambda t:-.09*(1-eio(seg(t,0,c)))+.12*math.sin(pi*seg(t,c-.2,c+.5)));cam.data.clip_end=2000
    camtext(cam,'KAISE BANA?',.92,TX('ye','#ffd02e'),.12,z=4.3,d=9.5,out=c-.05,ext=.16)
    wireall((0,0,6),lambda t:30*eio(seg(t,.18,.75)) if t<c+.6 else 30,line=.018,skip=[m for m in bpy.data.materials if m.name in('desk','alu','kb','kc','wall','fb','fw','leaf','pot','gls','tea','cst','nt0','nt1','pen','tfr','tgl','rain')])
def s4(D,h=(.22,.62,1.02),f=2.0,c=3.0,e=4.6):
    setup('s4',D,.12);sky(.6,.8,'#2b2760','#241d5c','#0c0a26');H,K=desk(tank=False);screen(H,D,0,code=False);yk=KY(2)+.0;top_=DZ+3.75
    fk=obj('fk');red=mat('fkm','#ff2f4a',.25,coat=.9,emit=.4);bx('fkb',red,(0,0,0),(12.6,5.4,1.7),.5,fk);hh=obj('fh',None,fk);hh.rotation_euler=(-pi/2,0,pi);hh.location=(0,.0,.86)
    hit=f+.30;prs=lambda t,a:-.75*math.exp(-6*max(0,t-a))*(t>=a)*(1-.0)-.0
    yf=KY(0)+.6;anim(fk,loc=lambda t:(0,yf,top_-.35+.9*prs(t,hit)));cw=TX('cw_',CREAM,.8);h2=obj('fh2',None,fk);h2.location=(0,3.36,-.62);h2.rotation_euler=(0,0,pi)
    bx('fpl',red,(0,2.6,-.2),(12.6,.6,1.9),.25,fk);h2.location=(0,2.93,-.72);
    def rc(t):k=eio(seg(t,hit,hit+.12));return (*mix(lin('#ff2f4a'),lin('#12b886'),k),1.)
    for nm in('Base Color','Emission Color'):bake(red.node_tree,f'nodes["Principled BSDF"].inputs["{nm}"].default_value',rc,4)
    # hop path over keys
    pts=[(-.35,(-13,KY(3),0)),(h[0],(-7.6,KY(2),0)),(h[1],(-2.0,KY(1),0)),(h[2],(3.6,KY(1),0)),(f-.42,(3.6,KY(1),0)),(hit,(0,yf,.12))]
    for (t0,p) in pts[1:4]:
        k=min(K.values(),key=lambda o:(V((o.location.x,o.location.y,0))-V((p[0],p[1],0))).length);b=k.location.copy();anim(k,loc=lambda t,b=b,a=t0:(b.x,b.y,b.z+prs(t,a)*.7));gm=glow('kg%d'%int(t0*100),MINT,1);o=bx('kg',gm,tuple(b-V((0,0,.45))),(6.0,5.9,.5),.2);bake(gm.node_tree,'nodes["Principled BSDF"].inputs["Emission Strength"].default_value',lambda t,a=t0:7*math.exp(-3.5*max(0,t-a))*(t>=a),1)
    def base(t):
        if t<=pts[0][0]:return V(pts[0][1]),0,1
        if t>=pts[-1][0]:
            a=hit;return V((0,yf,.12+prs(t,a)*.9)),0,1
        i=max(k for k in range(len(pts)) if pts[k][0]<=t);(a,p),(b,q)=pts[i],pts[i+1];u=(t-a)/(b-a);H_=0 if (V(p)-V(q)).length<.1 else (4.6 if i==4 else 1.5);p,q=V(p),V(q);v=p.lerp(q,eio(u) if i==4 else u);j=4*u*(1-u);v.z+=H_*j;return v,j if H_ else 0,1
    lands=[h[0],h[1],h[2],hit];cr_=lambda t:max([0]+[math.exp(-((t-a)/.09)**2) for a in lands]+[.9*math.exp(-((t-(f-.42))/.10)**2)])
    turn=lambda t:-.55*(1-eio(seg(t,h[2],h[2]+.3)))
    fly=lambda t:base(t)[1]
    def root(t):
        v,j,_=base(t);z=top_+1.62-.40*cr_(t)*(1-min(1,j*3))+v.z+.03*math.sin(t*5);M=orient(V((-math.sin(turn(t))*-1,1,0)),V((0,0,1))).to_4x4();fl=TAU*eio(seg(t,f-.36,hit-.04));M=Matrix.Translation((v.x,v.y,z))@M@Matrix.Translation((0,0,.2))@Matrix.Rotation(-fl,4,'X')@Matrix.Translation((0,0,-.2))@Matrix.Rotation(.10*math.sin(t*2.6),4,'Z');return M
    cm=lambda t:eio(seg(t,c+.2,c+.45))*(1-eio(seg(t,e-.1,e+.15)));wv=lambda t:eio(seg(t,e,e+.25))
    def pose(t):
        v,j,_=base(t);w=cl(j*2);s=math.sin(t*9);hl=V((-.82,-.3+.25*s,-.35)).lerp(V((-1.05,-.1,.75)),w);hr=V((.82,-.3-.25*s,-.35)).lerp(V((1.05,-.1,.75)),w)
        k=eio(seg(t,1.1,1.3))*(1-eio(seg(t,f-.5,f-.35)));hr=hr.lerp(V((.42,-1.35,.42)),k);hl=hl.lerp(V((-.75,-.25,-.45)),k)
        hl=hl.lerp(V((-.62,.10,1.42+.05*math.sin(t*14))),cm(t));hr=hr.lerp(V((.62,.10,1.42-.05*math.sin(t*14))),cm(t));hr=hr.lerp(V((1.0+.22*math.sin(t*15),-.35,1.15)),wv(t));hl=hl.lerp(V((-.80,-.18,-.35)),wv(t))
        gz=-1.38+.40*cr_(t)*(1-min(1,j*3));fl=V((-.34,0,gz)).lerp(V((-.34,-.62,-.62)),w);fr=V((.34,0,gz)).lerp(V((.34,-.45,-.78)),w);return {'hl':hl,'hr':hr,'fl':fl,'fr':fr,'flat':1}
    Hero(root,pose,lambda t:t,look=lambda t:(.08*math.sin(t*2),-.12-.25*cm(t)*0),blink=(.8,1.7,3.4,5.0),wind=(6,-2,1),grav=8,floor=top_)
    sm=glow('spk','#ffd27a',11);sparks(120,hit,(0,yf,top_+.6),sm,2,(5,15),.9,12,.05,.75);gm=glow('rg',MINT,8);shock(hit,(0,yf,top_+.7),gm,16,.6,(pi/2,0,0),.010);sparks(90,hit,(0,yf,top_+1),glow('cf',MINT,7),5,(4,13),1.1,9,.06)
    # laptop screen: avatar, FOLLOW pill, comment
    wh=TX('bw','#fffaf0',.95);nv=TX('bn','#1c2368',.6);[nv.node_tree.links.remove(l) for l in list(nv.node_tree.links) if l.to_socket.name=='Emission Color'];bsdf(nv).inputs['Emission Color'].default_value=(*lin('#141a52'),1)
    co=coin(26);co.parent=H;anim(co,loc=lambda t:(0,-3.2,51.5),rot=lambda t:(0,0,TAU*1.0*eo(seg(t,hit,hit+.9))+.3*math.sin(t*2)))
    pr=mat('pill','#ff2f4a',.3,coat=.6,emit=.75);pr['nw']=1;pb=obj('pill',None,H);bmp=lambda t:.10*math.exp(-6*max(0,t-hit))*math.cos(20*max(0,t-hit))*(t>=hit);anim(pb,loc=lambda t:(0,-1.6,36),scale=lambda t:1+bmp(t)+.015*math.sin(t*6));obj('pbx',rbox('pbx',38,1.4,11.5,.6,5,5.),pb,pr)
    for nm in('Base Color','Emission Color'):bake(pr.node_tree,f'nodes["Principled BSDF"].inputs["{nm}"].default_value',rc,4)
    text('FOLLOW',6.0,TX('pw','#fffaf0',.95),z=-2.1,y=-.85,ext=.12,bev=.02,track=.04,parent=pb)
    bb=obj('bub',None,H);anim(bb,loc=lambda t:(0,-2.2,22.5+.4*math.sin(t*3)),scale=lambda t:0 if t<c-.02 else back(seg(t,c-.02,c+.28),2.2));obj('bb',rbox('bb',42,1.2,11,.5,5,4.),bb,wh)
    for o,p,i in text('SEEKHNA HAI',5.0,nv,z=-1.75,y=-.75,ext=.12,bev=.02,track=.05,parent=bb):anim(o,scale=lambda t,a=c+.42+.065*i:0 if t<a else back(seg(t,a,a+.14),3))
    cp=path([(0,(-9.5,-46.5,5.6)),(1.0,(2.2,-39.8,5.2)),(f-.15,(2.4,-35.5,5.4)),(hit,(.6,-32.4,5.7)),(e,(-.6,-32.0,5.9)),(D-.3,(.1,-32.8,5.7)),(D,(0,-34.5,5.3))]);lk=path([(0,(-9.5,KY(2),5.2)),(.9,(2.6,KY(1),5.6)),(f-.2,(2.2,KY(0),6.2)),(hit,(0,yf,7.2)),(e,(0,yf,7.3)),(D,(0,yf,7.1))])
    cam=camera(lambda t:tuple(cp(t)+shk(t,[*h],.04,9)+shk(t,[hit],.25,7)),lambda t:tuple(lk(t)),lambda t:24,roll=lambda t:.09*(1-seg(t,0,1.1))+.02*math.sin(t*2));cam.data.clip_end=2000
    light('AREA',(-7,-22,16),(0,yf,5),5200,'#ffe2bd',6,None,True,.03);light('AREA',(12,-72,20),(0,yf,5),6500,'#7fa0ff',8,None,False,.1)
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
