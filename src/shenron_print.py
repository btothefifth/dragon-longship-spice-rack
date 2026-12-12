"""Fuse the fine-grained carving and export both decks and their 180 mm kits."""
from pathlib import Path
import json
import shutil
import sys

import trimesh

import print_model as printer
from forms import M, md, parts, union
from ship import RIBS
from shenron import sculpture

ROOT=Path(__file__).resolve().parents[1]
ORIGINAL=ROOT/'Longship'/'Print'
WORK=ROOT/'work'/'fine'
OUT=ROOT/'Shenron'/'Print'
WORK.mkdir(parents=True,exist_ok=True)
OUT.mkdir(parents=True,exist_ok=True)
printer.OUT=OUT
printer.TMP=WORK
SOLE=.129

def read_stl(path):
    tm=trimesh.load_mesh(path,process=True)
    assert tm.is_volume and tm.body_count==1, path
    return M(md.Mesh64(tm.vertices,tm.faces.astype('uint64')))

def carving():
    cache=WORK/'carving.npz'
    sculpture()
    print('Painted sculpture',len(parts),'parts',sum(p.body.num_tri() for p in parts),'triangles')
    ruff=union([p.body for p in parts if 'lock' in p.name])
    for p in parts:
        if p.name.startswith('Long whisker'):
            anchor=(p.body^ruff).volume()
            assert anchor>100,anchor
            print('Mane anchor, cubic mm',round(anchor,2))
    if cache.is_file() and '--fresh' not in sys.argv:
        return printer.read_body(cache)
    return printer.fuse_carving(cache,.125,.032)

def check_fit(deck):
    if deck=='Jar':
        gauges=[(x,0,20,48.89) for x in [-80,-37,6,49,92]]
    else:
        gauges=[((a+b)/2,y,10.5,53.91) for a,b in zip(RIBS,RIBS[1:]) for y in (-11,11)]
    columns=union([M.cylinder(140,r,r,180).translate((x,y,z)) for x,y,r,z in gauges])
    holes=[point for x in (-42,42) for point in printer.joint(x)[2]]
    pins=union([printer.keys(x,y,z-SOLE,False) for x,y,z in holes])
    for path in sorted((OUT/deck).rglob('*.stl')):
        model=read_stl(path)
        collision=columns^model
        print(path.stem,len(gauges),'vertical paths, interference',collision.volume())
        assert collision.is_empty(),collision.bounding_box()
        if 'Small-bed' in path.parts:
            assert (model^pins).is_empty(),path.name
            key=str(path.relative_to(OUT).with_suffix(''))
            assert max(printer.report[key]['extents_mm'])<180

def build():
    base=carving()
    for filename in ('Fit-check.stl','Joiner-print-six.stl'):
        shutil.copyfile(ORIGINAL/filename,OUT/filename)
        assert (ORIGINAL/filename).read_bytes()==(OUT/filename).read_bytes()
    for deck in ('Vial','Jar'):
        printer.make_variant(base,deck=='Jar')
        check_fit(deck)
        (WORK/'checks.json').write_text(json.dumps(printer.report,indent=2)+'\n')

if __name__=='__main__':
    build()
