"""Parametric carving tools. One model unit equals one mm."""
import numpy as np, manifold3d as md, mapbox_earcut as ear
from scipy.interpolate import CubicSpline, PchipInterpolator, CubicHermiteSpline
from math import sin,cos,pi,radians,sqrt,atan2
from pathlib import Path
from collections import defaultdict
from dataclasses import dataclass
from contextlib import contextmanager
from contextvars import ContextVar

# Only the second edition opts into fine curves. Keep fit surfaces and the
# six-sided registration keys independent of the artwork's sampling density.
_fine=ContextVar('fine_curves',default=False)
fine=_fine.get
@contextmanager
def fine_curves():
    token=_fine.set(True)
    try:
        yield
    finally:
        _fine.reset(token)

M=md.Manifold
A=lambda p:np.array(p,dtype=float)
Z=A([0,0,1]);Y=A([0,1,0]);X=A([1,0,0])
def unit(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True)
def turn(v,d):
    a = radians(d)
    return A([cos(a)*v[0]-sin(a)*v[1],sin(a)*v[0]+cos(a)*v[1],v[2]])
def union(parts):
    return M.batch_boolean(parts,md.OpType.Add)
def vec(m):
    mm=m.to_mesh64()
    return np.asarray(mm.vert_properties)[:,:3].copy(),mm.tri_verts.astype(np.int32)
def poly(v,t):
    v=np.ascontiguousarray(v,dtype='float64');t=np.ascontiguousarray(t,dtype='uint64')
    abc=v[t]-v.mean(axis=0)
    if (np.cross(abc[:,0],abc[:,1])*abc[:,2]).sum()<0:t=t[:,::-1].copy()
    m=M(md.Mesh64(v,t))
    if m.status()!=md.Error.NoError: raise ValueError(('Mesh',m.status(),v[0]))
    return m
def cap(v):
    _,_,vt=np.linalg.svd(v-v.mean(axis=0),full_matrices=False)
    p=np.ascontiguousarray(v@vt[:2].T)
    t=ear.triangulate_float64(p,np.array([len(v)],dtype='uint32')).astype(int).reshape(-1,3)
    if np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))<0:t=t[:,::-1]
    if len(t)!=len(v)-2:raise ValueError(('Bad cap',len(t),len(v),v))
    return t
def loft(rings,loop=False):
    v=A(rings); k,n,_=v.shape
    a=np.arange((k-int(not loop))*n)
    b=a//n*n+(a+1)%n;c=(a+n)%(k*n);d=(b+n)%(k*n)
    t=np.vstack([np.stack([a,b,d],axis=1),np.stack([a,d,c],axis=1)])
    if not loop:t=np.vstack([t,cap(v[0])[:,::-1],cap(v[-1])+n*(k-1)])
    return poly(v.reshape(-1,3),t)
def roundrect(w,h,r):
    r=min(w*.92,h*.92,r)
    if fine():
        arcs=[]
        for i,(x,y) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            a=np.linspace(i*pi/2,(i+1)*pi/2,7)
            arcs.append(np.c_[x*(w-r)+r*np.cos(a),y*(h-r)+r*np.sin(a)])
        return np.vstack(arcs)
    return A([(w-r,h),(-w+r,h),(-w,h-r),(-w,-h+r),(-w+r,-h),(w-r,-h),(w,-h+r),(w,h-r)])

def eased(points,amount=.35,steps=4,closed=True):
    """Round successive corners with tangent quadratic arcs, retaining straight runs."""
    a=A(points)
    if not fine():return a
    run=range(len(a)) if closed else range(1,len(a)-1)
    rings=[] if closed else [a[0]]
    for i in run:
        p=a[i]
        before=p+amount*(a[i-1]-p)
        after=p+amount*(a[(i+1)%len(a)]-p)
        for t in np.linspace(0,1,steps+1):
            rings.append((1-t)**2*before+2*t*(1-t)*p+t*t*after)
    if not closed:rings.append(a[-1])
    return A(rings)
def oval(n,exp=1,phase=0):
    a=np.arange(n)*2*pi/n+phase
    v=np.stack([np.cos(a),np.sin(a)],axis=-1)
    return np.sign(v)*abs(v)**exp
def basis(m,center,u=X,v=Y,w=Z):
    return m.transform(np.stack([u,v,w,center],axis=1))
def ell(c,r,n=20,axes=None):
    if fine():n=max(32,n*2)
    m=M.sphere(1,n).scale(r)
    return m.translate(c) if axes is None else basis(m,c,*axes)
def interp(knots,N=4,method='cat'):
    a=A(knots)
    if N<=1:return a
    t=np.arange(len(a))
    if method=='cat':f=CubicHermiteSpline(t,a,np.gradient(a,axis=0))
    elif method=='pchip':f=PchipInterpolator(t,a)
    else:f=CubicSpline(t,a,bc_type='natural')
    return f(np.linspace(0,len(a)-1,(len(a)-1)*N+1))
def tube(knots,guide=Y,n=12,sub=3,exp=1,profile=None,phase=0,method='cat'):
    """Stations x,y,z, half-width parallel to guide, half-height perpendicular."""
    if fine():
        n=max(28,n*3)
        if sub>1:sub*=2
    q=interp(knots,sub,method)
    p=q[:,:3]; u=unit(np.gradient(p,axis=0))
    w=unit(np.cross(u,guide));v=unit(np.cross(w,u))
    ab=oval(n,exp,phase) if profile is None else A(profile)
    return loft(p[:,None,:]+(q[:,3,None]*v)[:,None,:]*ab[None,:,0,None]+(q[:,-1,None]*w)[:,None,:]*ab[None,:,1,None])
def rod(a,b,r1,r2=None,n=12):
    a=A(a);b=A(b);u=unit(b-a);v=unit(np.cross(u,Y if abs(u[1])<.95 else X));w=np.cross(u,v)
    return basis(M.cylinder(np.linalg.norm(b-a),r1,r1 if r2==None else r2,n),a,v,w,u)
def lathe(prof,center,u,v,w,n=48):
    s=md.CrossSection([A(prof)])
    return basis(M.revolve(s,n),center,u,v,w)
def slab(pts,h,c,u=X,v=Y,w=Z,b=.0):
    s=md.CrossSection([A(pts)])
    if b>0:s=s.offset(-b,md.JoinType.Round).offset(b,md.JoinType.Round)
    return basis(M.extrude(s,h),c,u,v,w)
def section_x(knots,n=16,sub=3,exp=.8):
    # x, half width, bottom, top, y offset (optional)
    if fine():
        n*=3
        sub*=2
    ab=oval(n,exp)
    return loft([[[x,(q[0] if q else 0)+a*w,(lo+hi)/2+b*(hi-lo)/2] for a,b in ab] for x,w,lo,hi,*q in interp(knots,sub,'pchip')])
@dataclass
class Piece:
    group:str
    name:str
    color:str
    body:object
    smooth:bool
parts=[]
def put(group,name,color,m,smooth=False):
    if m.is_empty() or m.status()!=md.Error.NoError or m.volume()<0.0001:raise ValueError((group,name,m.status(),m.volume()))
    parts.append(Piece(group,name,color,m.as_original(),smooth))
    return m
def both(group,name,color,m,smooth=False):
    put(group,name+' • R',color,m,smooth)
    put(group,name+' • L',color,m.mirror(Y),smooth)
