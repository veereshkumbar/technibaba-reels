"""Premium layer: call premium(...) once, after a shot is built. Adds the 11 realism settings to everything in the scene.
1 textures 2 roughness map 3 normal map 4 ambient occlusion 5 key light 6 subsurface scattering 7 emission (bloom is in comp.py)
8 planar reflection 9 volumetric light 10 depth of field 11 filmic tone mapping"""
import bpy
from mathutils import Vector
from lib3d import lin,bsdf,obj,bake
def _n(nt,k,**a):
    n=nt.nodes.new(k)
    for q,v in a.items():n.inputs[q.replace('_',' ')].default_value=v
    return n
def _math(nt,op,a,b=None):
    n=nt.nodes.new('ShaderNodeMath');n.operation=op
    for i,x in enumerate((a,b)):
        if x is None:continue
        if isinstance(x,(int,float)):n.inputs[i].default_value=x
        else:nt.links.new(x,n.inputs[i])
    return n.outputs[0]
def _ramp(nt,src,a,b):
    n=nt.nodes.new('ShaderNodeMapRange');n.interpolation_type='SMOOTHSTEP';nt.links.new(src,n.inputs['Value']);n.inputs['From Min'].default_value=a;n.inputs['From Max'].default_value=b;return n.outputs[0]
def _mixc(nt,fac,a,b,mode='MIX'):
    n=nt.nodes.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type=mode
    s={i.identifier:i for i in n.inputs}
    if isinstance(fac,(int,float)):s['Factor_Float'].default_value=fac
    else:nt.links.new(fac,s['Factor_Float'])
    for k,x in(('A_Color',a),('B_Color',b)):
        if isinstance(x,tuple):s[k].default_value=x
        else:nt.links.new(x,s[k])
    return [o for o in n.outputs if o.identifier=='Result_Color'][0]
def _basecol(nt,b):
    i=b.inputs['Base Color'];return i.links[0].from_socket if i.is_linked else tuple(i.default_value)
def surface(m,wear=.16,bump=.10,scale=3.,ao=.8,grime=.10):
    """2 roughness map, 3 normal map, 4 contact shade, for a plain material"""
    nt=m.node_tree;b=bsdf(m);L=nt.links.new;tc=nt.nodes.new('ShaderNodeTexCoord');co=tc.outputs['Object']
    z=_n(nt,'ShaderNodeTexNoise',Scale=scale,Detail=8.,Roughness=.62);L(co,z.inputs['Vector']);v=z.outputs[0]
    r=b.inputs['Roughness']
    if not r.is_linked:
        k=r.default_value;L(_math(nt,'MAXIMUM',_math(nt,'ADD',_math(nt,'MULTIPLY',_math(nt,'SUBTRACT',v,.5),wear*3.2),k),.04),r)
    if not b.inputs['Normal'].is_linked and bump:
        f=_n(nt,'ShaderNodeTexNoise',Scale=scale*14,Detail=4.);L(co,f.inputs['Vector']);bp=_n(nt,'ShaderNodeBump',Strength=bump,Distance=.03);L(_math(nt,'ADD',f.outputs[0],_math(nt,'MULTIPLY',v,1.4)),bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    c=_basecol(nt,b);d=_mixc(nt,_math(nt,'MULTIPLY',_ramp(nt,v,.46,.80),grime),c,(.30,.26,.24,1),'MULTIPLY')
    if ao:
        a=nt.nodes.new('ShaderNodeAmbientOcclusion');a.inputs['Distance'].default_value=.55;a.samples=8;d=_mixc(nt,_math(nt,'MULTIPLY',_math(nt,'SUBTRACT',1.,a.outputs['AO']),ao),d,(.10,.07,.09,1),'MULTIPLY')
    L(d,b.inputs['Base Color'])
def brick(m,s=.42,paint=.55,mortar='#cbbfae',clay=('#a4512f','#7d3a26')):
    """1 textures: old painted brick, paint worn off in patches; bricks and joints have depth"""
    nt=m.node_tree;b=bsdf(m);L=nt.links.new
    for i in('Normal','Roughness'):
        for l in list(b.inputs[i].links):nt.links.remove(l)
    g=nt.nodes.new('ShaderNodeNewGeometry');p=nt.nodes.new('ShaderNodeSeparateXYZ');L(g.outputs['Position'],p.inputs[0]);q=nt.nodes.new('ShaderNodeCombineXYZ');L(_math(nt,'ADD',p.outputs[0],p.outputs[1]),q.inputs[0]);L(p.outputs[2],q.inputs[1])
    t=_n(nt,'ShaderNodeTexBrick',Scale=1/s,Mortar_Size=.035,Mortar_Smooth=.35,Brick_Width=1.05,Row_Height=.40);L(q.outputs[0],t.inputs['Vector'])
    for k,c in(('Color1',clay[0]),('Color2',clay[1]),('Mortar',mortar)):t.inputs[k].default_value=(*lin(c),1)
    n=_n(nt,'ShaderNodeTexNoise',Scale=.9,Detail=9.,Roughness=.68);L(g.outputs['Position'],n.inputs['Vector']);f=_n(nt,'ShaderNodeTexNoise',Scale=26.,Detail=5.);L(g.outputs['Position'],f.inputs['Vector'])
    pt=_ramp(nt,n.outputs[0],paint-.05,paint+.02);old=_basecol(nt,b);L(_mixc(nt,pt,old,t.outputs[0]),b.inputs['Base Color'])
    h=_math(nt,'ADD',_math(nt,'MULTIPLY',_math(nt,'SUBTRACT',1.,t.outputs['Fac']),1.),_math(nt,'MULTIPLY',f.outputs[0],.35));h=_math(nt,'SUBTRACT',h,_math(nt,'MULTIPLY',pt,.25))
    bp=_n(nt,'ShaderNodeBump',Strength=.75,Distance=.045);L(h,bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);L(_math(nt,'ADD',.45,_math(nt,'MULTIPLY',pt,.45)),b.inputs['Roughness'])
def wet(m,amount=.52,scale=.22):
    """2 roughness map on the road: rough stone with smooth puddles"""
    nt=m.node_tree;b=bsdf(m);L=nt.links.new;g=nt.nodes.new('ShaderNodeNewGeometry');n=_n(nt,'ShaderNodeTexNoise',Scale=scale,Detail=5.,Roughness=.55);L(g.outputs['Position'],n.inputs['Vector']);k=_ramp(nt,n.outputs[0],amount-.03,amount+.035)
    s=_n(nt,'ShaderNodeTexVoronoi',Scale=7.);L(g.outputs['Position'],s.inputs['Vector']);f=_n(nt,'ShaderNodeTexNoise',Scale=18.,Detail=6.);L(g.outputs['Position'],f.inputs['Vector'])
    c=_basecol(nt,b);c=_mixc(nt,_ramp(nt,f.outputs[0],.35,.7),c,(.42,.38,.36,1),'MULTIPLY');L(_mixc(nt,k,c,(.045,.040,.042,1)),b.inputs['Base Color'])
    for i in('Normal','Roughness'):
        for l in list(b.inputs[i].links):nt.links.remove(l)
    L(_math(nt,'SUBTRACT',.86,_math(nt,'MULTIPLY',k,.83)),b.inputs['Roughness']);bp=_n(nt,'ShaderNodeBump',Distance=.05);L(_math(nt,'MULTIPLY',_math(nt,'SUBTRACT',1.,k),.7),bp.inputs['Strength']);L(_math(nt,'ADD',s.outputs[0],f.outputs[0]),bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
def soft(m,w=.35,rad=(1.,.35,.2),sc=.12):
    """6 light passes through skin, cloth, wax, glue"""
    b=bsdf(m);b.inputs['Subsurface Weight'].default_value=w;b.inputs['Subsurface Radius'].default_value=rad;b.inputs['Subsurface Scale'].default_value=sc
def premium(focus,key=None,bricks=(),road=None,softs={},skip=(),fill=.35,amb=.5,fog=.004,fogbox=((0,1,6),(44,40,16)),fogcol='#ffe2b8',mirror=None,fstop=.2,expo=.55,look='AgX - Punchy',clean=()):
    """focus(t): point kept sharp. key=(from,to,energy,colour,angle) replaces the sun. fill, amb: old lamps and sky are turned down to this."""
    s=bpy.context.scene;e=s.eevee
    for m in bpy.data.materials:
        if not m.node_tree or not m.node_tree.nodes.get('Principled BSDF') or m.name in skip:continue
        b=bsdf(m)
        if b.inputs['Emission Strength'].default_value>.6 or b.inputs['Alpha'].default_value<1:continue
        img=any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes)
        if m.name in bricks:brick(m)
        elif m.name==road:wet(m)
        elif not img:surface(m,grime=0. if m.name.startswith(tuple(clean)) else .10) if clean else surface(m)
        elif 'skin' in m.name.lower() or 'batter' in m.name.lower():soft(m,.12,sc=.05)
        for k,v in softs.items():
            if m.name.startswith(k):soft(m,**v)
    for o in list(bpy.data.objects):                                   # 5 one strong key, everything else steps back
        if o.type=='LIGHT':
            if o.data.type=='SUN' and key:bpy.data.objects.remove(o)
            elif o.data.type=='AREA' and not o.data.animation_data:o.data.energy*=fill
    if key:
        l=bpy.data.lights.new('key','SUN');l.energy=key[2];l.color=lin(key[3]);l.angle=key[4];o=obj('key',l);o.rotation_euler=(Vector(key[1])-Vector(key[0])).to_track_quat('-Z','Y').to_euler()
    bg=s.world.node_tree.nodes['Background'];bg.inputs[1].default_value*=amb
    e.use_fast_gi=True;e.fast_gi_method='GLOBAL_ILLUMINATION';e.fast_gi_ray_count=3;e.fast_gi_step_count=10;e.fast_gi_distance=0
    e.ray_tracing_options.resolution_scale='1';e.shadow_ray_count=2;e.shadow_step_count=8
    if mirror:                                                          # 8 a real mirror pass for one flat surface
        p=bpy.data.lightprobes.new('mir','PLANE');o=obj('mir',p);o.location=mirror[0];o.scale=(mirror[1],mirror[2],1);p.influence_distance=.3
    if fog:                                                             # 9 haze that catches the light
        bpy.ops.mesh.primitive_cube_add(size=1,location=fogbox[0]);c=bpy.context.object;c.name='haze';c.scale=fogbox[1];m=bpy.data.materials.new('haze');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();v=nt.nodes.new('ShaderNodeVolumePrincipled');v.inputs['Density'].default_value=fog;v.inputs['Anisotropy'].default_value=.45;v.inputs['Color'].default_value=(*lin(fogcol),1);x=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(v.outputs[0],x.inputs['Volume']);c.data.materials.append(m)
        e.use_volumetric_shadows=True;e.volumetric_tile_size='4';e.volumetric_samples=96;e.volumetric_shadow_samples=16;e.volumetric_end=60
    cam=s.camera;cd=cam.data;cd.dof.use_dof=True;cd.dof.aperture_fstop=fstop;cd.dof.aperture_blades=7     # 10
    fo=obj('focus');fo.empty_display_size=.1
    from lib3d import anim
    anim(fo,loc=lambda t:tuple(focus(t)));cd.dof.focus_object=fo
    s.view_settings.view_transform='AgX'                                # 11
    try:s.view_settings.look=look
    except Exception as x:print('look',x)
    s.view_settings.exposure=expo
