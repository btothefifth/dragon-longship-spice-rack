"""Keep the complete editable scene and put each deck's print meshes in a Blender library."""
from pathlib import Path
import bpy

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Shenron'
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'Shenron-standalone.blend'))
bpy.context.preferences.filepaths.save_version=0
for deck in ('Jar','Vial'):
    names=[deck+'-'+section for section in ('Full','A-Bow','B-Center','C-Stern')]
    objects=[bpy.data.objects[n] for n in names]
    meshes=[o.data for o in objects]
    library=OUT/(deck+'-meshes.blend')
    bpy.data.libraries.write(str(library),set(meshes),compress=True,fake_user=True)
    with bpy.data.libraries.load(str(library),link=True,relative=True) as (source,target):
        target.meshes=[m.name for m in meshes]
    for obj,linked in zip(objects,target.meshes):
        assert linked and len(linked.polygons)==len(obj.data.polygons)
        obj.data=linked
    bpy.data.batch_remove(ids=meshes)
scene=OUT/'Shenron.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(scene),compress=True,relative_remap=True)
for path in OUT.glob('*.blend'):
    print(path.name,path.stat().st_size)
    assert path.stat().st_size<100*1024*1024
