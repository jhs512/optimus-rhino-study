import bpy as b, json, math
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
p=Path(b.data.filepath).parent
s=b.context.scene
s.frame_set(1)
e=b.data.objects['L Elbow']
parts={o for o in s.objects if o.type=='MESH' and o.name!='Studio sweep'}
moving=set(e.children_recursive)&parts
def tree(o):return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[a.vertices[:] for a in o.data.polygons],all_triangles=True)
def box(o):
 v=[o.matrix_world@Vector(x) for x in o.bound_box]
 return [(min(a),max(a)) for a in zip(*v)]
boxes={o:box(o) for o in parts-moving}
static={}
result={}
for f in range(10,46):
 s.frame_set(f)
 hits=[]
 for o in moving:
  v=box(o);tr=None
  for other,w in boxes.items():
   if any(a>d or c>b for (a,b),(c,d) in zip(v,w)):continue
   if tr is None:tr=tree(o)
   if other not in static:static[other]=tree(other)
   if tr.overlap(static[other]):hits.append([o.name,other.name])
 result[f]=sorted(hits)
(p/'intersections.json').write_text(json.dumps(result,indent=1))
