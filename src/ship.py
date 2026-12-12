from forms import *
HULL='01   /   Clinker hull'
DECK='02   /   Spice bays'
GEAR='03   /   Oars'
BUCK='04   /   Shields'
FLOOR=54
RIBS=[-102,-74,-46,-18,18,46,74,102]
# x, half-beam at gunwale, keel line, sheer line, height of solid deck
ST=A([[-148,2.3,69,86,85.8],[-144,5.2,53,86,85.5],[-138,9.3,41,86,85.2],[-133,14,33,83,81],[-127,19,26,76,71],[-120,23.7,20,71.7,60],
      [-111,28.4,16,69.1,54],[-102,30.8,13,67.9,54],[-84,33.4,11,66.2,54],[-56,35.7,9,65,54],[-28,37.1,8,64.4,54],[0,37.5,8,64.2,54],
      [28,37.2,8,64.4,54],[56,36,9,65.1,54],[84,33.6,10,66.3,54],[102,30.8,12,67.9,54],[112,27.9,15,69.9,54],[121,24,20,73.8,58],[130,18.6,27,80.5,69],[137,13,36,90,82],[142,8.4,46,101,97],[145,5.1,55,111,110],[147,2.7,64,114,113.7]])
shape=PchipInterpolator(ST[:,0],ST[:,1:])
def hull():
    xlist=np.unique(np.r_[np.arange(-148,147,.75 if fine() else 2.25),ST[:,0]])
    stations=shape(xlist)
    zeta=[0,.13,.31,.51,.71,.90,1]
    breadth=[.21,.53,.746,.87,.947,.988,1]
    def side(w,lo,hi,deck):
        return A([(w*b,lo+(hi-lo)*a) for a,b in zip(zeta,breadth)]+[(w*.97,hi+.15),(w*.86,hi+.15),(w*.835,hi),(w*.82,deck)])
    rings=[]
    for x,q in zip(xlist,stations):
        s=side(*q)
        rings.append([[x,y,z] for y,z in np.vstack([s,s[::-1]*[-1,1]])])
    put(HULL,'Body • recessed deck','oak',loft(rings),True)
    for k in range(6):
        rr=[]
        for x,(w,lo,hi,deck) in zip(xlist,stations):
            z0=lo+(hi-lo)*zeta[k];z1=lo+(hi-lo)*zeta[k+1];y0=w*breadth[k];y1=w*breadth[k+1]
            trim=min(1,w/12); b=.49*trim
            lift=1.85*trim if k!=5 else 2.38*trim
            a=(y1-y0)/(z1-z0)
            profile=[(y0-.92,z0+.8*b),(y0+.35*lift+b*a,z0+b),(y0+.95*lift+2*b*a,z0+2*b),(y1+lift-2*b*a,z1-2*b),(y1+.77*lift-.6*b*a,z1-.6*b),(y1-.86,z1-.6*b)]
            rr.append([[x,y,z] for y,z in eased(profile,.22,3)])
        both(HULL,'Swept strake %02d'%(k+1),['oak2','oak1','oak3','oak1','oak2','oak1'][k],loft(rr),True)
    rr=[]
    for x,(w,lo,hi,deck) in zip(xlist,stations):
        b=min(1,w/12)
        profile=[(w*.82,hi-1.8),(w+1.4*b,hi-1.8),(w+2.1*b,hi-.84),(w+2.1*b,hi+.27),(w+1.28*b,hi+1.04),(w*.85,hi+1.04),(w*.81,hi+.46)]
        rr.append([[x,y,z] for y,z in eased(profile,.36,4)])
    both(HULL,'Rolled cap rail','oak4',loft(rr),True)
    # Pale cutwaters inset in dark wood. The scroll turns back on itself.
    bow=[(-95,0,12,5,4),(-114,0,16,5.7,5.5),(-130,0,26,6,5.8),(-142,0,39,6.1,6),(-149.5,0,54,6.1,5.6),(-151.5,0,69,6.1,5.4),(-149.8,0,83,5.9,5.1),(-145,0,96,5.7,4.7),(-140,0,109,5.1,4.3),(-137,0,124,5.1,4.8),(-137,0,135,5.1,4.2)]
    put(HULL,'Ivory stem • breast','pearl',tube(bow,n=10,sub=4,exp=.68,phase=pi/10))
    curl=[(102,0,13,4.8,4.4),(124,0,21,5.3,5.8),(139,0,35,5.1,6.4),(149,0,55,4.9,6.7),(152,0,75,4.6,6.5),(150,0,93,4.4,6.2),(147.8,0,107,4.1,5.6),(149.4,0,116,4,5.55),(155,0,122,4,5.35),(162,0,123,4,4.9),(167.2,0,119,3.9,4.5),(167.8,0,113.2,3.9,4.1),(164.2,0,109.9,3.9,3.95),(160.7,0,111.2,3.6,3.25),(160.2,0,113.4,3.15,2.2)]
    put(HULL,'Fiddlehead • carved stern','oak1',tube(curl,n=12,sub=5,exp=.6),True)
    inset=A(curl);inset[:,1]=inset[:,3]-.24;inset[:,3]=.99;inset[:,4]*=.61
    if fine():inset[-3:,4]*=[.91,.69,.72]
    inset[:,0]-=np.gradient(inset[:,2])*0.011
    both(HULL,'Fiddlehead • ivory inlay','pearl',tube(inset,n=10,sub=5,exp=.75),True)
    # Stem joins the throat and ties the planks into one swept neck.
    put(HULL,'Prow bolster','oak2',tube([(-126,0,42,12,13),(-139,0,62,11,11),(-140,0,81,10.5,10),(-134,0,100,8,9)],n=20,exp=.8),True)
    for j,x in enumerate(RIBS):
        w,_,z,_=shape(x)
        h=z+1.31; yw=w*.82
        q=[(0,60.0),(.40*yw,60),(.46*yw,60.6),(.52*yw,63.4),(.61*yw,64),(.75*yw,64),(.81*yw,h),(.99*yw,h),(yw+1,h-.4)]
        rings=[]
        arch=[(-y,t) for y,t in q[:0:-1]]+q
        for y,t in eased(arch,.19,3,closed=False):
            bot=53.26;hw=2.8
            if fine():
                a=np.linspace(0,pi/2,7)
                top=np.c_[hw-.59+.59*np.cos(a),t-.59+.59*np.sin(a)]
                profile=np.vstack([[(-hw,bot),(hw,bot)],top,top[::-1]*[-1,1]])
            else:
                profile=[(-hw,bot),(hw,bot),(hw,t-.59),(hw-.59,t),(-hw+.59,t),(-hw,t-.59)]
            rings.append([[x+a,y,b] for a,b in profile])
        put(DECK,'Saddle rib %02d'%(j+1),'honey',loft(rings))
    # Pegged plank ends stagger fore and aft. Rivets sit just proud of the lap.
    for k in (2,3,4):
        for x in (-125+(k%2)*11,117+(k%2)*11):
            w,lo,hi,d=shape(x);a=.62
            z=lo+(hi-lo)*(zeta[k]+a*(zeta[k+1]-zeta[k]))
            y=w*(breadth[k]+a*(breadth[k+1]-breadth[k]))+1.75
            both(HULL,'Clench nail','bronze',ell((x,y,z),(.93,.83,.93),12))
def gear():
    for j,x in enumerate(np.arange(-84.,85,28)):
        w,lo,z,d=shape(x);s=float(shape.derivative()(x)[0])
        u=unit(A([1,s,0]));v=unit(A([-s,1,0]))
        base=A([x,w+1.0,z-1.1]); lab='%02d  '%(j+1)
        c1,c2,c3=('night','ruby','blackbrass') if j%2==0 else ('plum','lilac','rosegold')
        def piece(title,c,profile,n=48,sm=False):
            if fine():
                # Leave the axis and flat backing intact. Roll the lip and dome.
                dome=title=='Forged boss'
                n=96 if dome else 144
                profile=[profile[0],*eased(profile[1:],.46 if dome else .34,5,closed=False)]
                sm=True
            both(BUCK,lab+title,c,lathe(profile,base,u,Z,v,n),sm)
        piece('Round shield',c1,[(0,-2.6),(11.6,-2.6),(12.75,-1.75),(13.06,-.94),(13.06,2.05),(12.59,2.84),(11.92,3.15),(10.99,3.15),(10.41,2.46),(10.41,1.3),(0,1.3)],48)
        piece('Inlaid roundel',c2,[(0,.9),(10.58,.9),(10.58,1.69),(10.05,2.16),(5,2.55),(0,2.55)],48,True)
        piece('Forged boss',c3,[(0,1.9),(4.92,1.9),(5.06,2.66),(4.83,3.14),(4.22,3.3),(4.05,4.27),(3.48,5.41),(1.96,6.74),(.83,7.05),(0,7.05)],12)
        # Tapered oar with faceted, slightly ridged blade
        root=base-v*4.7-Z*4.8-X*1.5
        tip=A([x+9,68.7-6*(abs(x)/84)**2,30.1+(z-64)*1.32])
        axis=unit(tip-root);cross=unit(np.cross(axis,v+Z*.78))
        if cross[0]<0:cross*=-1
        up=unit(np.cross(cross,axis))
        def profile(seq):
            if fine():seq=interp(seq,5,'pchip')
            return loft([root+(tip-root)*frac+roundrect(hw,hh,b)[:,0,None]*cross+roundrect(hw,hh,b)[:,1,None]*up for frac,hw,hh,b in seq])
        both(GEAR,lab+'Ash loom','honey',profile([(.074,2.8,2.45,.54),(.26,2.62,2.32,.49),(.58,2.49,2.14,.48)]))
        both(GEAR,lab+'Paddle','blade',profile([(.45,2.65,2.16,.46),(.54,4.51,2.16,.76),(.63,5.35,2.06,.83),(.895,5.45,1.89,.85),(.961,4.98,1.79,.84),(1,3.26,1.61,.73),(1.017,1.43,1.48,.68)]))
