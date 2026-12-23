import bpy,json,math,random,os,sys
from mathutils import Vector,Matrix,Euler
FPS=30
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
INK,NAVY,MINT,RED,YEL,CREAM,ORG='#0b0a1f','#14124a','#5de0b0','#e5383b','#ffc21f','#fff3dc','#f4811f'
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def seg(t,a,b):return cl((t-a)/(b-a)) if b>a else float(t>=a)
def eo(x):return 1-(1-cl(x))**3
def eo5(x):return 1-(1-cl(x))**5
def ei(x):return cl(x)**3
def eio(x):x=cl(x);return x*x*(3-2*x)
def back(x,s=1.9):x=cl(x)-1;return 1+(s+1)*x**3+s*x*x
def spring(t,f=2.6,d=5.):return 0. if t<=0 else 1-math.exp(-d*t)*math.cos(2*math.pi*f*t)
def mix(a,b,k):
    if isinstance(a,(int,float)):return a+(b-a)*k
    return tuple(x+(y-x)*k for x,y in zip(a,b))
def reset(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.name=name;r=s.render;s.render.engine='BLENDER_EEVEE'
    r.resolution_x,r.resolution_y=1080,1920;r.fps=FPS;e=s.eevee
    e.taa_render_samples=int(os.environ.get('SMP','24'));e.use_raytracing=True;e.ray_tracing_options.resolution_scale='2'
    e.use_shadows=True;e.shadow_ray_count=1;e.shadow_step_count=6
    r.use_motion_blur=True;r.motion_blur_shutter=.55;e.motion_blur_steps=1
    s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=.12
    s.world=bpy.data.worlds.new('w');s.world.use_nodes=True
    return s
def T0(o,T):o['T']=T
class C:pass
C.f0=0;C.f1=1
def bake(idb,path,fn,n):
    """fn(t) with t in shot seconds -> float or tuple; one linear key per frame"""
    if not idb.animation_data:idb.animation_data_create()
    ad=idb.animation_data
    if not ad.action:ad.action=bpy.data.actions.new(getattr(idb,'name','a'))
    fr=range(C.f0-1,C.f1+2);vals=[fn(f/FPS) for f in fr]
    if n==1:vals=[(v,) if not isinstance(v,tuple) else v for v in vals]
    for i in range(n):
        col=[v[i] for v in vals]
        const=max(col)-min(col)<1e-7
        fc=ad.action.fcurve_ensure_for_datablock(idb,path,index=i) if n>1 or path in('location','scale','rotation_euler') else ad.action.fcurve_ensure_for_datablock(idb,path)
        pts=[(fr[0],col[0])] if const else list(zip(fr,col))
        fc.keyframe_points.clear();fc.keyframe_points.add(len(pts));fc.keyframe_points.foreach_set('co',[float(x) for p in pts for x in p])
        for k in fc.keyframe_points:k.interpolation='LINEAR'
        fc.update()
def anim(o,loc=None,rot=None,scale=None):
    if loc:bake(o,'location',loc,3)
    if rot:bake(o,'rotation_euler',rot,3)
    if scale:
        def f(t):
            v=scale(t);v=(v,v,v) if not isinstance(v,tuple) else v
            return tuple(max(1e-4,abs(x)) for x in v)
        bake(o,'scale',f,3)
def obj(name,data=None,parent=None,mat=None):
    o=bpy.data.objects.new(name,data);bpy.context.scene.collection.objects.link(o)
    if parent:o.parent=parent
    if mat and data and hasattr(data,'materials'):
        data.materials.clear();data.materials.append(mat)
    return o
def mat(name,col,rough=.35,metal=0.,emit=0.,coat=0.,trans=0.,ior=1.45,alpha=1.,sss=0.):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    c=(*lin(col),1) if isinstance(col,str) else (*col,1)
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=ior
    b.inputs['Alpha'].default_value=alpha;b.inputs['Subsurface Weight'].default_value=sss
    if emit:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    if trans:m.use_raytrace_refraction=True;m.thickness_mode='SLAB'
    if alpha<1:m.surface_render_method='BLENDED'
    return m
def bsdf(m):return m.node_tree.nodes['Principled BSDF']
def world(col,strength=1.):
    w=bpy.context.scene.world;bg=w.node_tree.nodes['Background']
    def cf(t):
        c=col(t) if callable(col) else col
        return (*(lin(c) if isinstance(c,str) else c),1.)
    if callable(col):bake(w.node_tree,'nodes["Background"].inputs[0].default_value',cf,4)
    else:bg.inputs[0].default_value=cf(0)
    if callable(strength):bake(w.node_tree,'nodes["Background"].inputs[1].default_value',strength,1)
    else:bg.inputs[1].default_value=strength
def area(loc,look,power,size=4.,col='#ffffff',sy=None):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.color=lin(col)
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=obj('area',l);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if callable(power):bake(l,'energy',power,1)
    else:l.energy=power
    return o
def camera(pos,look,lens=50,roll=None,focus=None,fstop=None):
    cd=bpy.data.cameras.new('cam');cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=lens if not callable(lens) else 50;cd.clip_end=400
    c=obj('cam',cd);bpy.context.scene.camera=c;prev=[None]
    def rot(t):
        d=Vector(look(t))-Vector(pos(t));q=d.to_track_quat('-Z','Y')
        e=q.to_euler('XYZ',prev[0]) if prev[0] else q.to_euler()
        if roll:e=(q@Euler((0,0,roll(t))).to_quaternion()).to_euler('XYZ',e)
        prev[0]=e;return tuple(e)
    anim(c,loc=lambda t:tuple(pos(t)),rot=rot)
    if callable(lens):bake(cd,'lens',lens,1)
    if focus:
        cd.dof.use_dof=True;cd.dof.aperture_fstop=fstop or 1.2
        bake(cd,'dof.focus_distance',lambda t:(Vector(focus(t))-Vector(pos(t))).length,1)
    return c
def mesh(name,v,f,smooth=True):
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.update()
    if smooth:m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    return m
def bake_mods(o):
    dg=bpy.context.evaluated_depsgraph_get();m=bpy.data.meshes.new_from_object(o.evaluated_get(dg));old=o.data;o.modifiers.clear()
    if o.type=='MESH':o.data=m
    return m
def rbox(name,sx,sy,sz,bev=.08,segs=4,round_r=None):
    """box; round_r = big corner radius in the XZ plane (cards, phones)"""
    if round_r:
        pts=[];r=round_r
        for cx,cz,a0 in((sx/2-r,sz/2-r,0),(-sx/2+r,sz/2-r,90),(-sx/2+r,-sz/2+r,180),(sx/2-r,-sz/2+r,270)):
            for k in range(9):
                a=math.radians(a0+k*11.25);pts.append((cx+r*math.cos(a),cz+r*math.sin(a)))
        n=len(pts);v=[(x,-sy/2,z) for x,z in pts]+[(x,sy/2,z) for x,z in pts]
        f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        m=mesh(name,v,f,False)
    else:
        x,y,z=sx/2,sy/2,sz/2
        m=mesh(name,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],False)
    o=bpy.data.objects.new('tmp',m);bpy.context.scene.collection.objects.link(o)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=segs;b.limit_method='ANGLE';b.angle_limit=math.radians(50);b.harden_normals=False
    r=bake_mods(o);r.name=name;r.polygons.foreach_set('use_smooth',[True]*len(r.polygons))
    r.set_sharp_from_angle(angle=math.radians(40));bpy.data.objects.remove(o);return r
def lathe(name,prof,n=64,flute=None):
    v=[];f=[];m=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in prof:
            rr=r*(1+(flute(a,z) if flute else 0));v.append((rr*math.cos(a),rr*math.sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for k in range(m-1):f.append((i*m+k,j*m+k,j*m+k+1,i*m+k+1))
    return mesh(name,v,f)
def curve(name,pts,r=.02,cyc=False,parent=None,mat=None):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;return obj(name,c,parent,mat)
HERE=os.path.dirname(os.path.abspath(__file__));ADV=json.load(open(HERE+'/adv.json'));_F={};_G={}
def glyph(ch,size,ext,bev,w='900'):
    k=(ch,size,ext,bev,w)
    if k in _G:return _G[k]
    if w not in _F:
        fn=bpy.data.fonts.load(f'{HERE}/pop{w}.ttf');c=bpy.data.curves.new('cal','FONT');c.font=fn;c.body='H';c.size=1;o=bpy.data.objects.new('cal',c)
        bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update();_F[w]=(fn,o.dimensions.y/{'900':.713,'800':.709,'700':.705,'R':.698}[w]);bpy.data.objects.remove(o)
    fn,cal=_F[w];c=bpy.data.curves.new('g','FONT');c.font=fn;c.body=ch;c.size=size/cal;c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=3;c.resolution_u=8
    o=bpy.data.objects.new('g',c);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update()
    m=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    a=ADV[w][ch]*size
    for v in m.vertices:v.co.x-=a/2;v.co.yz=(-v.co.z,v.co.y)
    m.update();_G[k]=m;return m
def text(s,size,mt,x=0,z=0,y=0,ext=.12,bev=.03,w='900',track=-.01,align='c',parent=None):
    """upright letters facing -Y. Returns [(obj, basepos, i)]"""
    adv=[ADV[w][c]*size+track*size for c in s];W=sum(adv);cx=x-W/2 if align=='c' else x;out=[]
    for i,c in enumerate(s):
        if c!=' ':
            o=obj('L_'+c,glyph(c,size,ext,bev,w),parent);o.data=o.data
            if not o.data.materials:o.data.materials.append(mt)
            o.material_slots[0].link='OBJECT';o.material_slots[0].material=mt
            p=(cx+adv[i]/2,y,z);o.location=p;out.append((o,p,i))
        cx+=adv[i]
    return out
def tiles(nx,ny,s,mt,x0,y0,z0,hfn,h=.6):
    me=rbox('tile',s*.94,s*.94,h,.05,3);me.materials.append(mt)
    for i in range(nx):
        for j in range(ny):
            o=obj('t',me);x=x0+(i-(nx-1)/2)*s;y=y0+(j-(ny-1)/2)*s
            anim(o,loc=lambda t,x=x,y=y:(x,y,z0-h/2+hfn(t,x,y)))
def ripple(t,x,y,t0,cx,cy,amp=1.,v=9.,wl=2.2,dec=2.6):
    d=math.hypot(x-cx,y-cy);u=t-t0-d/v
    if u<=0:return 0.
    return amp*math.exp(-dec*u)*math.sin(2*math.pi*u*v/wl/2)/(1+d*.12)
def cyc(col,y=8,w=60,r=4,depth=60,mt=None,z=0):
    m=mt or mat('cyc',col,.9);bsdf(m).inputs['Roughness'].default_value=max(.75,bsdf(m).inputs['Roughness'].default_value);bsdf(m).inputs['Coat Weight'].default_value=0;bsdf(m).inputs['Specular IOR Level'].default_value=.25;p=[(-depth,0)]+[(y-r+r*math.sin(a*math.pi/2/12),r-r*math.cos(a*math.pi/2/12)) for a in range(13)]+[(y,50)]
    v=[(sx*w,a,b+z) for sx in(-1,1) for a,b in p];n=len(p);o=obj('cyc',mesh('cyc',v,[(i,i+n,i+n+1,i+1) for i in range(n-1)]),None,m);return o
def coin(scale=4.):
    with bpy.data.libraries.load(next(p for p in (HERE+'/../technibaba_clay/clay_set.blend',HERE+'/../../technibaba_clay/clay_set.blend','/mnt/user-data/uploads/Video_Editing/technibaba_clay/clay_set.blend') if os.path.exists(p))) as (a,b):
        b.objects=[n for n in a.objects if n=='Baba' or n.startswith(('Coin_','Logo_'))]
    root=None
    for o in b.objects:
        bpy.context.scene.collection.objects.link(o)
        if o.name.startswith('Baba'):root=o
        o.animation_data_clear()
    root.scale=(scale,)*3;root.location=(0,0,0);root.rotation_euler=(0,0,0)
    bpy.context.view_layer.update();h=obj('CoinRig');root.parent=h
    for m in bpy.data.materials:
        if m.name.startswith('coin') and m.use_nodes and bsdf(m):bsdf(m).inputs['Roughness'].default_value=.22;bsdf(m).inputs['Coat Weight'].default_value=.6
    return h  # radius .24*scale
def sparks(n,t0,origin,mt,seed=1,sp=(4,10),life=1.1,g=9.,sz=.05,up=1.):
    R=random.Random(seed);me=rbox('spk',sz,sz,sz*3,sz*.3,1);me.materials.append(mt)
    for i in range(n):
        a=R.uniform(0,6.283);e=R.uniform(.2,1.3)*up;v=R.uniform(*sp);d=(math.cos(a)*math.cos(e)*v,math.sin(a)*math.cos(e)*v,math.sin(e)*v);rr=R.uniform(-9,9);L=life*R.uniform(.6,1.2)
        o=obj('s',me)
        anim(o,loc=lambda t,d=d:tuple(origin[k]+d[k]*max(0,t-t0)*(1-.25*max(0,t-t0))-(g*max(0,t-t0)**2/2 if k==2 else 0) for k in range(3)),
             rot=lambda t,rr=rr:(rr*t,rr*.7*t,0),scale=lambda t,L=L:(0. if t<t0 else cl(1-(t-t0)/L)))
def imgplane(name,path,sx,sz,emit=1.,rr=.0,back=None):
    """front-facing (-Y) image card with rounded corners"""
    pts=[];r=max(rr,.001)
    for cx,cz,a0 in((sx/2-r,sz/2-r,0),(-sx/2+r,sz/2-r,90),(-sx/2+r,-sz/2+r,180),(sx/2-r,-sz/2+r,270)):
        for k in range(7):
            a=math.radians(a0+k*15);pts.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    m=mesh(name,[(x,0,z) for x,z in pts],[tuple(range(len(pts)))],False);uv=m.uv_layers.new()
    for l in m.loops:
        x,z=pts[l.vertex_index];uv.data[l.index].uv=(x/sx+.5,z/sz+.5)
    mt=bpy.data.materials.new(name);mt.use_nodes=True;nt=mt.node_tree;b=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(path,check_existing=True)
    b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.3
    nt.links.new(im.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit;m.materials.append(mt);return m
