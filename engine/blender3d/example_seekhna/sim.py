import sys;sys.path.insert(0,'.')
from kit import *;from carpath import *;import numpy as np
s=reset('sim');F=120;s.render.fps=F;A0_,A1_=-1.6,3.2;n=int((A1_-A0_)*F);s.frame_start=1;s.frame_end=n
bpy.ops.rigidbody.world_add();rw=s.rigidbody_world;rw.substeps_per_frame=6;rw.solver_iterations=20;rw.point_cache.frame_start=1;rw.point_cache.frame_end=n+2;s.gravity=(0,0,-9.81)
def add(o,typ,shape,m=1,fr=.6,re=.15):
    bpy.context.view_layer.objects.active=o
    for q in bpy.context.selected_objects:q.select_set(False)
    o.select_set(True);bpy.ops.rigidbody.object_add(type=typ);r=o.rigid_body;r.collision_shape=shape;r.mass=m;r.friction=fr;r.restitution=re;r.use_margin=True;r.collision_margin=.01;return r
fl=obj('fl',rbox('fl',30,60,1,.01,1));fl.location=(0,18+30,-2.5);add(fl,'PASSIVE','BOX',fr=.8)
c=obj('car',rbox('car',2.15,4.3,1.5,.1,1));c.rotation_mode='QUATERNION';r=add(c,'PASSIVE','BOX',fr=.3,re=.3);r.kinematic=True
for f in range(1,n+1):
    M=carM(A0_+(f-1)/F);M=M@Matrix.Translation((0,0,.35));c.location=M.to_translation();c.rotation_quaternion=M.to_quaternion();c.keyframe_insert('location',frame=f);c.keyframe_insert('rotation_quaternion',frame=f)
R=random.Random(6);B=[]
cm=rbox('cr',.94,.94,.94,.01,1);om=sph('or',.2,8)
for i in range(5):
    for j in range(2):
        for k in range(4 if (i+j)%3 else 5):
            o=obj('cr',cm);o.location=((i-2)*1.0+R.uniform(-.03,.03),34+j*1.0,-2+.48+k*.955);o.rotation_euler=(0,0,R.uniform(-.05,.05));add(o,'ACTIVE','BOX',4,.6,.1);B.append(o)
for k in range(150):
    o=obj('or',om);i=R.randrange(5);o.location=((i-2)+R.uniform(-.28,.28),34+R.randrange(2)+R.uniform(-.28,.28),3.3+R.uniform(0,2.2));add(o,'ACTIVE','SPHERE',.6,.5,.5);B.append(o)
out=np.zeros((n,len(B),7),np.float32);dg=bpy.context.evaluated_depsgraph_get()
for f in range(1,n+1):
    s.frame_set(f)
    for i,o in enumerate(B):M=o.evaluated_get(dg).matrix_world;q=M.to_quaternion();out[f-1,i]=(*M.to_translation(),*q)
nc=sum(o.name.startswith('cr') for o in B);np.savez_compressed('sim.npz',d=out,a0=A0_,fps=F,nc=nc);print(out.shape,nc,out[0,0],out[-1,0],out[-1,-1],abs(out[-1,:,:3]-out[0,:,:3]).max(0))
