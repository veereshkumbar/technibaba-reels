import bpy,json,math,os
from mathutils import Matrix
R='/home/claude/cricket-last-over/Assets/Resources/Characters/'
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.wm.fbx_import(filepath=R+'Cricketer.fbx')
PAL=json.load(open(R+'clips.json'))['palette']
lin=lambda h:tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in [int(h[i:i+2],16)/255 for i in(1,3,5)])
def kit(shirt,trim,tr,helmet):
    k=dict(White='#ffffff',Skin='#f5ece4',ShirtPanel='#fff8ea',Shirt=shirt,ShirtTrim=trim,Trousers=tr,Shoes='#f0f0f0',Hair='#24201c',Helmet=helmet,Grille='#bfc2c7',Pads='#f2f2ed',Gloves='#f2f2ed',KeeperGloves='#ffc21f',Cap=shirt,BatWood='#e6c98f',BatGrip='#1e1e1e',BatSticker=trim,Sole='#e0e3e6',Lining='#1a1a1d',Eyes='#ffffff');return k
KIT={'Batter':kit('#ff8a12','#3b1c8c','#26155c','#26155c'),'Bowler':kit('#1f6fe0','#ffd21f','#122a66','#122a66'),'FielderB':kit('#1f6fe0','#ffd21f','#122a66','#122a66'),'FielderC':kit('#1f6fe0','#ffd21f','#122a66','#122a66'),'Keeper':kit('#1f6fe0','#ffd21f','#122a66','#122a66'),'Umpire':kit('#e5383b','#ffffff','#15151f','#15151f')}
ACT=['Bat_Stance_Loop','Bat_Wait_Loop','Field_Ready_Loop','Celebrate_Loop','Clap_Loop','Idle_Glance','Keep_Crouch_Loop','Bat_Celebrate_Loop','Umpire_Six','Bat_Loft','Bat_Dismissed','Bowl_Delivery','Celebrate_C_Loop','Dejected']
def im(n,nc=False):
    if not os.path.exists(R+n):return None
    i=bpy.data.images.load(R+n,check_existing=True)
    from PIL import Image as P
    q=P.open(R+n);z=1024 if nc else 1024;q=P.merge(q.mode,[c.resize((min(z,q.width),min(z,q.height)),P.LANCZOS) for c in q.split()]);f='/tmp/tx_'+n.replace('.png','.png' if nc else '.jpg')
    if nc:q.save(f)
    else:q.convert('RGB').save(f,quality=88)
    bpy.data.images.remove(i);i=bpy.data.images.load(f,check_existing=True);i.colorspace_settings.name='Non-Color' if nc else 'sRGB';i.alpha_mode='CHANNEL_PACKED' if nc else 'STRAIGHT'
    if not i.packed_file:i.pack()
    return i
def material(role,person,K):
    r=role.lower();m=bpy.data.materials.new(('P_' if person else 'G_')+role);m.use_nodes=True;nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes['Principled BSDF']
    t=N('ShaderNodeTexImage');t.image=im(f'skin_{r}.png' if person else 'gear.png');k=N('ShaderNodeTexImage');g=im((f'mask_{r}.png' if person else f'gear_mask_{r}.png'),True);k.image=g
    a=N('ShaderNodeVertexColor');a.layer_name='slot'
    def ma(o,x,y):n=N('ShaderNodeMath');n.operation=o;[L(v,n.inputs[i]) if not isinstance(v,(int,float)) else setattr(n.inputs[i],'default_value',v) for i,v in enumerate((x,y))];return n.outputs[0]
    def vm(o,x,y=None,s=None):
        n=N('ShaderNodeVectorMath');n.operation=o
        for i,v in enumerate((x,y)):
            if v is None:continue
            if isinstance(v,tuple):n.inputs[i].default_value=v
            else:L(v,n.inputs[i])
        if s is not None:L(s,n.inputs['Scale'])
        return n.outputs[0]
    if g:
        sp=N('ShaderNodeSeparateColor');L(k.outputs[0],sp.inputs[0]);q=(sp.outputs[0],sp.outputs[1],sp.outputs[2],k.outputs[1]);s=ma('ADD',ma('ADD',q[0],q[1]),ma('ADD',q[2],q[3]));inv=ma('SUBTRACT',1,ma('MINIMUM',s,1.))
        tot=vm('SCALE',a.outputs[0],None,inv)
        for v,c in zip(q,('Shirt','ShirtTrim','ShirtPanel','Trousers')):tot=vm('ADD',tot,vm('SCALE',lin(K[c]),None,v))
    else:tot=a.outputs[0]
    L(vm('MULTIPLY',t.outputs[0],tot),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62 if person else .4;return m
arm=bpy.data.objects['Armature'];arm.animation_data_clear()
for o in list(bpy.data.objects):
    if o.type!='MESH':continue
    if o.name not in KIT:bpy.data.objects.remove(o);continue
    me=o.data;uv=me.uv_layers[1].data;K=KIT[o.name];ca=me.color_attributes.new('slot','FLOAT_COLOR','CORNER');cols=[(*lin(K.get(p,'#ffffff')),1) for p in PAL]
    ca.data.foreach_set('color',[c for l in range(len(uv)) for c in cols[min(len(cols)-1,int(uv[l].uv.x+.5))]])
    n=len(me.materials);me.materials.clear();me.materials.append(material(o.name,True,K))
    if n>1:me.materials.append(material(o.name,False,K))
for a in list(bpy.data.actions):
    n=a.name.split('|')[-1]
    if n in ACT and a.name.startswith('Armature|') and 'Bip01' not in a.name:a.name=n;a.use_fake_user=True;print(n,[round(x) for x in a.frame_range])
    else:bpy.data.actions.remove(a)
for i in list(bpy.data.images):
    if i.users==0:bpy.data.images.remove(i)
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/ep1/cric.blend',compress=True)
print(os.path.getsize('/home/claude/ep1/cric.blend')/1e6)
