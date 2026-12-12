"""Check the standalone scene, the linked scene, shield palette and STL geometry."""
import hashlib
from collections import Counter
from pathlib import Path

import bpy
import numpy as np
import trimesh

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Shenron'
PAINTS={'Ruby':('Tangerine','ff7109',8), 'Lilac':('Aubergine','482156',6),
        'Plum':('Deep turquoise rim','087e81',6)}

def painted(project):
    bpy.ops.wm.open_mainfile(filepath=str(project))
    group=next(g for g in bpy.data.collections if 'PAINTED MODEL' in g.name)
    return {obj.name:(obj.active_material.name,len(obj.data.polygons))
            for g in group.children if g.name[:2] not in ('05','06','07','08')
            for obj in g.objects}

def hex_color(mat):
    c=np.array(mat.diffuse_color[:3])
    srgb=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
    return bytes(np.rint(srgb*255).astype('uint8')).hex()

def check_paint(original,current):
    assert current.keys()==original.keys() and len(current)>300
    shields=bpy.data.collections['04   /   Shields'].objects
    counts=Counter()
    for name,(old,faces) in original.items():
        mat,n=current[name]
        if name in shields and old in PAINTS:
            paint,_,_=PAINTS[old]
            assert mat=='Shenron • '+paint,name
            counts[paint]+=1
        elif name in shields and old=='Rosegold':
            assert mat=='Blackbrass',name
        else:
            assert mat==old,name
        if name in shields:
            assert n>faces*3,name
            mesh=shields[name].data
            assert all(p.use_smooth for p in mesh.polygons)
            if old=='Plum':
                assert mesh.materials[1].name=='Shenron • Aubergine'
                assert {p.material_index for p in mesh.polygons}=={0,1}
    bosses=[o for o in shields if 'Forged boss' in o.name]
    assert len(bosses)==14 and all(o.active_material==bpy.data.materials['Blackbrass'] for o in bosses)
    print('Matching blackened brass bosses:',len(bosses))
    for label,code,count in PAINTS.values():
        assert counts[label]==count
        assert hex_color(bpy.data.materials['Shenron • '+label])==code
        print(label,code,count)
    eyes=[o for o in bpy.data.objects if o.name.startswith('Eye • red lens')]
    assert len(eyes)==2 and all(o.active_material.name=='Shenron • rubyeye' for o in eyes)
    for label in ('jade','bamboo','scale','pine','mane','whisker','crest'):
        mat=bpy.data.materials['Shenron • '+label]
        sh=mat.node_tree.nodes['Principled BSDF'].inputs
        assert sh['Roughness'].default_value>.55
        if label=='jade':assert hex_color(mat)=='276e3e'
    print('Shared part names and material assignments checked:',len(current))

def check_layers():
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

def check_stls():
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
        changed=path.stem.startswith(('Jar-','Vial-'))
        assert (path.stat().st_size>original.stat().st_size)==changed
        if not changed:assert path.read_bytes()==original.read_bytes()
        if 'Small-bed' in path.parts:assert max(mesh.extents)<180
        print(path.stem,len(mesh.faces),'triangles matched','new' if changed else 'reused')

def sculpture_digest():
    h=hashlib.sha256()
    for o in sorted(bpy.context.view_layer.objects,key=lambda ob:ob.name):
        if o.type!='MESH':continue
        m=o.data
        v=np.empty(len(m.vertices)*3,dtype=np.float32)
        m.vertices.foreach_get('co',v)
        t=np.empty(len(m.loops),dtype=np.int32)
        m.loops.foreach_get('vertex_index',t)
        h.update(v)
        h.update(t)
        h.update(np.asarray(o.matrix_world))
        h.update(o.active_material.name.encode())
    return h.hexdigest()

original=painted(ROOT/'Longship'/'Longship.blend')
scenes=[]
for project in (ROOT/'Shenron-standalone.blend',OUT/'Shenron.blend'):
    print(project.name)
    current=painted(project)
    libraries={lib.filepath for lib in bpy.data.libraries}
    print('Libraries',sorted(libraries))
    assert libraries==({'//Vial-meshes.blend','//Jar-meshes.blend'} if project.parent==OUT else set())
    check_paint(original,current)
    check_layers()
    check_stls()
    scenes.append(sculpture_digest())
assert scenes[0]==scenes[1]
print('Matching painted sculpture',scenes[0])
