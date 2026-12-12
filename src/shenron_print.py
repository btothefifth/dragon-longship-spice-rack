"""Fit the sculpt to the first edition's exact production meshes, in millimeters."""
from pathlib import Path
import json
import shutil
import sys

import numpy as np
import trimesh
from meshlib import mrmeshpy as mm, mrmeshnumpy as mn

import print_model as printer
from forms import M, Z, md, parts, union, vec
from ship import RIBS, hull
from shenron import shenron

ROOT=Path(__file__).resolve().parents[1]
ORIGINAL=ROOT/'Longship'/'Print'
WORK=ROOT/'work'/'shenron'
OUT=ROOT/'Shenron'/'Print'
WORK.mkdir(parents=True,exist_ok=True)
OUT.mkdir(parents=True,exist_ok=True)
# Isolate both output paths before invoking the shared STL exporter.
printer.OUT=OUT
printer.TMP=WORK
SOLE=0.129
CUT=90.317

def read_stl(path):
    tm=trimesh.load_mesh(path,process=True)
    assert tm.is_volume and tm.body_count==1, path
    return M(md.Mesh64(np.asarray(tm.vertices),tm.faces.astype('uint64')))

def head_blank():
    cache=WORK/'head.npz'
    if cache.is_file() and '--fresh' not in sys.argv:
        return printer.read_body(cache)
    hull()
    joint=[p.body for p in parts if p.name in ('Ivory stem • breast','Prow bolster')]
    parts.clear()
    shenron()
    ruff=union([p.body for p in parts if 'lock' in p.name])
    for p in parts:
        if p.name.startswith('Long whisker'):
            anchor=(p.body^ruff).volume()
            assert anchor>100, anchor
            print('Mane anchor, cubic mm',round(anchor,2))
    source=union(joint+[p.body for p in parts]).as_original().simplify(.005)
    assert len(source.decompose())==1
    # Smooth only the new figurehead. Keep the hull and the original hole placements.
    v,t=vec(source)
    mesh=mn.meshFromFacesVerts(t,v)
    settings=mm.RebuildMeshSettings()
    settings.voxelSize=.125
    settings.offsetMode=mm.OffsetMode.Smooth
    settings.signMode=type(settings.signMode).ProjectionNormal
    mesh=mm.rebuildMesh(mesh,settings)
    opts=mm.DecimateSettings()
    opts.maxError=.042
    opts.subdivideParts=10
    opts.packMesh=True
    mm.decimateMesh(mesh,opts)
    mesh.pack()
    v=mn.getNumpyVerts(mesh).astype('float64')
    t=mn.getNumpyFaces(mesh.topology).astype('uint64')
    head=M(md.Mesh64(v,t)).translate((0,0,-SOLE))
    assert head.status()==md.Error.NoError
    shells=head.decompose()
    head=max(shells,key=lambda x:x.volume())
    assert sum(abs(s.volume()) for s in shells)-head.volume()<.1
    head=head.trim_by_plane(Z,CUT)
    printer.save_body(cache,head)
    print('Replacement',head.num_tri(),head.bounding_box())
    return head

def check_fit(model,deck):
    if deck=='Jar':
        gauges=[(x,0,20,48.89) for x in [-80,-37,6,49,92]]
    else:
        gauges=[((a+b)/2,y,10.5,53.91) for a,b in zip(RIBS,RIBS[1:]) for y in (-11,11)]
    columns=union([M.cylinder(140,r,r,180).translate((x,y,z)) for x,y,r,z in gauges])
    collision=columns^model
    print(deck,len(gauges),'vertical container paths, interference',collision.volume())
    assert collision.is_empty(),collision.bounding_box()

def build():
    head=head_blank()
    # At this height only the neck and stern rise above the deck.
    cut=M.cube((260,220,200)).translate((-260,-110,CUT))
    for source in sorted(ORIGINAL.rglob('*.stl')):
        rel=source.relative_to(ORIGINAL)
        dest=OUT/rel
        dest.parent.mkdir(exist_ok=True,parents=True)
        if not source.name.endswith(('-A-Bow.stl','-Full.stl')):
            shutil.copyfile(source,dest)
            assert source.read_bytes()==dest.read_bytes()
            print('Identical',rel)
            continue
        base=read_stl(source)
        fitted=(base-cut)+head
        assert fitted.status()==md.Error.NoError
        print('Splice',rel,[(round(m.volume(),5),m.num_tri()) for m in fitted.decompose()][:6])
        printer.write(fitted,str(rel.with_suffix('')),shift=0)
        model=read_stl(dest)
        check_fit(model,rel.parts[0])
        if 'A-Bow' in source.name:
            _,_,holes=printer.joint(-42)
            pins=union([printer.keys(x,y,z-SOLE,False) for x,y,z in holes])
            assert (model^pins).is_empty()
            assert max(printer.report[str(rel.with_suffix(''))]['extents_mm'])<180
    (WORK/'checks.json').write_text(json.dumps(printer.report,indent=2)+'\n')

if __name__=='__main__':
    build()
