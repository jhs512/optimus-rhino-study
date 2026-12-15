import bpy as b, math,json,shutil
from pathlib import Path
from mathutils import Matrix
p=Path(b.data.filepath).parent
s=b.context.scene
e=b.data.objects['L Elbow']
s.frame_set(1)
pt=e.matrix_world.translation.copy()
parts=[o for o in s.objects if o.type=='MESH' and o.name!='Studio sweep']
moving=set(e.children_recursive)&set(parts)
assert len(parts)==285 and len(moving)==58
rest={o:o.matrix_world.copy() for o in parts}
angles=[];drift=0
for f in range(1,97):
 s.frame_set(f)
 x=e.rotation_euler.x
 angles.append(math.degrees(x))
 rot=Matrix.Translation(pt)@Matrix.Rotation(x,4,'X')@Matrix.Translation(-pt)
 for o in parts:
  ex=rot@rest[o] if o in moving else rest[o]
  drift=max(drift,max(abs(a-bb) for u,v in zip(ex,o.matrix_world) for a,bb in zip(u,v)))
sym=max(abs(a-bb) for a,bb in zip(angles,reversed(angles)))
(p/'timeline.json').write_text(json.dumps(dict(angles=angles,drift=drift,symmetry_deg=sym)))
assert drift<1e-5 and sym<.0001
folder=p/'frames';folder.mkdir(exist_ok=True)
def file(f):return folder/('NB3-%04d.png'%f)
for f in range(10,46):
 s.frame_set(f);s.render.filepath=str(file(f));b.ops.render.render(write_still=True)
for f in range(1,97):
 src=max(10,min(f,97-f,45))
 if f!=src:shutil.copyfile(file(src),file(f))
for f,n in [(1,'Rest'),(48,'Peak'),(96,'Return')]:shutil.copyfile(file(f),p/(n+'.png'))
