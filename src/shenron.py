"""Shenron figurehead, in the original longship's millimeter coordinate system."""
from forms import (A, X, Y, Z, both, cos, ell, fine_curves, interp, loft, np, oval, parts,
                   put, section_x, sin, tube, union, unit)
from dragon import neck
from ship import hull, gear
from sea import sea

NECK = '05   /   Shenron  •  emerald scales'
FACE = '06   /   Shenron  •  mask'
JAWS = '07   /   Shenron  •  mouth'
MANE = '08   /   Shenron  •  mane and antlers'
PALETTE = {
    'jade':'276e3e', 'bamboo':'4a8846', 'scale':'327943', 'pine':'1b5033',
    'mane':'1c5f37', 'whisker':'154d34', 'lozenge':'efbf4a', 'dewlap':'ffe08a',
    'socket':'142419', 'nostril':'0d3023', 'carmine':'7b1022', 'tongue':'c42639',
    'crimson':'d92b20', 'antler':'875136', 'heartwood':'c69362', 'rut':'653821',
    'rubyeye':'ff0614', 'crest':'124731'
}

def throat():
    # Preserve the original prow attachment and the lower courses of scale mail.
    first = len(parts)
    neck()
    pieces = parts[first:]
    del parts[first:]
    for p in pieces:
        if p.name.startswith('Course') and int(p.name[7:9]) > 6:
            continue
        if p.name == 'S-curved neck':
            p.body = p.body.trim_by_plane(-Z, -135.0)
        color = {'amethystD':'pine','amethyst':'jade','iris':'scale',
                 'heather':'bamboo','pearl':'lozenge'}[p.color]
        put(NECK,p.name,color,p.body,p.smooth)
    put(NECK,'Nape','jade',tube([
        (-129,0,112,10.8,10.5),(-128,0,122,11.3,12),
        (-131,0,131,13,13),(-139,0,138,14,13),(-150,0,140,12,11)],
        n=24,sub=5),True)
    both(NECK,'Vermilion edge','crimson',tube([
        (-151.1,4.76,82.4,.91),(-148.5,5.12,91,1.13),
        (-144.39,5.04,101.7,1.11),(-140,5.05,111,1.16),
        (-138.19,5.22,117.8,1.2),(-139.5,6.24,124,1.4)],n=12,sub=5),True)
    for i,(x,z,h) in enumerate([(-122.3,93.5,8.6),(-119.35,102.5,9),
                                 (-116.35,111.3,8.7),(-115.72,120.2,9.1),
                                 (-117,128,9.3),(-121.3,136.1,10.3),
                                 (-128.2,142.1,11.1),(-137.1,147.33,10.36),
                                 (-145.2,149.66,9.95),(-153.6,149.91,8.36)]):
        dx=min(1.,max(.05,(i-3)*.17))
        d=unit(A([1-dx*.76,0,dx]))
        p=A([x,0,z])
        def pt(t,lean,r,w):
            return [*(p+t*d*h+lean*A([d[2],0,-d[0]])),r,w]
        put(NECK,'Dorsal spine %02d'%(i+1),'crest',tube([
            pt(-.43,0,2.61,4.72),pt(.1,.1,2.3,4.1),
            pt(.54,1.5,1.72,2.66),pt(.89,3.59,.96,1.34),
            pt(1,5.06,.68,.71)],n=12,sub=3),True)

def mask():
    skull=section_x([
        (-171.5,5.8,132.4,139.65),(-167,8.71,131.66,142.05),
        (-162.5,11.4,131.92,145.7),(-157.15,13.35,130.42,150.9),
        (-150,14.86,128.3,154.24),(-142,15.64,125.7,154.16),
        (-135,15.65,123.7,152.47),(-128,12.94,123.4,149.31),
        (-122,8.24,124.4,143.64),(-119,4.7,127.2,137.81)],32,4,.83)
    put(FACE,'Cranium','jade',skull,True)
    bridge=section_x([
        (-194.05,3.47,130.21,134.35),(-193.1,7.74,128.99,136.7),
        (-190.75,10.2,128.63,138.94),(-186.16,11.04,128.95,140.46),
        (-181.72,9.6,129.95,139.82),(-178.14,9.22,130.33,139.96),
        (-170.85,9.58,131.19,141.96),(-163.55,10.47,131.91,143.86),
        (-156,12.41,132.9,145.63),(-150,12.36,131.74,146.25)],28,4,.75)
    # Deep paired nostrils, rolled flanges and a central snout ridge.
    normal=unit(A([-.59,.32,.74]))
    u=unit(np.cross(normal,Z));v=unit(np.cross(normal,u))
    c=A([-190.35,5.8,138.39])
    flare=ell(c,[3.74,3.94,2.61],32,(u,v,normal))
    cut=ell(c+normal*1.46,[2.25,2.97,3.43],32,(u,v,normal))
    bridge=union([bridge,flare,flare.mirror(Y)])-cut-cut.mirror(Y)
    put(FACE,'Long muzzle • pierced nose','scale',bridge,True)
    both(FACE,'Nostril floor','nostril',ell(c-normal*1.46,[2,2.3,1.12],24,(u,v,normal)),True)
    both(FACE,'Snarl','bamboo',tube([
        (-192.84,-.16,131.14,1.54,1.66),(-192.62,4.64,131.12,1.86,1.97),(-190,8.9,130.7,1.66,2),
        (-185,10.05,131.31,1.66,2.25),(-176,8.51,132.38,1.95,1.83),
        (-167,9.36,133.88,1.94,1.92),(-159,11.67,134.06,2.28,2.11),
        (-151.16,14.2,133.87,2.36,2.6),(-142.47,15.42,136.25,1.53,1.95)],
        guide=Z,n=16,sub=4),True)
    # Raised rows of small backward-facing scales along the nose and brow.
    for i,(x,z,w) in enumerate([(-185,140.16,3.8),(-180.35,139.82,4.21),(-175.55,140.67,4.32),
                               (-170.44,142.12,4.24),(-165.45,143.66,4.22),(-161.16,145.73,3.7),
                               (-157,150.15,4.25),(-152.15,153.54,4.3),(-147.27,154.09,4.42),
                               (-142.25,154.03,4.37),(-137.4,153.44,4.22),(-132.6,151.55,3.72)]):
        tilt=.23 if i<5 else (.59 if i<7 else (-.29 if i>=9 else .1))
        for j in range(2):
            y=(j+.34*(i%2))*3.72
            if i in (5,6) and j:continue
            if i==0 and j:continue
            top=z-.083*y*y*(.5 if i>=6 else .68)
            ob=tube([(x-3.5,y,top-1.68-2.2*tilt,w*.38,1.41),
                     (x-1.21,y,top-.62-tilt,w*.61,1.58),
                     (x+1.78,y,top-.12+tilt,w*.55,1.53),
                     (x+3.15,y,top+.38+1.84*tilt,w*.17,.84)],n=9,sub=2)
            (both if y else put)(FACE,'Supernasal %d.%d'%(i,j),('jade','scale','bamboo')[(i+j)%3],ob,True)
    # Tile the sides of the muzzle with small pointed plates following its curvature.
    for j in range(3):
        a=.61+j*.39
        for i in range(5):
            x=-183.66+4.01*i+j%2*1.97
            point=A([x,0,134.02+.14*(x+184)])
            direction=A([0,sin(a),cos(a)])
            hit=bridge.ray_cast(point+direction*20,point)[0]
            n=unit(A(hit.normal));c=A(hit.position)
            cross=unit(np.cross(n,X));fwd=unit(np.cross(cross,n))
            rings=[]
            for dx,r,h,t in [(-2.72,.85,.68,-.95),(-1.12,1.97,.97,-.52),
                              (.66,1.84,1.12,-.31),(2.39,.61,.57,.08)]:
                rings.append([c+fwd*dx+cross*b*r+n*(t+h*q) for b,q in oval(32)])
            both(FACE,'Muzzle scale %d.%d'%(i,j),'scale' if (i+j)%3 else 'jade',loft(interp(rings,4,'pchip')),True)
    # The eyes are unbroken red lenses. Their high outer corners make the V in front view.
    out=unit(A([-.574,.815,.135]));a=unit(np.cross(out,Z));b=unit(np.cross(a,out))
    sl=.41;horizontal=a*cos(sl)+b*sin(sl);vertical=b*cos(sl)-a*sin(sl)
    basis=(horizontal,vertical,out)
    center=A([-161.94,11.7,143.01])
    both(FACE,'Eye • recessed surround','socket',ell(center,[7.87,5.65,2.79],36,basis),True)
    both(FACE,'Eye • red lens','rubyeye',ell(center+out*1.15,[6.34,4.37,2.51],44,basis),True)
    both(FACE,'Upper brow','jade',tube([
        (-169.3,2.36,141.03,1.3,1.51),(-167.51,5.76,143.48,3.14,2.73),(-165.33,8.68,145.56,3.6,2.73),
        (-160.62,11.2,149.06,4.37,3.21),(-154.84,12.81,151.74,4.32,3.39),
        (-148,13.34,152.44,3.19,2.86),(-143,13.97,152.59,1.56,1.63)],n=15,sub=4),True)
    both(FACE,'Brow blade','bamboo',tube([
        (-169.83,4.16,141.01,.63,.71),(-168.8,7.38,143.53,1.49,1.72),(-166.57,11.21,144.62,2.15,1.64),
        (-161.64,14.41,147.98,2.74,1.99),(-156.01,15.8,150.22,2.31,1.72),
        (-148.81,16.25,151.21,1.61,1.26),(-143.03,16.37,152.07,.75,.85)],n=12,sub=4),True)
    both(FACE,'Lower eyelid','scale',tube([
        (-168.9,8.59,139.44,1.45,1.55),(-164.31,11.95,137.92,1.92,1.77),
        (-158.89,14.81,139.76,1.9,1.72),(-153.43,15.4,143.99,1.86,2.1),
        (-148.34,15.03,146.77,1.57,1.46),(-142.3,15.17,147.87,.7,.81)],n=14,sub=4),True)
    for i in range(3):
        x=-157+5.08*i;z=136.42+2.31*i
        both(FACE,'Cheek plate %d'%i,'scale' if i!=1 else 'jade',tube([
            (x-5,11.66+i,z-1.46,2.22,1.96),(x,13.71+i*.76,z,2.45,2.51),
            (x+6.47,14.4+i*.8,z+3.4,2.17,2.06),(x+10.47,16.92,z+4.66,.9,.82)],
            n=10,sub=3),True)

def jaws():
    put(JAWS,'Palate','carmine',section_x([
        (-192.32,5.11,128.81,131.4),(-188,9.63,128.36,132.5),
        (-180,8.9,129.52,134.4),(-169,9.13,130.92,135.11),
        (-157,10.61,131.99,136.97),(-147,12.8,127.3,137),
        (-139,12.6,123,134)],24),True)
    put(JAWS,'Lower jaw','lozenge',section_x([
        (-184.31,4.24,107.21,110.65),(-182.72,7.44,104.65,111.46),
        (-180.12,9.24,103.48,111.44),(-176,9.16,103.74,112.26),
        (-168,8.34,107.65,115.79),(-157,9.62,112.74,120.38),
        (-149.71,12.41,115.18,126.62),(-143,14.56,116.37,132.54),
        (-137,13,118,132.44),(-132,8.3,122,131)],28,4,.8),True)
    both(JAWS,'Jowl • lower hinge','lozenge',ell([-142.71,10.8,124.05],[10.07,6.86,9.16],36),True)
    both(JAWS,'Jaw rim','dewlap',tube([
        (-183.02,.02,109.91,1.46,1.35),(-182.49,4.27,109.3,2.27,2.02),(-179.5,8.1,109.85,1.93,2.21),
        (-174,8.31,111.4,1.7,1.98),(-164,7.82,115.2,1.89,1.86),
        (-155,9.41,119.6,1.91,2.3),(-149,12.27,124.61,2.81,2.96),
        (-144,13.97,129.05,2.41,2.76),(-139,14.11,130.19,1.55,1.85)],n=14,sub=4),True)
    put(JAWS,'Lower gums','carmine',section_x([
        (-182.79,4.45,109.69,111.72),(-178.5,8.41,108.72,112.8),(-167,7.45,111.61,117),
        (-155,9.44,117,122.18),(-148,10.81,120,130),(-141,11.61,121,134.33)],24),True)
    put(JAWS,'Raised tongue','tongue',section_x([
        (-180,2.54,111.22,112.97),(-176,5.15,110.64,114.47),
        (-166,5.58,114,118.65),(-158,6.81,116.35,122.68),
        (-150,8.41,120.66,129.65),(-143.2,10.7,123,135)],24),True)
    # Repeated small teeth, with a longer canine near the front of each row.
    for tag,direction,path in [
        ('Maxillary',-1,[(-190.82,4,129.46,4.24),(-188,7,129.4,6.4),(-184.34,8.09,129.74,4.52),
        (-180.61,7.55,130.56,4.44),(-177,7.44,131,4.14),(-173.4,7.5,131.5,4.21),
        (-169.74,7.85,132.17,4.06),(-166,8.34,132.5,3.94),(-162.19,8.95,132.92,4.14),
        (-158.51,9.65,133.06,4.06),(-154.98,10.17,132.78,3.7)]),
        ('Mandibular',1,[(-181.41,3.7,110.81,4.3),(-178.73,6.65,111.14,5.91),(-175.57,6.95,112.46,4.39),
        (-172.32,6.78,113.33,4.23),(-169.03,6.46,114.74,4.15),(-165.79,6.49,116.15,4.28),
        (-162.6,6.75,117.42,4.03),(-159.35,7.36,119,3.81),(-156.13,8.1,120.28,3.72)])]:
        for j,(x,y,z,h) in enumerate(path):
            r=1.82 if j==1 else (1.64 if direction<0 else 1.48)
            slope=.83 if direction<0 else -.85
            both(JAWS,tag+' %02d'%(j+1),'enamel',tube([
                (x,y,z,r),(x+.12*slope,y+.06,z+direction*h*.41,r*.91),
                (x+.48*slope,y+.07,z+direction*h*.76,r*.65),
                (x+slope,y,z+direction*h,.51)],n=12,sub=2),True)
    for x,z,h in [(-191.07,129.89,-4.6),(-181.26,110.67,4.81)]:
        put(JAWS,'Incisor','enamel',tube([(x,0,z,2),(x,0,z+h*.54,1.4),(x+.31,0,z+h,.64)],n=12),True)

def antlers():
    # A blunt cut at each end and short secondary branches give the wood its forked profile.
    for i,path in enumerate([
        [(-145,9.1,149,4.19),(-139,11.2,154.02,4.08),(-130,14.4,159.26,3.79),
         (-119,18.55,164.78,3.47),(-107,23.84,170.78,3.12),(-101.34,26.29,173.48,3.03)],
        [(-129.41,14.45,158.97,2.45),(-125.21,15.12,164.11,2.24),
         (-122.88,15.37,170.91,1.99),(-121.25,15.5,176.11,1.87)],
        [(-118.83,18.47,164.8,2.56),(-113.93,20.35,164.76,2.21),
         (-107.81,23.39,163.92,2),(-102.76,25.44,162.7,1.92)],
        [(-117.84,18.93,165.6,2.21),(-114.05,19.63,170.3,1.94),(-111.04,20.1,176.19,1.73)],
        [(-111.62,21.73,164.49,1.46),(-109.49,22.71,161.69,1.33),(-107.71,23.57,158.86,1.13)]]):
        p=A(path); tip=p[-1,:3];radius=p[-1,3]
        d=unit(tip-p[-2,:3])
        b=np.r_[tip+d*.36,radius*.85]
        branch=tube(np.vstack([p,b]),n=16,sub=3,method='pchip')
        both(MANE,'Antler • beam' if not i else 'Antler • tine %d'%i,'antler',branch,True)
        both(MANE,'End grain %d'%i,'heartwood',tube([[*(tip+d*.18),radius*.77],
            [*(tip+d*.57),radius*.76]],n=16,sub=1),True)
    both(MANE,'Pedicle','jade',tube([(-149,7.74,146.4,5.22),(-144,9.04,150.88,5.68),
        (-141.7,10.05,152.67,5.01)],n=18,sub=3),True)
    # Bark ridges follow the main beams.
    for j,a in enumerate([.11,1.31,2.59,3.97,5.16]):
        s=unit(A([.83,.35,.46]));u=unit(np.cross(s,Y));v=unit(np.cross(s,u))
        offset=u*cos(a)+v*sin(a)
        path=[]
        for x,y,z,r,t in [(-141,10.31,152.66,3.81,.48),(-135,12.64,156.46,3.85,.6),
                         (-127,15.53,160.87,3.59,.51),(-120,18.2,164.19,3.32,.46),
                         (-111,22.03,168.76,3.09,.5),(-103.39,25.4,172.52,2.97,.34)]:
            path.append([*(A([x,y,z])+r*offset),t])
        both(MANE,'Wood grain %d'%j,'antler',tube(path,n=9,sub=3),True)

def crest():
    # Broad, swept tufts wrap around the hinge and fan out toward the nape.
    for i,(x,z,u,w,t,h) in enumerate([
        (-146,146,-118,151,20.53,3.05),(-143,143.2,-111.5,147.41,24.63,3.44),
        (-141.9,139.5,-109.25,142.69,26.52,3.46),(-140.21,136.21,-108.2,136.22,27.6,3.59),
        (-139.33,132.2,-108.11,128.42,27.9,3.62),(-139.35,128.72,-110.26,118.73,28.1,3.64),
        (-139.26,124.91,-114.85,110.66,27.49,3.68),(-139.68,121.33,-120.11,104.64,24.4,3.41),
        (-140.51,119.21,-126.73,101.31,19.74,2.8),(-141.55,117.76,-133.92,103.21,15.58,2.32)]):
        k=1 if i<4 else .84
        path=[(x-2,11.2,z-1.78,3.8,h*.91),(x+2,16.91,z+.62,4.1,h),
              (x+.36*(u-x),t*.89,z+(w-z)*.26+3.12*k,3.77,h*.91),
              (x+.7*(u-x),t,z+(w-z)*.62+3.35*k,2.49,h*.59),
              (u,t*.98,w,.79,.71)]
        if i>=8:
            path=[(x,10.66,z+2,2.8,h),(x+1,14.5,z-1.08,3.03,h),
                  (x+.52*(u-x),t,z-7.33,2.32,h*.74),(u,t*.93,w,.8,.76)]
        both(MANE,'Whisker fan • lock %02d'%(i+1),['mane','jade','pine','scale'][i%4],
             tube(path,guide=Z if i<6 else X,n=12,sub=4,exp=.91),True)
    for i in range(6):
        z=141.3-i*4.66; x=-136.3+i*.12
        both(MANE,'Ruff • second rank %d'%i,'pine' if i%2 else 'mane',tube([
            (x,8.7,z-1.4,4.9,4.16),(x+9,14.45,z+2,4.91,4.36),
            (x+17,17.88,z+.53-i*1.1,3.71,3.37),
            (x+25,18.5,z-2.16-i*2.3,1.46,1.53),(x+28.32,18.11,z-4.17-i*2.96,.73,.76)],
            n=14,sub=3),True)

def whiskers():
    # Long returning curves, with a second anchor on each cheek at the ruff.
    path=[(-185.48,8.83,133.21,2.41),(-188.81,12.17,131.42,2.23),
          (-190.36,16.83,127.64,2.02),(-191.18,22.8,127.92,1.95),
          (-191,28.97,134.11,1.85),(-188.56,34.79,138.42,1.83),
          (-183.83,39.54,137.98,1.82),(-177.52,40.6,130.25,1.83),
          (-169.16,38.08,121.52,1.8),(-160,34.6,117.81,1.85),
          (-149.76,30.54,119.26,1.9),(-139.51,26.14,125.9,2),
          (-131,24.29,131.74,2.13),(-124,27.72,138,2.02),
          (-116.66,33.14,140.33,1.86),(-108.01,38.42,136.55,1.78),
          (-100.01,43.34,126.34,1.56),(-92.31,47.05,117.2,1.33),
          (-85.9,49.71,115.25,1.14),(-82.8,51.65,116.36,.93)]
    both(MANE,'Long whisker','whisker',tube(path,guide=unit(A([.39,-.68,.63])),n=16,sub=6),True)
    both(MANE,'Whisker tip','whisker',ell(path[-1][:3],[1.0]*3,16),True)
    both(MANE,'Whisker root','jade',ell(path[0][:3],[3.46,3.24,3.03],24),True)

def shenron():
    throat()
    mask()
    jaws()
    antlers()
    crest()
    whiskers()

def sculpture():
    parts.clear()
    with fine_curves():
        hull()
        gear()
        shenron()
        sea()
    for p in parts:
        if 'knot' in p.name or 'pierced nose' in p.name:
            p.body=p.body.as_original().simplify(.004)
        p.smooth=True
