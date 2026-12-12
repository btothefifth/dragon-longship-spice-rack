"""Validate the saved edition against its STL files and the original's shared parts."""
import hashlib
from collections import Counter
from pathlib import Path

import bpy
import numpy as np
import trimesh

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Shenron'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def shared_parts(project):
    bpy.ops.wm.open_mainfile(filepath=str(project))
    s=bpy.context.scene
    objects={}
    for g in bpy.data.collections:
        if '•' in g.name[:8] or ' / ' not in g.name or g.name[:2] in ('05','06','07','08'):continue
        for ob in g.objects:
            m=ob.data
            v=np.empty(3*len(m.vertices),dtype=np.float32)
            m.vertices.foreach_get('co',v)
            t=np.empty(len(m.loops),dtype=np.int32)
            m.loops.foreach_get('vertex_index',t)
            objects[ob.name]=(digest(v),digest(t),tuple(ob.matrix_world[row][:] for row in range(4)),ob.active_material.name)
    return objects

a=shared_parts(ROOT/'Longship'/'Longship.blend')
b=shared_parts(OUT/'Shenron.blend')
assert a.keys()==b.keys() and len(a)>300
shields={o.name for o in bpy.data.collections['04   /   Shields'].objects}
swatches={'Ruby':('Tangerine','ff7109',8), 'Lilac':('Royal violet','8345bc',6),
          'Plum':('Aubergine rim','482156',6)}
painted=Counter()
for name,old in a.items():
    assert old[:-1]==b[name][:-1],name
    if name in shields and old[-1] in swatches:
        paint,_,_=swatches[old[-1]]
        assert b[name][-1]=='Shenron • '+paint,name
        painted[paint]+=1
    else:
        assert old==b[name],name
print('Matching geometry and transforms outside the figurehead:',len(a))
for label,hex_color,count in swatches.values():
    assert painted[label]==count
    c=np.array(bpy.data.materials['Shenron • '+label].diffuse_color[:3])
    srgb=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
    assert bytes(np.rint(srgb*255).astype('uint8')).hex()==hex_color
    print(label,hex_color,count)
eyes=[ob for ob in bpy.data.objects if ob.name.startswith('Eye • red lens')]
assert len(eyes)==2 and all(o.active_material.name=='Shenron • rubyeye' for o in eyes)
scene=bpy.context.scene
assert len(scene.view_layers)==9 and scene.view_layers[0].use
assert bpy.context.view_layer.name.startswith('01')
assert abs(scene.unit_settings.scale_length-.001)<1e-8
assert len([g for g in bpy.data.collections if 'Shenron' in g.name])==4
assert not any('Wyrm' in g.name for g in bpy.data.collections)
for layer in scene.view_layers:
    shown=[o.name for o in layer.objects if o.type=='MESH' and not o.hide_get(view_layer=layer)]
    print(layer.name,len(shown))
    assert shown
    if layer.name.startswith(('01','02','03')):
        assert 'Long whisker • R' in shown and 'Antler • beam • L' in shown
files=sorted((OUT/'Print').rglob('*.stl'))
assert len(files)==10
for path in files:
    ob=bpy.data.objects[path.stem]
    assert tuple(ob.location)==(0,0,0)
    v=np.empty(len(ob.data.vertices)*3,dtype=np.float32)
    ob.data.vertices.foreach_get('co',v)
    t=np.empty(len(ob.data.loops),dtype=np.int32)
    ob.data.loops.foreach_get('vertex_index',t)
    mesh=trimesh.load_mesh(path,process=False)
    assert np.array_equal(v.reshape(-1,3)[t].reshape(-1,3,3),mesh.triangles)
    original=ROOT/'Longship'/path.relative_to(OUT)
    changed=path.name.endswith(('-Full.stl','-A-Bow.stl'))
    assert (digest(path.read_bytes())!=digest(original.read_bytes()))==changed
    if 'Small-bed' in path.parts:
        assert max(mesh.extents)<180
    print(path.stem,len(mesh.faces),'triangles matched','new' if changed else 'reused')
