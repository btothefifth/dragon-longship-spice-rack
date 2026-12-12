from forms import *
from ship import hull,gear,RIBS,FLOOR
from dragon import dragon
import os,sys
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'work'
TARGET=ROOT/'Longship'
TARGET.mkdir(exist_ok=True);TMP.mkdir(exist_ok=True)
DRAFT='--draft' in sys.argv
SAVE='--save' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=.001
scene.unit_settings.length_unit='MILLIMETERS'
scene.name='Drakkar   •   Spice longship'
def group(name,container=None):
    coll=bpy.data.collections.new(name)
    (container or scene.collection).children.link(coll)
    return coll
objects=group('01   •   PAINTED MODEL    /    editable parts')
studio=group('02   •   STUDIO    /    render only')
pal={
'oak':'331b1c','oak1':'512a20','oak2':'673a29','oak3':'51281f','oak4':'8e5035',
'honey':'edb552','blade':'c3bdad','ruby':'d30a26','plum':'6c426e','night':'14121c','lilac':'b694d2',
'blackbrass':'392936','rosegold':'ce8979','bronze':'996045',
'amethyst':'562d78','iris':'633783','heather':'825397','amethystD':'321e4c','goldDust':'bc8277',
'pearl':'d6cba7','garnet':'9a1022','eye':'ff1b1c','enamel':'fff1ca','gold':'ecb958',
'abyss':'0f2347','deep':'0e2552','foam':'bbeafa','surf':'51ade7','blue':'1c4d91','slate':'153365','wave':'367fc4','spray':'82cbf4','floor':'364151','clay':'c2cbd3'}
def rgb(h):
    r=A([int(h[i:i+2],16) for i in [0,2,4]])/255
    return np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4)
mats={}
def material(key):
    if key in mats:return mats[key]
    m=bpy.data.materials.new(key.capitalize());mats[key]=m
    m.use_nodes=True
    t=m.node_tree; nodes=t.nodes;links=t.links
    shader=nodes.get('Principled BSDF');shader.location=(390,30)
    nodes['Material Output'].location=(710,30)
    metal=key in ['blackbrass','gold','rosegold','bronze','pearl','blade','honey','goldDust']
    water=key in ['abyss','deep','foam','surf','blue','slate','wave','spray']
    c=rgb(pal[key])
    def rgba(c):return (*np.clip(c,0,1),1.)
    m.diffuse_color=rgba(c)
    sh=shader.inputs
    sh['Base Color'].default_value=rgba(c)
    sh['Roughness'].default_value=.32 if metal else (.31 if water else .43)
    sh['Metallic'].default_value=.56 if metal else (.13 if water else .04)
    if key=='eye':sh['Roughness'].default_value=.235
    if key=='floor':sh['Roughness'].default_value=.88
    if key not in ['floor','clay','eye']:
        def node(typ,x,y):
            q=nodes.new('ShaderNode'+typ);q.location=(x,y);return q
        tex=node('TexCoord',-1120,0)
        mult=node('VectorMath',-920,0);mult.operation='MULTIPLY'
        mult.inputs[1].default_value=(.27,2.1,2.5) if key.startswith('oak') else ((.38,.71,1.74) if water else (.67,.86,1.36))
        links.new(tex.outputs['Object'],mult.inputs[0])
        noise=node('TexNoise',-699,0);noise.inputs['Scale'].default_value=1.32;noise.inputs['Detail'].default_value=3.2
        noise.inputs['Roughness'].default_value=.57;noise.inputs['Distortion'].default_value=.29
        links.new(mult.outputs[0],noise.inputs[0])
        ramp=node('ValToRGB',-432,120)
        low,high=ramp.color_ramp.elements
        low.position=.22;low.color=rgba(c*.53)
        high.position=.79;high.color=rgba(c*1.41+(.052 if metal else .024))
        if water:high.color=rgba(c*1.56+rgb('5589ba')*.39);low.color=rgba(c*.24);high.position=.74;low.position=.27
        links.new(noise.outputs[0],ramp.inputs[0])
        # A worn paint line catches light along the convex edges.
        bev=node('Bevel',-870,534);bev.samples=4;bev.inputs['Radius'].default_value=.74 if water else .53
        g=node('NewGeometry',-878,912)
        diff=node('VectorMath',-640,588);diff.operation='DOT_PRODUCT'
        links.new(bev.outputs[0],diff.inputs[0]);links.new(g.outputs['Normal'],diff.inputs[1])
        val=node('MapRange',-430,590)
        val.inputs[1].default_value=.92 if water else .86;val.inputs[2].default_value=.999
        val.inputs[3].default_value=.86 if water else .59;val.inputs[4].default_value=.0
        links.new(diff.outputs[1],val.inputs[0])
        scuff=node('MapRange',-422,360)
        scuff.inputs[1].default_value=.43;scuff.inputs[2].default_value=.649
        links.new(noise.outputs[0],scuff.inputs[0])
        mask=node('Math',-192,521);mask.operation='MULTIPLY'
        links.new(val.outputs[0],mask.inputs[0]);links.new(scuff.outputs[0],mask.inputs[1])
        paint=node('MixRGB',10,411)
        paint.inputs[2].default_value=rgba(rgb('9de4fc' if water else ('edba70' if key not in ['iris','amethyst','heather','lilac','plum'] else 'ffbc89')))
        links.new(mask.outputs[0],paint.inputs[0]);links.new(ramp.outputs[0],paint.inputs[1])
        ao=node('AmbientOcclusion',42,690);ao.samples=3;ao.inputs['Distance'].default_value=5.8
        tint=node('MixRGB',233,501);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=.63
        links.new(ao.outputs[0],tint.inputs[2]);links.new(paint.outputs[0],tint.inputs[1])
        links.new(tint.outputs[0],sh['Base Color'])
        bump=node('Bump',35,-194);bump.inputs['Strength'].default_value=.31;bump.inputs['Distance'].default_value=.11
        links.new(noise.outputs[0],bump.inputs['Height']);links.new(bump.outputs[0],sh['Normal'])
    return m
def bmesh(name,m,color,collection,smooth=False):
    v,t=vec(m)
    me=bpy.data.meshes.new(name)
    origin=(v.min(axis=0)+v.max(axis=0))*.5
    me.from_pydata((v-origin).tolist(),[],t.tolist())
    me.materials.append(material(color))
    me.update()
    if smooth:me.set_sharp_from_angle(angle=radians(34))
    if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(t),dtype=bool))
    ob=bpy.data.objects.new(name,me)
    ob.location=origin
    collection.objects.link(ob)
    return ob
def orient(ob,target):
    ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def light(name,xyz,power,size,color,aim=(0,0,67)):
    l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=color
    ob=bpy.data.objects.new(name,l);studio.objects.link(ob);ob.location=xyz;orient(ob,aim)
    return ob
def lens(name,xyz,target,mm=62,ortho=None):
    l=bpy.data.cameras.new(name)
    l.lens=mm;l.clip_end=10000;l.clip_start=1
    if ortho:l.type='ORTHO';l.ortho_scale=ortho
    ob=bpy.data.objects.new(name,l);studio.objects.link(ob);ob.location=xyz;orient(ob,target)
    return ob
hull();gear();dragon()
if '--dry' not in sys.argv:
    from sea import sea
    sea()
collections={}
clearance=lathe([(0,49),(20.7,49),(20.7,53.3),(21.24,53.92),(21.24,75),(0,75)],(92,0,0),X,Y,Z,120)
for part in parts:
    if part.group[:2]=='10' and part.body.bounding_box()[5]>49 and part.body.bounding_box()[3]>70:
        part.body=part.body-clearance
    if part.group not in collections:collections[part.group]=group(part.group,objects)
    ob=bmesh(part.name,part.body,part.color,collections[part.group],part.smooth)
def printpart(fname,target,col='clay'):
    with np.load(TMP/(fname+'.npz')) as a:
        v=a['v'];t=a['t']
    me=bpy.data.meshes.new(fname)
    me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
    me.loops.add(t.size);me.loops.foreach_set('vertex_index',t.ravel())
    me.polygons.add(len(t));me.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype='int32'))
    me.update(calc_edges=True)
    me.materials.append(material(col))
    obj=bpy.data.objects.new(fname,me)
    obj['Unit']='mm'
    target.objects.link(obj)
    obj['Export']='Use selection only, scale 1.0, scene unit conversion off.'
    return obj
printgroups=[]
if SAVE or 'Assembly' in sys.argv:
    for var in ['Vial','Jar']:
        full=group(('03   •   ' if var=='Vial' else '05   •   ')+var.upper()+'   /   single solid')
        kit=group(('04   •   ' if var=='Vial' else '06   •   ')+var.upper()+'   /   180 mm kit')
        printpart(var+'-Full',full)
        for part_name in ('A-Bow','B-Center','C-Stern'):
            printpart(var+'-'+part_name,kit)
        printgroups.extend([full,kit])
    pin=group('07   •   JOINER   /   print six')
    printpart('Joiner-print-six',pin,'gold')
    printgroups.append(pin)
    for gr in printgroups:gr.hide_viewport=True;gr.hide_render=True
def jar_display(loaded):
    # A second painted deck with the same circular seats as the print.
    from ship import DECK,HULL
    sockets=union([lathe([(0,49),(20.7,49),(20.7,53.3),(21.24,53.92),(21.24,75),(0,75)],(x,0,0),X,Y,Z,120) for x in [-80,-37,6,49,92]])
    cut=M.cube((218,44,38),True).translate((0,0,64))
    alt=group('Jar well demonstration')
    for part in parts:
        if part.group==DECK or part.name.startswith('Body •'):
            if not SAVE:bpy.data.objects[part.name].hide_render=True
            bmesh('Jar / '+part.name,part.body-(cut if part.group==DECK else sockets),part.color,alt,part.smooth)
    if not loaded:return
    pal.update({'glass':'cedee8','paprika':'b52d10','turmeric':'d48308','herbs':'596424','cardamom':'957d42','pepper':'402219','ebony':'201b20'})
    glass=material('glass');tree=glass.node_tree
    n=tree.nodes['Principled BSDF'];n.inputs['Roughness'].default_value=.137
    n.inputs['Metallic'].default_value=0
    n.inputs['Base Color'].default_value=(.02,.03,.04,1)
    for socket in ('Base Color','Normal'):
        for link in list(n.inputs[socket].links):tree.links.remove(link)
    trans=tree.nodes.new('ShaderNodeBsdfTransparent'); trans.inputs[0].default_value=(.989,.992,.998,1)
    mix=tree.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.925
    tree.links.new(n.outputs[0],mix.inputs[1]);tree.links.new(trans.outputs[0],mix.inputs[2])
    tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs[0])
    for spice in ['paprika','turmeric','herbs','cardamom','pepper']:
        spice_node=material(spice).node_tree.nodes['Principled BSDF'];spice_node.inputs['Emission Color'].default_value=(*rgb(pal[spice]),1);spice_node.inputs['Emission Strength'].default_value=.42;spice_node.inputs['Roughness'].default_value=.86
    for i,(cx,color) in enumerate([(-80,'paprika'),(-37,'herbs'),(6,'turmeric'),(49,'pepper'),(92,'cardamom')]):
        def lat(title,c,p):
            bmesh(title,lathe(p,(cx,0,49),X,Y,Z,72),c,alt,True)
        lat('Glass','glass',[(0,0),(17.5,0),(19,.86),(19.5,2.12),(19.5,49),(18.8,50.6),(15.22,53.7),(15.21,59.8),(14,59.8),(14,53),(18.31,48),(18.31,2.29),(0,2.29)])
        lat('Spices',color,[(0,2.32),(17.9,2.32),(18.24,3),(18.24,44-i%3*3.4),(16.8,44.6-i%3*3.4),(0,44.8-i%3*3.4)])
        lat('Cap','ebony',[(0,54.24),(18.71,54.24),(19.52,55),(19.52,65.58),(18.68,66.32),(17,66.32),(16.3,65.8),(0,65.8)])
        lat('Cap band','gold',[(19.1,55.22),(19.7,55.22),(19.7,56.42),(19.1,56.42)])
        lat('Base rim','blade',[(18.31,1.22),(19.39,1.22),(19.53,2.56),(19.12,2.56)])
        for j in range(68):
            d=A([cos(2*pi*j/68),sin(2*pi*j/68),0])
            bmesh('Grip',rod(A([cx,0,106.35])+d*19.49,A([cx,0,113.84])+d*19.49,.27,n=6),'ebony',alt,True)
def separate():
    objects.hide_render=True
    gr=printgroups[3];gr.hide_render=False;gr.hide_viewport=False
    for o,shift in zip(gr.objects,[-53,0,53]):o.location.x=shift
    bpy.data.materials['Clay'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.61
    show=group('Assembly • registration')
    for x in [-42,42]:
        for x0,y,z in [(x+8,-23,13.5),(x+8,23,13.5),(x+8*(51-37)/21.3,0,37)]:
            ob=bpy.data.objects.new('Dowel',pin.objects[0].data)
            show.objects.link(ob)
            ob.location=(x0+np.sign(x)*26.5,y,z-3.714)

world=bpy.data.worlds.new('Atelier');scene.world=world;world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.38,.45,.56,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.58
plane=bmesh('Cyclorama • hide for export',M.cube((15000,15000,2),center=True).translate([0,0,-1.045]),'floor',studio)
light('Softbox • port',(-246,-267,400),3000000,230,(1,.874,.77))
light('Reflected sky',(185,-168,283),1350000,235,(.74,.86,1))
light('Rim • warm',(25,211,307),3700000,200,(1,.86,.75))
light('Prow • bounce',(-360,110,148),900000,160,(.68,.8,1))
CAM={
 'Longship':(lens('01    Three-quarter',(-378,-642,394),(-16,0,62),68.5),2200,1320),
 'Profile':(lens('02    Broadside',(-32,-765,345),(-5,0,76),70.5),2240,1320),
 'Dragon':(lens('03    Figurehead',(-315,-224,215),(-142,0,132),83),1440,1420),
 'Deck':(lens('04    Fitting plan',(0,-.001,697),(0,0,32),60,393),2050,900),
 'Stern':(lens('05    Reverse',(419,581,386),(9,0,73),59.5),1900,1140),
 'Assembly':(lens('07    Assembly',(213,-880,524),(6,0,68),63),1920,1040),
 'Jars':(lens('08    Storage',(-334,-719,457),(-18,0,69),72),1840,1100),
 'Wells':(lens('09    Seats',(125,-422,605),(1,0,65),60),1750,1000),
 'Bow':(lens('06    Stem',(-614,-70,301),(-43,0,78),76),1380,1470)}
def camera(n,scale=1):
    scene.camera,w,h=CAM[n]
    scene.render.resolution_x=int(w*scale)
    scene.render.resolution_y=int(h*scale)
    scene.render.resolution_percentage=100
scene.render.engine='CYCLES'
scene.render.threads_mode='FIXED';scene.render.threads=24
scene.cycles.samples=5 if DRAFT else int(os.environ.get('SAMPLES','32'))
scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=True;scene.cycles.adaptive_threshold=.047;scene.cycles.adaptive_min_samples=4
scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=3
scene.cycles.sample_clamp_indirect=4
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=-.115
camera('Longship')
if SAVE:
    gauge=group('08   •   FIT CHECK   /   gauge')
    printpart('Fit-check',gauge)
    printgroups.append(gauge)
    for gr in printgroups:gr.hide_viewport=False;gr.hide_render=False
    # Keep the two deck configurations independently selectable.
    tray=group('12   /   Vial deck • shell',objects)
    base_ob=next(ob for ob in bpy.data.objects if ob.name.startswith('Body •'))
    for g in list(base_ob.users_collection):g.objects.unlink(base_ob)
    tray.objects.link(base_ob)
    jar_display(True)
    alt=bpy.data.collections['Jar well demonstration'];alt.name='09   •   Jar deck and seats'
    demo=group('10   •   Demonstration jars')
    for ob in list(alt.objects):
        if not ob.name.startswith('Jar /'):
            alt.objects.unlink(ob);demo.objects.link(ob)
    for ob in list(objects.all_objects):ob.hide_render=False
    layer0=scene.view_layers[0];layer0.name='01   Painted • ribbed deck'
    def configure(layer,groups,skip=()):
        print('Layer',layer.name,flush=True)
        for c in list(scene.collection.children):
            if c not in groups:layer.layer_collection.children[c.name].exclude=True
        for sub in skip:
            layer.layer_collection.children[objects.name].children[sub.name].exclude=True
        layer.update()
        for ob in list(studio.objects):
            ob.hide_set(True,view_layer=layer)
    configure(layer0,[objects,studio])
    for i,txt in enumerate(['02   Painted • round wells','03   Painted • loaded jars']):
        configure(scene.view_layers.new(txt),[objects,alt,studio]+([demo] if i else []),[tray,collections['02   /   Spice bays']])
    for label,g in zip(['04   Print • vial','05   Print • vial kit','06   Print • jar','07   Print • jar kit','08   Print • joiner','09   Print • fit check'],printgroups):
        configure(scene.view_layers.new(label),[g,studio])
    if bpy.context.window:bpy.context.window.view_layer=layer0
    print('Layers done',flush=True)
    scene.render.use_single_layer=True
    for layer in list(scene.view_layers)[1:]:layer.use=False
    scene.render.threads_mode='AUTO'
    scene.render.filepath='//Longship-render.png'

    for screen in bpy.data.screens:
        for ar in screen.areas:
            if ar.type=='VIEW_3D':
                sp=ar.spaces.active
                sp.region_3d.view_distance=440
                sp.region_3d.view_location=(-6,0,77)
                sp.region_3d.view_rotation=scene.camera.rotation_euler.to_quaternion()
                sp.region_3d.view_perspective='ORTHO'
                sp.clip_end=10000;sp.clip_start=.2
                sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
                sp.shading.light='STUDIO';sp.shading.studio_light='paint.sl'
                sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
                sp.overlay.show_overlays=False
    txt=bpy.data.texts.new('Read me • models and millimeters')
    txt.write('''DRAKKAR     |     Spice longship
The painted sculpture in collection 01 opens in material-color solid mode.
Choose a camera or press F12 to render. The studio is hidden in the viewport.
One Blender unit is one millimeter.
Select a View Layer in the upper right.
01 to 03 show the painted models with both deck options and display jars.
04 and 05 hold the one-piece and split versions for 21 mm vials.
06 and 07 hold the corresponding versions for 40 mm round jars.
Both kits take six copies of the joiner in 08. Layer 09 is a fit gauge.
Use Home to frame small parts.
The supplied STL files are ready to slice. If re-exporting a print object,
use Selection Only, Scale 1 and Scene Unit off. Verify mm in the slicer.
The painted parts overlap. Changes to them do not propagate to the print meshes.
''')
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(TARGET/'Longship.blend'),compress=True)
if SAVE and any(n in sys.argv for n in ('Jars','Assembly','Wells')): raise ValueError('Render the illustrated variants separately from --save')
for name in sys.argv[1:]:
    if name not in CAM:continue
    if name=='Assembly':separate()
    if name in ['Jars','Wells']:jar_display(name=='Jars')
    camera(name,.5 if DRAFT else 1)
    scene.render.filepath=str((TMP if DRAFT else TARGET)/(name+'.png'))
    bpy.ops.render.render(write_still=True)
