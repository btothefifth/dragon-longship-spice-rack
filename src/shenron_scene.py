"""Build the second edition directly from the original Blender scene."""
import os
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

from forms import parts, vec
from shenron import PALETTE, shenron

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Shenron'
WORK = ROOT / 'work' / 'shenron'
OUT.mkdir(exist_ok=True)
WORK.mkdir(exist_ok=True, parents=True)
draft = '--draft' in sys.argv
save = '--save' in sys.argv
bpy.ops.wm.open_mainfile(filepath=str(ROOT / 'Longship' / 'Longship.blend'))
scene = bpy.context.scene
scene.name = 'Shenron   •   Spice longship'
scene.render.filepath = '//Shenron-render.png'
bpy.context.preferences.filepaths.save_version = 0

def color(code):
    c = np.array([int(code[j:j+2],16) for j in (0,2,4)])/255
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)

def paint(label,code):
    eye = label=='rubyeye'
    m=bpy.data.materials['Eye' if eye else 'Iris'].copy()
    m.name='Shenron • '+label
    c=color(code)
    m.diffuse_color=(*c,1.)
    nodes=m.node_tree.nodes
    sh=nodes.get('Principled BSDF').inputs
    sh['Base Color'].default_value=(*c,1.)
    if eye:
        sh['Roughness'].default_value=.17
        sh['Emission Color'].default_value=(1,.002,.008,1)
        sh['Emission Strength'].default_value=.42
    else:
        ramp=next(n for n in nodes if n.type=='VALTORGB')
        lo,hi=ramp.color_ramp.elements
        lo.color=(*(.62*c),1.)
        hi.color=(*np.minimum(c*1.31+.01,1),1.)
        tint=next(n for n in nodes if n.type=='MIX_RGB' and n.blend_type=='MIX')
        tint.inputs[2].default_value=(*np.minimum(c*1.3+.16,1),1.)
        sh['Roughness'].default_value=.39
    return m

def look(camera,location,target,lens):
    camera.location=location
    camera.rotation_euler=(Vector(target)-Vector(location)).to_track_quat('-Z','Y').to_euler()
    camera.data.lens=lens
    return camera

def paint_shields():
    paints={
        'Ruby':paint('Tangerine','ff7109'),
        'Lilac':paint('Royal violet','8345bc'),
        'Plum':paint('Aubergine rim','482156'),
    }
    for obj in bpy.data.collections['04   /   Shields'].objects:
        key=obj.active_material.name
        if key in paints:
            obj.active_material=paints[key]

def replace_head():
    groups={g.name[:2]:g for g in bpy.data.collections if 'Wyrm' in g.name}
    assert set(groups)=={'05','06','07','08'}
    old=[o for g in groups.values() for o in g.objects]
    meshes=[o.data for o in old]
    bpy.data.batch_remove(ids=old)
    bpy.data.batch_remove(ids=meshes)
    palette={k:paint(k,v) for k,v in PALETTE.items()}
    shenron()
    for p in parts:
        g=groups[p.group[:2]]
        g.name=p.group
        v,t=vec(p.body)
        origin=(v.min(axis=0)+v.max(axis=0))*.5
        me=bpy.data.meshes.new(p.name)
        me.from_pydata((v-origin).tolist(),[],t.tolist())
        me.materials.append(palette.get(p.color) or bpy.data.materials[p.color.capitalize()])
        me.update()
        if p.smooth:
            me.set_sharp_from_angle(angle=np.deg2rad(36))
            me.polygons.foreach_set('use_smooth',np.ones(len(t),dtype=bool))
        ob=bpy.data.objects.new(p.name,me)
        g.objects.link(ob)
        ob.location=origin
    assert not any('Wyrm' in g.name for g in bpy.data.collections)

def replace_stls():
    for deck in ('Jar','Vial'):
        for piece in ('Full','A-Bow'):
            name=deck+'-'+piece
            with np.load(WORK/(name+'.npz')) as a:
                v,t=a['v'],a['t']
            obj=bpy.data.objects[name]
            old=obj.data
            m=bpy.data.meshes.new('Shenron-'+name)
            m.vertices.add(len(v))
            m.vertices.foreach_set('co',v.ravel())
            m.loops.add(t.size)
            m.loops.foreach_set('vertex_index',t.ravel())
            m.polygons.add(len(t))
            m.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype='int32'))
            m.materials.append(bpy.data.materials['Clay'])
            m.update(calc_edges=True)
            obj.data=m
            bpy.data.meshes.remove(old)

replace_head()
paint_shields()
if save or 'Assembly' in sys.argv:
    replace_stls()
cameras={ob.name[:2]:ob for ob in scene.objects if ob.type=='CAMERA'}
hero=look(cameras['01'],(-443,-670,354),(-22,0,65),69)
look(cameras['02'],(-32,-765,320),(-11,0,75),67.5)
look(cameras['03'],(-393,-209,219),(-144,0,135),70)
look(cameras['06'],(-455,-6,227),(-144,0,135),79)
look(cameras['08'],(-406,-689,422),(-22,0,69),69)
look(cameras['07'],(206,-907,533),(-3,0,68),62)
scene.camera=hero
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            rv=area.spaces.active.region_3d
            rv.view_rotation=hero.rotation_euler.to_quaternion()
            rv.view_location=(-12,0,76)
            rv.view_distance=453
if save:
    readme=bpy.data.texts[0]
    info=readme.as_string().replace('DRAKKAR','SHENRON')
    readme.clear()
    readme.write(info+'Only the A-Bow mesh changes in the split kits. Handle the whiskers carefully.\n'
                      'Shield faces alternate tangerine and royal violet on both sides.\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Shenron.blend'),compress=True)
shots={
    'Shenron':('01',0,2200,1320),
    'Profile':('02',0,2240,1320),
    'Head':('03',0,1750,1450),
    'Front':('06',0,1600,1250),
    'Jars':('08',2,1960,1160),
    'Assembly':('07',6,1920,1040),
    'Bow':('03',3,1540,1280),
}
scene.cycles.samples=5 if draft else int(os.getenv('SAMPLES',32))
scene.cycles.adaptive_min_samples=3
scene.render.threads_mode='FIXED'
scene.render.threads=24
def explode():
    for name,dx in [('Jar-A-Bow',-53),('Jar-C-Stern',53)]:
        bpy.data.objects[name].location.x=dx
    g=next(g for g in bpy.data.collections if 'JAR   /   180' in g.name)
    for x in (-42,42):
        for x0,y,z in ((x+8,-23,13.5),(x+8,23,13.5),(x+8*(51-37)/21.3,0,37)):
            obj=bpy.data.objects.new('Dowel',bpy.data.objects['Joiner-print-six'].data)
            g.objects.link(obj)
            obj.location=(x0+np.sign(x)*26.5,y,z-3.714)
for name in sys.argv[1:]:
    if name not in shots:continue
    cam,layer,w,h=shots[name]
    active=scene.view_layers[layer]
    for vl in scene.view_layers:
        vl.use=vl==active
    if bpy.context.window:
        bpy.context.window.view_layer=active
    if name=='Assembly':explode()
    scene.camera=cameras[cam]
    scene.render.resolution_x=w
    scene.render.resolution_y=h
    scene.render.resolution_percentage=50 if draft else 100
    scene.render.filepath=str((WORK if draft else OUT)/(name+'.png'))
    bpy.ops.render.render(write_still=True,layer=active.name)
