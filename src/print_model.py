"""Build high resolution, single-boundary solids and registered glue joints."""
from forms import *
from ship import hull,gear,DECK,RIBS,FLOOR
from sea import sea
from dragon import dragon
from meshlib import mrmeshpy as mm,mrmeshnumpy as mn
import pymeshlab as pm
import trimesh,sys,json,time
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'work';TMP.mkdir(exist_ok=True)
TARGET=ROOT/'Longship'
OUT=TARGET/'Print'
OUT.mkdir(exist_ok=True,parents=True)
CACHE=TMP/'blank.npz'
def read_body(path):
    with np.load(path) as a:return M(md.Mesh64(a['v'].astype('float64'),a['t'].astype('uint64')))
def save_body(path,m):
    v,t=vec(m)
    np.savez(path,v=v,t=t)
def blank():
    if CACHE.exists() and '--fresh' not in sys.argv:return read_body(CACHE)
    hull();gear();dragon();sea()
    return fuse_carving(CACHE,.15,.061)

def fuse_carving(cache,voxel_size,max_error):
    raw=union([p.body for p in parts if p.group!=DECK]).as_original().simplify(.007)
    print('union',raw.genus(),raw.num_tri(),raw.volume())
    v,t=vec(raw)
    mesh=mn.meshFromFacesVerts(t,v)
    opts=mm.RebuildMeshSettings()
    opts.voxelSize=voxel_size;opts.offsetMode=mm.OffsetMode.Smooth
    opts.signMode=type(opts.signMode).ProjectionNormal
    start=time.monotonic()
    mesh=mm.rebuildMesh(mesh,opts)
    print('rebuild',time.monotonic()-start)
    d=mm.DecimateSettings()
    d.maxError=max_error;d.packMesh=True;d.subdivideParts=12
    mm.decimateMesh(mesh,d)
    mesh.pack()
    print('faces',mesh.topology.numValidFaces(),'self',len(mm.findSelfCollidingTriangles(mesh)))
    v=mn.getNumpyVerts(mesh).copy();t=mn.getNumpyFaces(mesh.topology)
    v[(abs(v[:,0])<111)&(abs(v[:,1])<32)&(abs(v[:,2]-54)<.046),2]=54
    # Clear enclosed micron-scale artifacts and plane the flat sole.
    raw=M(md.Mesh64(v.astype('float64'),t.astype('uint64')))
    comps=raw.decompose()
    print('shells',[(x.num_tri(),round(x.volume(),4)) for x in comps][:12])
    m=max(comps,key=lambda x:x.volume())
    m=m.trim_by_plane((0,0,1),.129)
    # The deck and the ribs are precision surfaces. Leave them out of smoothing.

    assert m.status()==md.Error.NoError
    save_body(cache,m)
    return m
def spacing(m,wide):
    if not parts:hull()
    ribs=[p.body for p in parts if p.group==DECK]
    if wide:
        c=M.cube((218,44,38),True).translate((0,0,64))
        ribs=[r-c for r in ribs]
        bores=[lathe([(0,49),(20.7,49),(20.7,53.3),(21.24,53.92),(21.24,75),(0,75)],(x,0,0),X,Y,Z,120) for x in [-80,-37,6,49,92]]
        m=m-union(bores)
    body=union([m]+ribs)
    return body
def keys(x,y,z,cavity):
    size=4.5 if cavity else 4.14
    k=oval(6)
    seq=[(-10.1,size),(10.1,size)] if cavity else [(-8.25,3.39),(-7.49,size),(7.49,size),(8.25,3.39)]
    return loft([np.c_[a+np.zeros(6),k*r]+A([x,y,z]) for a,r in seq])
def joint(x):
    # Steer the cut between the oars, then between the neighboring shields.
    pts=[(-260,-10),(x+8,-10),(x+8,29.7),(x,51),(x,230),(-260,230)]
    cutter=slab(pts,250,[0,125,0],X,Z,-Y)
    dims=[(x+8,y,13.5) for y in [-23,23]]+[(x+8*(51-37)/21.3,0,37)]
    holes=union([keys(*p,True) for p in dims])
    return cutter,holes,dims
report={}
def check(v,t):
    mesh=mn.meshFromFacesVerts(t,v)
    conv=mm.getVectorConverters(mesh)
    mr=len(mm.findSelfCollidingEdgeTrisPrecise(mesh,conv.toInt))
    std=len(mm.findSelfCollidingTriangles(mesh))
    ms=pm.MeshSet();ms.add_mesh(pm.Mesh(v,t));ms.compute_selection_by_self_intersections_per_face()
    msbad=ms.current_mesh().selected_face_number()
    if msbad:print(' sample',v[t[ms.current_mesh().face_selection_array()]].mean(axis=1).round(3)[:8])
    return (mr,std,msbad)
def write(body,name,shift=.129):
    path=OUT/(name+'.stl')
    path.parent.mkdir(exist_ok=True,parents=True)
    body=body.as_original().with_precision(0).remove_degenerates().simplify(.002)
    v,t=vec(body)
    # Some voxelized crevices leave tiny enclosed tetrahedral voids. Keep the exterior.
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    e=np.vstack([t[:,[0,1]],t[:,[1,2]]])
    _,labels=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),len(v))),directed=False)
    mask=labels==np.argmax(np.bincount(labels))
    # A finer voxel grid can leave more individual pockets. Only discard
    # isolated sub-voxel shells, never an entire feature or a large cavity.
    if not mask.all():
        islands=np.unique(labels[~mask])
        for label in islands:
            points=v[labels==label]
            assert len(points)<=24 and np.ptp(points,axis=0).max()<.2,(name,label,points[:3])
        print(name,'isolated pockets removed',len(islands))
    v=v[mask];t=(np.cumsum(mask)-1)[t[mask[t[:,0]]]]
    v[:,2]-=shift;v[abs(v[:,2])<.002,2]=0
    np.savez(TMP/(name.split('/')[-1]+'.npz'),v=v.astype('float32'),t=t.astype('int32'))
    tm=trimesh.Trimesh(v,t,process=False)
    tm.export(path)
    # Re-open the STL after float conversion and deduplication, as a slicer would.
    tm=trimesh.load_mesh(path,process=True)
    v=np.asarray(tm.vertices);t=np.asarray(tm.faces)
    collisions=check(v,t)
    dims=tm.extents
    comps=tm.body_count
    bad=int((tm.area_faces<1e-10).sum())
    rep=dict(extents_mm=dims.round(4).tolist(),triangles=len(t),volume_mm3=round(tm.volume,4),closed=bool(tm.is_watertight),outward=bool(tm.is_volume),components=int(comps),area_zero=bad,intersections=collisions,min_z=round(tm.bounds[0,2],7))
    print(name,rep,flush=True)
    report[name]=rep
    assert tm.is_volume and comps==1 and bad==0 and tm.bounds[0,2]==0 and not any(collisions)
    return tm
def make_variant(base,wide):
    name='Jar' if wide else 'Vial'
    m=spacing(base,wide)
    write(m,name+'/'+name+'-Full')
    probes=[(x,0,20,49.01) for x in [-80,-37,6,49,92]] if wide else [((a+b)/2,y,10.5,54.08) for a,b in zip(RIBS,RIBS[1:]) for y in [-11,11]]
    columns=union([M.cylinder(130,r,r,96).translate((x,y,z)) for x,y,r,z in probes])
    print('Container interference', (columns^m).volume())
    assert (columns^m).is_empty()
    a,ca,pts=joint(-42);b,cb,pt2=joint(42)
    filled=m-union([ca,cb])
    pinset=union([keys(*p,False) for p in pts+pt2])
    print('Keys interference',(pinset^filled).volume())
    assert (pinset^filled).is_empty()
    left,right=filled.split(a)
    middle,right=right.split(b)
    print('joint sum delta',sum(p.volume() for p in [left,middle,right])-filled.volume())
    for part,label in zip((left,middle,right),('A-Bow','B-Center','C-Stern')):
        write(part,name+'/Small-bed/'+name+'-'+label)
if __name__=='__main__':
    base=blank()
    if '--blank' not in sys.argv:
        write(keys(0,0,0,False),'Joiner-print-six',-4.14*sqrt(3)/2)
        make_variant(base,False)
        make_variant(base,True)
        json.dump(report,open(TMP/'stats.json','w'),indent=2)
