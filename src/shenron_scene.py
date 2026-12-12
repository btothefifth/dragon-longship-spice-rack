"""Build the second edition directly from the original Blender scene."""
import os
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

from forms import M, X, Y, Z, lathe, parts, union, vec
from shenron import PALETTE, sculpture
from ship import DECK

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Shenron'
WORK = ROOT / 'work' / 'fine'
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
        if label in {'jade','bamboo','scale','pine','mane','whisker','crest'}:
            # Satin, rubbed green stain. Muted ochre shows at the high edges.
            sh['Roughness'].default_value=.58
            sh['Specular IOR Level'].default_value=.31
            m.roughness=.58
            tint.inputs[2].default_value=(*color('b4a566'),1.)
            lo.color=(*(.52*c),1.)
            hi.color=(*np.minimum(c*1.27+.009,1),1.)
            bump=next(n for n in nodes if n.type=='BUMP')
            bump.inputs['Strength'].default_value=.38
            bump.inputs['Distance'].default_value=.135
    return m

def look(camera,location,target,lens):
    camera.location=location
    camera.rotation_euler=(Vector(target)-Vector(location)).to_track_quat('-Z','Y').to_euler()
    camera.data.lens=lens
    return camera

def paint_shields():
    paints={
        'Ruby':paint('Tangerine','ff7109'),
        'Lilac':paint('Aubergine','482156'),
        'Plum':paint('Deep turquoise rim','087e81'),
        'Rosegold':bpy.data.materials['Blackbrass'],
    }
    for obj in bpy.data.collections['04   /   Shields'].objects:
        key=obj.active_material.name
        if key in paints:
            obj.active_material=paints[key]
        if key=='Plum':
            # The broad inboard face shares the rim's mesh. Keep turquoise
            # on the rounded perimeter and match both flat faces in purple.
            me=obj.data
            me.materials.append(paints['Lilac'])
            normals=np.empty((len(me.polygons),3),dtype='float32')
            me.polygons.foreach_get('normal',normals.ravel())
            back=normals[:,1]*np.sign(obj.location.y)<-.97
            assert back.any() and not back.all()
            me.polygons.foreach_set('material_index',back.astype('int32'))

def mesh_data(name,v,t,material,angle):
    me=bpy.data.meshes.new(name)
    me.vertices.add(len(v))
    me.vertices.foreach_set('co',np.asarray(v,dtype='float32').ravel())
    me.loops.add(t.size)
    me.loops.foreach_set('vertex_index',t.ravel())
    me.polygons.add(len(t))
    me.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype='int32'))
    me.materials.append(material)
    me.update(calc_edges=True)
    me.set_sharp_from_angle(angle=np.deg2rad(angle))
    me.polygons.foreach_set('use_smooth',np.ones(len(t),dtype=bool))
    return me

def replace_carving():
    painted=next(g for g in bpy.data.collections if 'PAINTED MODEL' in g.name)
    groups={g.name[:2]:g for g in painted.children}
    assert len(groups)==12
    alt=next(g for g in bpy.data.collections if 'Jar deck and seats' in g.name)
    old=[o for g in [*groups.values(),alt] for o in g.objects]
    meshes=[o.data for o in old]
    bpy.data.batch_remove(ids=old)
    bpy.data.batch_remove(ids=meshes)
    palette={k:paint(k,v) for k,v in PALETTE.items()}
    def place(group,name,body,color):
        v,t=vec(body)
        origin=(v.min(axis=0)+v.max(axis=0))*.5
        mat=palette.get(color) or bpy.data.materials[color.capitalize()]
        me=mesh_data(name,v-origin,t,mat,42)
        ob=bpy.data.objects.new(name,me)
        group.objects.link(ob)
        ob.location=origin

    sculpture()
    bores=[lathe([(0,49),(20.7,49),(20.7,53.3),(21.24,53.92),(21.24,75),(0,75)],
                 (x,0,0),X,Y,Z,120) for x in [-80,-37,6,49,92]]
    cut=M.cube((218,44,38),True).translate((0,0,64))
    for p in parts:
        group=groups[p.group[:2]]
        if p.group[:2] in ('05','06','07','08'):
            group.name=p.group
        if p.group[:2]=='10' and p.body.bounding_box()[5]>49 and p.body.bounding_box()[3]>70:
            p.body=p.body-bores[-1]
        if p.name.startswith('Body •'):
            group=groups['12']
            place(alt,'Jar / '+p.name,p.body-union(bores),p.color)
        elif p.group==DECK:
            place(alt,'Jar / '+p.name,p.body-cut,p.color)
        place(group,p.name,p.body,p.color)
    assert not any('Wyrm' in g.name for g in bpy.data.collections)

def replace_stls():
    for deck in ('Jar','Vial'):
        for piece in ('Full','A-Bow','B-Center','C-Stern'):
            name=deck+'-'+piece
            with np.load(WORK/(name+'.npz')) as a:
                v,t=a['v'],a['t']
            obj=bpy.data.objects[name]
            old=obj.data
            obj.data=mesh_data('Shenron-'+name,v,t,bpy.data.materials['Clay'],37)
            bpy.data.meshes.remove(old)

replace_carving()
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
detail=cameras['02'].copy()
detail.data=detail.data.copy()
detail.name='10    Painted shields'
cameras['02'].users_collection[0].objects.link(detail)
cameras['10']=look(detail,(-112,-279,119),(-40,-38,56),75)
for vl in scene.view_layers:
    if detail.name in vl.objects:
        detail.hide_set(True,view_layer=vl)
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
    readme.write(info+'Use all three pieces from the fine-curve kit. Handle the whiskers carefully.\n'
                      'Shields alternate tangerine and deep purple with dark turquoise rims.\n'
                      'All fourteen center bosses use the same blackened brass.\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Shenron-standalone.blend'),compress=True)
shots={
    'Shenron':('01',0,2200,1320),
    'Profile':('02',0,2240,1320),
    'Head':('03',0,1750,1450),
    'Front':('06',0,1600,1250),
    'Jars':('08',2,1960,1160),
    'Assembly':('07',6,1920,1040),
    'Bow':('03',3,1540,1280),
    'Shields':('10',0,1860,1160),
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
