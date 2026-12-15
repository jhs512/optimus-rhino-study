import bpy as b, math, csv, json, sys, os, time
from pathlib import Path
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
here=Path(__file__).resolve().parent
src=here.parent/'optimus-nb3-animation-export'
m=json.loads((src/'mapping.json').read_text())
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
b.ops.import_scene.gltf(filepath=str(src/'NB3.glb'),merge_vertices=False)
O=b.data.objects
parts=[O[p['node']] for p in m['parts']]
e=O['L Elbow']
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.get_devices()
for dev in prefs.devices:dev.use=dev.type=='OPTIX'
s.render.engine='CYCLES'
s.cycles.device='GPU'
from bpy_extras.object_utils import world_to_camera_view
args=sys.argv[sys.argv.index('--')+1:]
peak=float(args[0])
s.frame_start=1;s.frame_end=96;s.render.fps=24
e.rotation_mode='XYZ'
for frame,angle in [(1,0),(10,0),(45,-peak),(52,-peak),(87,0),(96,0)]:
 e.rotation_euler.x=math.radians(angle)
 e.keyframe_insert(data_path='rotation_euler',index=0,frame=frame)
s.frame_set(1)
s.render.resolution_x=960;s.render.resolution_y=1200;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.render.use_persistent_data=True
s.cycles.samples=18;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.cycles.use_adaptive_sampling=True
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
w=b.data.worlds.new('Soft fill');s.world=w;w.use_nodes=True
w.node_tree.nodes.get('Background').inputs[0].default_value=(.38,.46,.62,1)
w.node_tree.nodes.get('Background').inputs[1].default_value=.35
def aim(o,t):
 o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,p,t,watts,size,height,col):
 l=b.data.lights.new(n,'AREA');l.energy=watts;l.shape='RECTANGLE';l.size=size;l.size_y=height;l.color=col
 o=b.data.objects.new(n,l);s.collection.objects.link(o);o.location=p;aim(o,t)
light('Key softbox',(-2,-2.4,3.1),(0,0,1),210,1.6,2.5,(1,.93,.84))
light('Vertical strip',(2.4,-.7,1.8),(0,0,1),100,.55,2.4,(.78,.9,1))
light('Edge',(-1.4,.4,2.65),(0,0,1.15),260,1,1.8,(.64,.83,1))
light('Overhead',(0,0,3.8),(0,0,0),85,2,1,(1,1,1))
for mat in b.data.materials:
 bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 if '10151C' in mat.name:bs.inputs['Roughness'].default_value=.21
 if '80868D' in mat.name:bs.inputs['Metallic'].default_value=.6
 if '44E8FF' in mat.name:bs.inputs['Emission Strength'].default_value=2.7
az=math.radians(62)
back=Vector((-math.sin(az),math.cos(az),0));right=Vector((math.cos(az),math.sin(az),0))
profile=[(-8,0),(1.4,0)]+[(1.4+math.sin(i*math.pi/48),1-math.cos(i*math.pi/48)) for i in range(1,25)]+[(2.4,7)]
mesh=b.data.meshes.new('Infinity sweep')
mesh.from_pydata([right*x+back*y+Vector((0,0,z)) for y,z in profile for x in (-9,9)],[],[(i,i+1,i+3,i+2) for i in range(0,2*len(profile)-2,2)])
floor=O.new('Studio sweep',mesh);s.collection.objects.link(floor)
for poly in mesh.polygons:poly.use_smooth=True
mat=b.data.materials.new('Slate');mat.diffuse_color=(.115,.16,.22,1);mat.use_nodes=True
mat.node_tree.nodes.get('Principled BSDF').inputs[0].default_value=mat.diffuse_color
mesh.materials.append(mat)
cam=b.data.cameras.new('Product 82mm');cam.lens=82;cam.clip_start=.04
s.camera=O.new('Studio camera',cam);s.collection.objects.link(s.camera)
target=Vector((0,0,.88))+right*(-.024)
s.camera.location=target-back*4.96+Vector((0,0,.32));aim(s.camera,target)
b.context.view_layer.update()
def label(n,body,x,y,size):
 font=b.data.curves.new(n,'FONT');font.body=body;font.size=size;font.space_character=1.15
 ob=O.new(n,font);s.collection.objects.link(ob);ob.parent=s.camera;ob.location=(x,y,-1)
 a=b.data.materials.new(n);a.use_nodes=True;nodes=a.node_tree.nodes;em=nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.008,.019,.04,1)
 a.node_tree.links.new(em.outputs[0],nodes.get('Material Output').inputs['Surface']);font.materials.append(a)
 ob.visible_shadow=False;ob.visible_glossy=False;ob.visible_diffuse=False
label('Study title','NB3   /   MOTION STUDY',-.159,.193,.009)
label('Study note','PROTOTYPE     01     /     LEFT ELBOW',-.159,.180,.006)
for f,n in [(1,'Rest'),(45,'Peak'),(96,'Return')]:s.timeline_markers.new(n,frame=f)
for screen in b.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='MATERIAL'
import numpy as np
rest={o:o.matrix_world.copy() for o in parts}
moving=set(e.children_recursive)&set(parts)
assert len(moving)==58
err=0;limits=[]
for o,p in zip(parts,m['parts']):
 assert o.parent.name==p['joint'] and o.active_material.name==p['material'] and len(o.data.polygons)==p['triangles']
 assert not o.modifiers and not o.data.shape_keys
 a=np.empty(len(o.data.vertices)*3,dtype=np.float32);o.data.vertices.foreach_get('co',a)
 v=a.reshape(-1,3)@np.array(rest[o].to_3x3()).T+np.array(rest[o].translation)
 bounds=np.r_[v.min(0),v.max(0)]*1000
 limits.append(bounds);err=max(err,float(max(abs(bounds-p['bounds']))))
assert err<.05
jerr=0
for r in csv.DictReader((src/'pivots.csv').open()):
 obj=O[r['joint']];p=Vector(float(r[k+'_mm']) for k in 'xyz')/1000
 axis=Vector(float(r['axis_'+k]) for k in 'xyz')
 x,y,z=obj['axis'];jerr=max(jerr,(p-obj.matrix_world.translation).length*1000,(axis-Vector((x,-z,y))).length)
assert jerr<.001
def tree(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons],all_triangles=True)
fixed={o:tree(o) for o in parts if o not in moving}
res=dict(bounds_error_mm=err,pivot_error=jerr,height_mm=max(a[5] for a in limits)-min(a[2] for a in limits),frames={},moving=len(moving))
pt=e.matrix_world.translation.copy()
for f in [1,19,28,37,48,60,70,80,96]:
 s.frame_set(f)
 rot=Matrix.Translation(pt)@Matrix.Rotation(e.rotation_euler.x,4,'X')@Matrix.Translation(-pt)
 drift=0;screen=[];hits=[]
 for o in parts:
  expected=rot@rest[o] if o in moving else rest[o]
  drift=max(drift,float(abs(np.array(o.matrix_world)-np.array(expected)).max()))
  screen.extend(world_to_camera_view(s,s.camera,o.matrix_world@Vector(v))[:] for v in o.bound_box)
  if o in moving:
   tr=tree(o)
   for a,t in fixed.items():
    if tr.overlap(t):hits.append([o.name,a.name])
 xy=np.array(screen)[:,:2];assert drift<1e-5
 res['frames'][f]=dict(angle=math.degrees(e.rotation_euler.x),wrist=list(O['L Wrist'].matrix_world.translation),margin=float(min(xy.min(),1-xy.max())),drift=drift,hits=sorted(hits))
(here/'checks.json').write_text(json.dumps(res,indent=2,default=float))
s.frame_set(1)
s.render.filepath='//frames/NB3-'
b.ops.wm.save_as_mainfile(filepath=str(here/'NB3-Elbow.blend'))
s.render.resolution_percentage=100
for f in [48,1]:
 s.frame_set(f);s.render.filepath=str(here/('test-%02d.png'%f));b.ops.render.render(write_still=True)

