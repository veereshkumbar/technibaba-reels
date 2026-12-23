import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d,numpy as np
D=34.0;L=json.load(open(HERE+'/light.json'));HITS=[.8,3.9,4.6,12.05,15.85,22.9,25.05,27.05,29.75]
s=reset('desk');C.f0=0;C.f1=1019;s.frame_start=0;s.frame_end=1019;s.view_settings.exposure=.0;s.render.motion_blur_shutter=.35
world('#0a0b1c',.55)
# ---- hand
z=np.load(HERE+'/hand.npz');me=bpy.data.meshes.new('hand');me.vertices.add(len(z['v']));me.vertices.foreach_set('co',z['v'].ravel());nf=len(z['f']);me.loops.add(nf*3);me.loops.foreach_set('vertex_index',z['f'].ravel());me.polygons.add(nf);me.polygons.foreach_set('loop_start',np.arange(nf)*3);me.update();me.validate()
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
for k in('nail','red'):a=me.attributes.new(k,'FLOAT','POINT');a.data.foreach_set('value',z[k])
sk=mat('skin','#c08360',.6,sss=.16);nt=sk.node_tree;b=bsdf(sk);b.inputs['Subsurface Radius'].default_value=(1.,.35,.18);b.inputs['Subsurface Scale'].default_value=.12
def N(t,**k):
    n=nt.nodes.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
def mixc(fac,A,B):
    m=N('ShaderNodeMix',data_type='RGBA');nt.links.new(fac,m.inputs['Factor']) if not isinstance(fac,float) else setattr(m.inputs['Factor'],'default_value',fac)
    for nme,vv in(('A',A),('B',B)):
        i=[q for q in m.inputs if q.name==nme and q.type=='RGBA'][0]
        if isinstance(vv,str):i.default_value=(*lin(vv),1)
        else:nt.links.new(vv,i)
    return [q for q in m.outputs if q.type=='RGBA'][0]
at=lambda k:(lambda n:n.outputs['Fac'])(N('ShaderNodeAttribute',attribute_name=k))
no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=5
c=mixc(no.outputs[0],'#b87650','#d09a74');c=mixc(at('red'),c,'#cf7d62');c=mixc(at('nail'),c,'#eab9a4');nt.links.new(c,b.inputs['Base Color'])
rg=N('ShaderNodeMapRange');nt.links.new(at('nail'),rg.inputs[0]);rg.inputs[3].default_value=.62;rg.inputs[4].default_value=.33;nt.links.new(rg.outputs[0],b.inputs['Roughness'])
vo=N('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=26;n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=38;bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.08;bp.inputs['Distance'].default_value=.02;ad=N('ShaderNodeMath');nt.links.new(vo.outputs[0],ad.inputs[0]);nt.links.new(n2.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
me.materials.append(sk);rig=obj('rig');obj('hand',me,rig)
# sleeve
R=random.Random(3);sl=mat('sleeve',NAVY,.9);pr=[];
for k in range(26):
    zz=-4.35-k*.13;pr.append((1.12+.035*k+.07*math.sin(k*1.5)+(.10 if k<3 else 0),zz))
v=[];fc=[];m=48
for r0,zz in [(.98,-4.45)]+pr:
    for q in range(m):
        a=6.2832*q/m;rr=r0*(1+.025*math.sin(3*a+zz*3));v.append((-.58+rr*math.cos(a),1.13+(zz+3.4)*-.088+rr*.84*math.sin(a),zz))
for k in range(26):
    for q in range(m):fc.append((k*m+q,k*m+(q+1)%m,(k+1)*m+(q+1)%m,(k+1)*m+q))
obj('sleeve',mesh('sleeve',v,fc),rig,sl)
# ---- phone
body=rbox('ph',2.62,.26,5.4,.07,4,.42);obj('body',body,rig,mat('frame','#23222e',.28,.75,coat=.3))
pm=imgplane('screen',HERE+'/scr0.png',2.48,5.26,1.12,.37);nt2=pm.materials[0].node_tree;im=[n for n in nt2.nodes if n.type=='TEX_IMAGE'][0]
mv=bpy.data.images.load(HERE+'/screen.mp4');mv.source='MOVIE';im.image=mv;im.image_user.frame_duration=1020;im.image_user.frame_start=0;im.image_user.frame_offset=0;im.image_user.use_auto_refresh=True;im.extension='EXTEND'
sb=bsdf(pm.materials[0]);sb.inputs['Roughness'].default_value=.08;sb.inputs['Specular IOR Level'].default_value=.25
o=obj('screen',pm,rig);o.location=(0,-.138,0)
sh=lambda t:sum(.05*math.exp(-9*(t-h))*(t>h) for h in HITS)
anim(rig,loc=lambda t:(.05*math.sin(t*.9)+.03*math.sin(t*2.3+1)+sh(t)*math.sin(t*66),.06*math.sin(t*.7),.06*math.sin(t*1.1+2)+.025*math.sin(t*2.9)+sh(t)*math.cos(t*58)+.10),rot=lambda t:(-.05+.012*math.sin(t*1.3),.018*math.sin(t*.8+1)-.015,.05*math.sin(t*.6)+.012*math.sin(t*2.1)))
# ---- laptop
al=mat('alu','#a9acb6',.34,.9);bl=mat('black','#08080c',.25,coat=.5);DZ=-5.0;LY=11.2;W=10.2;H=6.7;lap=obj('lap');lap.location=(-.2,LY,DZ+.02)
bs=rbox('base',W,7.6,.34,.12,3);b0=obj('base',bs,lap,al);b0.location=(0,-3.9,.17);kb=obj('kb',rbox('kbw',W*.84,3.1,.03,.01,2),lap,bl);kb.location=(0,-2.7,.345)
km=rbox('key',.56,.5,.05,.05,2);km.materials.append(mat('key','#15151d',.5));kg=mat('keyg','#8fd8ff',.5,emit=.35)
for r in range(5):
    for q in range(14):
        k=obj('k',km,lap);k.location=(-4.3+q*.66,-1.45-r*.6,.385)
tp=obj('tp',rbox('tpw',3.9,2.3,.02,.01,2),lap,mat('tpm','#9a9da8',.3,.8));tp.location=(0,-5.9,.345)
lid=obj('lid');lid.parent=lap;lid.location=(0,0,.3);lid.rotation_euler=(-.22,0,0)
o=obj('lidb',rbox('lidb',W,.16,H,.06,3,.35),lid,al);o.location=(0,.1,H/2);o=obj('lidk',rbox('lidk',W-.12,.02,H-.12,.008,2,.3),lid,bl);o.location=(0,.0,H/2)
cm=imgplane('code',HERE+'/code.png',W-.5,H-.55,1.0,.12);o=obj('code',cm,lid);o.location=(0,-.03,H/2+.02);n3=cm.materials[0].node_tree;t3=[n for n in n3.nodes if n.type=='TEX_IMAGE'][0];mp=n3.nodes.new('ShaderNodeMapping');uv=n3.nodes.new('ShaderNodeTexCoord');n3.links.new(uv.outputs['UV'],mp.inputs[0]);n3.links.new(mp.outputs[0],t3.inputs[0]);mp.inputs['Scale'].default_value=(1,1/4,1);mp.name='mp'
bake(n3,'nodes["mp"].inputs[1].default_value',lambda t:(0,.75-.75*(math.floor(t*1.5)+eio((t*1.5%1)*3))/51.,0),3)
# ---- desk and room
wd=mat('wood','#5b3420',.42,coat=.15);nt=wd.node_tree;b=bsdf(wd);tc=N('ShaderNodeTexCoord');mpp=N('ShaderNodeMapping');mpp.inputs['Scale'].default_value=(.25,3.2,1);nz=N('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.6;nz.inputs['Detail'].default_value=8;nt.links.new(tc.outputs['Object'],mpp.inputs[0]);nt.links.new(mpp.outputs[0],nz.inputs['Vector']);nt.links.new(mixc(nz.outputs[0],'#3a1f12','#7d4a2c'),b.inputs['Base Color'])
o=obj('desk',rbox('desk',40,14,.5,.1,2),None,wd);o.location=(0,10,DZ-.25)
o=obj('wall',mesh('wall',[(-40,17,-12),(40,17,-12),(40,17,26),(-40,17,26)],[(0,1,2,3)],False),None,mat('wallm','#3b3a66',.9))
# chai glass on the desk
fl=lambda a,z:(-.028*(1+math.cos(a*12))*(1 if .35<z<2.75 else 0));pf=[(0,0),(.88,0),(.98,.3)]+[(.98+.40*k/8,.36+2.35*k/8) for k in range(9)]+[(1.46,3.35),(1.38,3.35)]
g=mat('gl','#eafff8',.05,coat=.6,alpha=.16);ch=obj('chai');ch.location=(3.75,5.0,DZ);ch.scale=(.72,)*3;obj('g',lathe('g',pf,96,fl),ch,g);obj('t',lathe('t',[(0,.2)]+[(.90+.36*k/8,.3+2.3*k/8) for k in range(9)]+[(0,2.62)],48),ch,mat('tea','#b9520f',.25,coat=.4,emit=.12))
# fairy lights -> bokeh
sp=lathe('b',[(math.sin(math.pi*k/8),-math.cos(math.pi*k/8)) for k in range(9)],14);wm=[mat('f1','#ffb35c',.5,emit=22),mat('f2',MINT,.5,emit=10)]
for k in range(26):
    x=-13+k*1.05;o=obj('fl',sp);o.scale=(.13,)*3;o.location=(x,16.2,7.4+1.3*math.cos(x*.55)+R.uniform(-.2,.2));o.data=sp
    if not sp.materials:sp.materials.append(wm[0])
    o.material_slots[0].link='OBJECT';o.material_slots[0].material=wm[1 if k%4==2 else 0]
# plant
lf=mat('leaf','#2f8f5b',.5);pt=obj('pot',lathe('pot',[(0,0),(1.0,0),(1.3,2.0),(1.15,2.0),(1.1,1.8),(0,1.8)],40),None,mat('potm','#e8623a',.6));pt.location=(-6.6,13.0,DZ)
for k in range(13):
    a=k*2.4;ln=R.uniform(3,5);v=[];
    for q in range(9):
        u=q/8;w=.55*math.sin(math.pi*min(1,u*1.02+.02))**.8;r=ln*.62*u;zz=1.8+ln*(u-.55*u*u*1.1);v+=[(r*math.cos(a)-w*math.sin(a),r*math.sin(a)+w*math.cos(a),zz),(r*math.cos(a)+w*math.sin(a),r*math.sin(a)-w*math.cos(a),zz)]
    o=obj('leaf',mesh('leaf',v,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(8)]),None,lf);o.location=pt.location
# ---- light
area((-5,-6,4),(0,0,-1.5),620,4,'#ffdcb8');area((6.5,1.5,1.5),(0,.3,-1.5),430,3,'#7fe9c8');area((-9,10,7),(0,16,3),900,4,'#6a4dff');area((8,11,8),(3,10,-5),900,3,'#ffae66');area((0,9,.5),(0,0,-3.5),240,5,'#a9c4ff')
pl=bpy.data.lights.new('scr','AREA');pl.shape='RECTANGLE';pl.size=2.2;pl.size_y=4.4;po=obj('scr',pl,rig);po.location=(0,-1.1,0);po.rotation_euler=(-math.pi/2,0,0)
i=lambda t:min(1019,max(0,int(round(t*30))));bake(pl,'color',lambda t:tuple(L[i(t)][:3]),3);bake(pl,'energy',lambda t:75*L[i(t)][3],1)
def zoom(t):
    k=.0
    for a,b,g in((0,.7,-.9),(9.6,11,.75),(12.6,13.4,.95),(15.3,16,-1.0),(20,21.4,.5),(22.8,23.2,-.6),(28.2,29.4,.55)):k+=g*eio(seg(t,a,b))
    return k
camera(lambda t:(.35*math.sin(t*.35)+.02*math.sin(t*3.1),-11.6+.5*zoom(t)*1.6+.0,1.9+.12*math.sin(t*.5)),lambda t:(.06*math.sin(t*.4),0,.56),lambda t:53,focus=lambda t:(0,-.2,0),fstop=1.1)
av=sys.argv[sys.argv.index('--')+1:];r=s.render
if av[0]=='still':
    r.resolution_percentage=int(av[2]);r.image_settings.media_type='IMAGE';r.image_settings.file_format='JPEG';r.image_settings.quality=93
    for f in av[1].split(','):s.frame_set(int(f));r.filepath=f'{HERE}/st/desk_{int(f):04d}.jpg';bpy.ops.render.render(write_still=True)
elif av[0]=='check':
    for f in(0,500,1019):s.frame_set(f)
    print('OK desk',len(bpy.data.objects))
else:
    a,b=int(av[1]),int(av[2]);s.frame_start=a;s.frame_end=b;r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG';r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.gopsize=15;r.ffmpeg.audio_codec='NONE';r.use_file_extension=False;r.filepath=f'{HERE}/out/desk_{a:04d}.mp4';bpy.ops.render.render(animation=True);open(f'{HERE}/out/desk_{a:04d}.done','w').write('1')
