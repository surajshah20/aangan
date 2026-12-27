"""Aangan: a tower where every home keeps its own open courtyard. x east, y north, z up, metres."""
from kit import *
import sys,os
FH=3.5;NF=20;GH=6.6;HX,HY=14.,10.;NX,NY=6.6,6.;OUT=1.7
OFF=[(0,0),(2.6,-1.6),(-2.4,1.2),(1.8,1.8),(-1.2,-1.4)]
BL=[0]*5+[1]*4+[2]*4+[3]*4+[4]*3      # five blocks; every other one is turned a quarter
TURN=(0,1,0,1,0)
def block(f):return BL[f]
def zf(f):return GH+f*FH
def yard(f):
    """which corners hold a courtyard on this floor: (sx,sy)"""
    return ((1,-1),(-1,1)) if f%2==0 else ((1,1),(-1,-1))
CORN=((1,-1),(1,1),(-1,1),(-1,-1))
def plate(f):return 0,0
def placed(f,x,y):
    o=OFF[block(f)];return (o[0]-y,o[1]+x) if TURN[block(f)] else (o[0]+x,o[1]+y)
def moved(f,fn,plants,trees):
    """build one storey at the origin, then set it on its block"""
    keep=dict(B);B.clear();P,TR=[],[];fn(P,TR);new=dict(B);B.clear();B.update(keep);t=TURN[block(f)]
    for m,(v,fc,u) in new.items():
        V,Fc,U=B.setdefault(m,([],[],[]));i=len(V);V+=[placed(f,a,b)+(c,) for a,b,c in v];Fc+=[tuple(q+i for q in w) for w in fc];U+=u
    for q in P:plants.append((q[0],placed(f,q[1][0],q[1][1])+(q[1][2],),q[2])+((q[3]+t*math.pi/2,) if len(q)>3 else ()))
    for a,b,z,h in TR:trees.append(placed(f,a,b)+(z,h))
def strip(m,x0,y0,x1,y1,z0,z1,skip=''):box(m,min(x0,x1),min(y0,y1),z0,max(x0,x1),max(y0,y1),z1,skip)
def slab(f,R,plants):
    ox,oy=plate(f);z=zf(f);yd=yard(f)
    ax,ay=HX-NX,HY-NY
    # cross-shaped plate: full width band, full depth band
    def deck(x0,y0,x1,y1):
        box('conc',x0,y0,z-.34,x1,y1,z-.03,'b');box('soffit',x0+.06,y0+.06,z-.36,x1-.06,y1-.06,z-.335);box('deck',x0+.02,y0+.02,z-.03,x1-.02,y1-.02,z)
        for a in((x0+.5,y0+.5,x1-.5,y0+.54),(x0+.5,y1-.54,x1-.5,y1-.5),(x0+.5,y0+.54,x0+.54,y1-.54),(x1-.54,y0+.54,x1-.5,y1-.54)):box('line',a[0],a[1],z-.375,a[2],a[3],z-.36)
    deck(ox-HX-OUT,oy-ay,ox+HX+OUT,oy+ay);deck(ox-ax,oy+ay,ox+ax,oy+HY+OUT);deck(ox-ax,oy-HY-OUT,ox+ax,oy-ay)
    for sx,sy in yd:
        x0,x1=ox+sx*ax,ox+sx*(HX+OUT+.5);y0,y1=oy+sy*ay,oy+sy*(HY+OUT+.5);deck(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
def rail(x0,y0,x1,y1,z,R,plants,green=1.):
    """slab edge: a planter trough, glass above it, plants spilling over"""
    L=math.hypot(x1-x0,y1-y0);hor=abs(x1-x0)>abs(y1-y0)
    a,b=(min(x0,x1),max(x0,x1)) if hor else (min(y0,y1),max(y0,y1))
    p=a
    while p<b-.5:
        l=min(b-p,R.choice((2.4,3.6,4.8,6.)));g=R.random()<green
        def bx(m,u0,u1,w0,w1,z0,z1):box(m,u0,y0+w0,z0,u1,y0+w1,z1) if hor else box(m,x0+w0,u0,z0,x0+w1,u1,z1)
        if g:
            bx('conc',p+.03,p+l-.03,-.32,.32,z,z+.5);bx('soil',p+.1,p+l-.1,-.25,.25,z+.5,z+.52)
            u=p+.25
            while u<p+l-.2:
                q=(u,y0+R.uniform(-.12,.12),z+.48) if hor else (x0+R.uniform(-.12,.12),u,z+.48);plants.append((R.choice(('shrub','shrub','fern','grass','flower')),q,R.uniform(.5,1.15)));u+=R.uniform(.35,.7)
            u=p+.6
            while u<p+l-.5:
                if R.random()<.8:plants.append(('vine',((u,y0,z+.5) if hor else (x0,u,z+.5)),R.uniform(.7,1.5),0 if hor else math.pi/2))
                u+=R.uniform(.7,1.3)
        bx('gl',p+.02,p+l-.02,-.012,.012,z+(.5 if g else .02),z+1.1);bx('bronze',p,p+l,-.025,.025,z+1.1,z+1.14);p+=l
SHOW=None;BARE=None;ROOF=[]
def facade(x0,y0,x1,y1,z,h,R,n,lit,clean=False):
    """glass wall with deep timber fins; some bays are brick with a tall window"""
    hor=abs(x1-x0)>abs(y1-y0);a,b=(min(x0,x1),max(x0,x1)) if hor else (min(y0,y1),max(y0,y1));k=max(1,round((b-a)/(2.2 if clean else 1.6)));w=(b-a)/k
    def bx(m,u0,u1,w0,w1,z0,z1):
        c0,c1=sorted((n*w0,n*w1));(box(m,u0,y0+c0,z0,u1,y0+c1,z1) if hor else box(m,x0+c0,u0,z0,x0+c1,u1,z1))
    bx('bronze',a,b,-.06,.06,z,z+.08);bx('bronze',a,b,-.06,.06,z+h-.12,z+h);i=0
    while i<k:
        u=a+i*w;r=1 if clean else R.random()
        if r<.17 and k>3:
            bx('brick',u,u+w,-.2,.16,z,z+h);i+=1;continue
        if r<.3 and k>3:
            for q in range(9):bx('fin',u+q*w/9+.03,u+q*w/9+.09,.05,.2,z+.02,z+h-.02)
        bx('gl',u,u+w,-.01,.01,z+.06,z+h-.1);bx('bronze',u-.035,u+.035,-.09,.12,z,z+h)
        if not clean and R.random()<.42:
            c=w*R.choice((.35,.5,1))
            if hor:curt(u+.05,u+c,y0-n*.35,z+.05,z+h-.12,True,R)
            else:curt(u+.05,u+c,x0-n*.35,z+.05,z+h-.12,False,R)
        i+=1
    bx('bronze',b-.035,b+.035,-.09,.12,z,z+h)
def curt(a,b,c,z0,z1,hor,R):
    n=max(6,int((b-a)/.07));p=[(a+(b-a)*i/n,c+.045*math.sin(i*1.35)) for i in range(n+1)]
    for (u,v),(s,t) in zip(p,p[1:]):quad('sheer',[(u,v,z0),(s,t,z0),(s,t,z1),(u,v,z1)] if hor else [(v,u,z0),(t,s,z0),(t,s,z1),(v,u,z1)])
def storey(f,R,plants,trees,lit):
    ox,oy=plate(f);z=zf(f);h=FH-.36;ax,ay=HX-NX,HY-NY;slab(f,R,plants);yd=yard(f);nx=plate(f+1) if f<NF-1 else (ox,oy)
    # core and inner walls, so the rooms have depth
    box('brick',ox-3.4,oy-2.4,z,ox+3.4,oy+2.4,z+h);box('white',ox-.1,oy-HY+.4,z,ox+.1,oy-2.4,z+h);box('white',ox-.1,oy+2.4,z,ox+.1,oy+HY-.4,z+h)
    for s in(-1,1):
        q=ox+s*3.42;strip('panel',q,oy-2.4,q+s*.05,oy+2.4,z,z+h)
        if (f,s)!=SHOW and f!=BARE:strip('white',ox+s*(ax+.3),oy-.1,ox+s*3.4,oy+.1,z,z+h)
        if lit(f,s):
            for u,v in((ox+s*(ax-1.5),oy-HY+2),(ox+s*(ax-1.5),oy+HY-2),(ox+s*(HX-2.2),oy),(ox+s*(HX-5),oy+1.6),(ox+s*(HX-5),oy-1.6)):cube('lamp',u,v,z+h-.03,.35,.35,.02)
        if (f,s)==SHOW or f==BARE:continue
        # furniture as simple shapes, only seen through glass
        x=ox+s*(HX-3);box('sofa',x-1.3,oy-2.6,z,x+1.3,oy-1.7,z+.42);box('sofa',x-1.3,oy-2.8,z,x+1.3,oy-2.55,z+.8);box('fin',x-.6,oy-.9,z+.3,x+.6,oy-.2,z+.36);box('art',ox+s*3.5-(.0 if s>0 else .04),oy-1.2,z+1.1,ox+s*3.5+(.04 if s>0 else 0),oy+.8,z+2.2)
        x=ox+s*(ax-2);box('white',x-1,oy+HY-2.6,z+.25,x+1,oy+HY-.7,z+.6);box('throw',x-1.02,oy+HY-2.62,z+.5,x+1.02,oy+HY-1.8,z+.63);box('fin',x-.9,oy-HY+1.4,z+.7,x+.9,oy-HY+2.3,z+.75)
        for c in(-.7,0,.7):box('fin',x+c-.2,oy-HY+.95,z,x+c+.2,oy-HY+1.3,z+.85)
    F=lambda *a:facade(*a[:4],z,h,R,a[4],None,SHOW is not None and SHOW[0]==f and min(a[0],a[2])*SHOW[1]>=5 and abs(a[1])<HY-.1 or SHOW is not None and SHOW[0]==f and a[1]==a[3] and a[1]>=HY-.1 or f==BARE and a[4] is not None)
    if f==BARE:
        def F(*a):
            # use up the same random numbers as the furnished tower does, then build the clear glass, so the planters stay where they were
            keep=dict(B);B.clear();facade(*a[:4],z,h,R,a[4],None);B.clear();B.update(keep);facade(*a[:4],z,h,random.Random(1),a[4],None,True)
    for s in(-1,1):
        F(ox+s*HX,oy-ay,ox+s*HX,oy+ay,s)                      # ends, east and west
        F(ox-ax,oy+s*HY,ox+ax,oy+s*HY,s)                      # long sides
        for t in(-1,1):
            F(ox+s*ax,oy+t*ay,ox+s*HX,oy+t*ay,t);F(ox+s*ax,oy+t*ay,ox+s*ax,oy+t*HY,s)   # the walls round each courtyard
        rail(ox+s*(HX+OUT-.32),oy-ay,ox+s*(HX+OUT-.32),oy+ay,z,R,plants,.75);rail(ox-ax,oy+s*(HY+OUT-.32),ox+ax,oy+s*(HY+OUT-.32),z,R,plants,.7)
    for sx,sy in yd:
        X=ox+sx*(HX+OUT+.18);Y=oy+sy*(HY+OUT+.18);xa,ya=ox+sx*ax,oy+sy*ay;rail(X,ya,X,Y,z,R,plants,1);rail(xa,Y,X,Y,z,R,plants,1)
        strip('paver',xa,ya,X-sx*.3,Y-sy*.3,z,z+.03)
        tx,ty=ox+sx*(ax+NX*.62),oy+sy*(ay+NY*.62);strip('conc',tx-1.15,ty-1.15,tx+1.15,ty+1.15,z,z+.5);strip('soil',tx-1.02,ty-1.02,tx+1.02,ty+1.02,z+.5,z+.52);trees.append((tx,ty,z+.45,R.uniform(5.2,6.6)))
        for _ in range(7):plants.append(('fern' if R.random()<.5 else 'grass',(tx+R.uniform(-.85,.85),ty+R.uniform(-.85,.85),z+.48),R.uniform(.4,.7)))
        cx,cy=xa+sx*1.9,ya+sy*1.5;box('fin',cx-.9,cy-.35,z+.38,cx+.9,cy+.35,z+.44)
        for c in(-.8,.72):box('fin',cx+c,cy-.3,z,cx+c+.08,cy+.3,z+.38)
        # slim post carrying the slab two floors up
        strip('bronze',ox+sx*(HX+.9)-.09,oy+sy*(HY+.9)-.09,ox+sx*(HX+.9)+.09,oy+sy*(HY+.9)+.09,z,z+2*FH-.36 if f<NF-2 and block(f)==block(f+2) else z+h)
def top(f,plants):
    """where one block ends and the next turns, the arms left uncovered get a planted roof. Built with the storey above, so it leaves with it."""
    if f>=NF-1 or block(f)==block(f+1):return False
    R=random.Random(100+f);z=zf(f+1);ax,ay=HX-NX,HY-NY;E=.55;px,py=OFF[block(f)];nx,ny=OFF[block(f+1)]
    def covered(x,y,m):
        """is this spot under the storey above, courtyards included"""
        gx,gy=placed(f,x,y);gx-=nx;gy-=ny;u,v=(gy,-gx) if TURN[block(f+1)] else (gx,gy);u,v=abs(u),abs(v);W=OUT+m
        if u<HX+W and v<ay+m or u<ax+m and v<HY+W:return True
        gu,gv=(gy,-gx) if TURN[block(f+1)] else (gx,gy)
        return any(0<gu*a and 0<gv*b and ax-m<gu*a<HX+W+.5 and ay-m<gv*b<HY+W+.5 for a,b in yard(f+1))
    for x0,y0,x1,y1 in((-HX-E,-ay-E,HX+E,ay+E),(-ax-E,ay+E,ax+E,HY+E),(-ax-E,-HY-E,ax+E,-ay-E)):
        box('conc',x0,y0,z-.335,x1,y1,z-.04);box('soffit',x0+.06,y0+.06,z-.355,x1-.06,y1-.06,z-.334)
    inside=lambda x,y,m:abs(x)<HX+E-m and abs(y)<ay+E-m or abs(x)<ax+E-m and abs(y)<HY+E-m
    n=.25;nxs=int((HX+E)/n)+1;nys=int((HY+E)/n)+1
    for i in range(-nxs,nxs):
        for j in range(-nys,nys):
            x,y=(i+.5)*n,(j+.5)*n
            if not inside(x,y,0) or covered(x,y,.12):continue
            edge=not inside(x,y,.25);box('conc' if edge else 'soil',i*n,j*n,z-.05,(i+1)*n,(j+1)*n,z+(.34 if edge else .16),'b')
            if edge:
                if R.random()<.09:plants.append(('vine',(x,y,z+.34),R.uniform(.5,1.),0 if abs(abs(y)-(ay+E))<.3 or abs(abs(y)-(HY+E))<.3 else math.pi/2))
            elif R.random()<.24:plants.append((R.choice(('grass','grass','fern','shrub','flower')),(x,y,z+.14),R.uniform(.5,1.05)))
    return True
def cube(m,x,y,z,a,b,c):box(m,x-a,y-b,z-c,x+a,y+b,z+c)
def crown(R,plants,trees):
    ox,oy=plate(NF-1);z=zf(NF);ax,ay=HX-NX,HY-NY
    box('conc',ox-HX-OUT,oy-ay-.6,z-.34,ox+HX+OUT,oy+ay+.6,z);box('conc',ox-ax-.6,oy-HY-OUT,z-.34,ox+ax+.6,oy+HY+OUT,z);box('soffit',ox-HX-OUT+.1,oy-ay-.5,z-.37,ox+HX+OUT-.1,oy+ay+.5,z-.34);box('soffit',ox-ax-.5,oy-HY-OUT+.1,z-.37,ox+ax+.5,oy+HY+OUT-.1,z-.34)
    rail(ox-ax,oy-HY-OUT+.3,ox+ax,oy-HY-OUT+.3,z,R,plants,1);rail(ox-ax,oy+HY+OUT-.3,ox+ax,oy+HY+OUT-.3,z,R,plants,1);rail(ox-HX-OUT+.3,oy-ay,ox-HX-OUT+.3,oy+ay,z,R,plants,1);rail(ox+HX+OUT-.3,oy-ay,ox+HX+OUT-.3,oy+ay,z,R,plants,1)
    # roof pavilion under two sheltering timber eaves
    box('brick',ox-3.4,oy-2.4,z,ox+3.4,oy+2.4,z+3.4)
    for s in(-1,1):facade(ox-6,oy+s*4.4,ox+6,oy+s*4.4,z,3.2,R,s,None);facade(ox+s*6,oy-4.4,ox+s*6,oy+4.4,z,3.2,R,s,None)
    for i,(a,b,c) in enumerate(((9.2,7.2,3.3),(5.2,4,6.6))):
        zz=z+c;box('soffit',ox-a,oy-b,zz,ox+a,oy+b,zz+.12);box('bronze',ox-a-.05,oy-b-.05,zz+.12,ox+a+.05,oy+b+.05,zz+.34);n=int(a*2/.45)
        for k in range(n+1):
            u=ox-a+k*2*a/n;box('fin',u-.05,oy-b-.45,zz-.18,u+.05,oy+b+.45,zz)
    for s in(-1,1):facade(ox-3.4,oy+s*2.4,ox+3.4,oy+s*2.4,z+3.65,2.9,R,s,None);facade(ox+s*3.4,oy-2.4,ox+s*3.4,oy+2.4,z+3.65,2.9,R,s,None)
    for x,y in((-11,0),(11.4,1),(0,-9),(4,9),(-5,-8.6)):trees.append((ox+x,oy+y,z,R.uniform(4,5.6)))
    for _ in range(90):
        x,y=R.uniform(-13,13),R.uniform(-9,9)
        if (abs(x)<9 and abs(y)<7) or (abs(x)>ax and abs(y)>ay):continue
        plants.append((R.choice(('shrub','grass','fern')),(ox+x,oy+y,z),R.uniform(.6,1.3)))
def base(R,plants,trees):
    """arrival: a stone plinth, a tall open lobby, water beside the path"""
    box('stone',-24,-19,-7,26,17,-.05);box('stonef',-23.8,-18.8,-.05,25.8,16.8,0)
    box('brick',-3.6,-2.6,0,3.6,2.6,GH);
    for x in(-12,-7,7,12):
        for y in(-8.5,8.5):box('conc',x-.4,y-.4,0,x+.4,y+.4,GH-.5)
    for s in(-1,1):facade(-10,s*6.6,10,s*6.6,0,GH-.4,R,s,None);facade(s*10,-6.6,s*10,6.6,0,GH-.4,R,s,None)
    for x in(-8,-5,5,8):
        for y in(-4.5,0,4.5):cube('lamp',x,y,GH-.45,.3,.3,.02)
    box('conc',-15.5,-13,GH-.75,15.5,12,GH-.3);box('soffit',-15.3,-12.8,GH-.78,15.3,11.8,GH-.75)
    # the two lobby roof corners the first floor leaves open: planted beds, with their own random numbers
    Q=random.Random(77)
    for x0,x1,y0,y1 in((-14.6,-8.,-12.1,-4.7),(8.,14.6,4.7,11.1)):
        box('soil',x0,y0,GH-.31,x1,y1,GH-.22)
        for _ in range(150):ROOF.append((Q.choice(('grass','grass','fern','shrub','flower')),(Q.uniform(x0+.2,x1-.2),Q.uniform(y0+.2,y1-.2),GH-.24),Q.uniform(.45,1.1)))
    for s,y in((-1,-12.6),(1,11.6)):rail(-15.2,y,15.2,y,GH-.3,R,plants,1)
    for s in(-1,1):rail(s*15.1,-12.4,s*15.1,11.4,GH-.3,R,plants,1)
    box('waterb',-22,-17.5,-.35,-6,-10,-.3);box('stone',-22.2,-17.7,-.05,-5.8,-17.5,.12);box('stone',-22.2,-10,-.05,-5.8,-9.8,.12);box('stone',-22.2,-17.7,-.05,-22,-9.8,.12);box('stone',-6,-17.7,-.05,-5.8,-9.8,.12);quad('pool',[(-22,-17.5,.06),(-6,-17.5,.06),(-6,-10,.06),(-22,-10,.06)])
    for i in range(6):box('stone',-4.5,-19-.42*(i+1),-7,6.5,-19-.42*i,-.17*(i+1))
    for x,y,h in((17.5,-14.5,8),(21.5,-7,9.5),(22,5,8.5),(18,13,9),(-20,12.5,9),(-21,3,8),(-12,14.5,7.5),(12,-16.5,6.5)):
        box('soil',x-1.5,y-1.5,0,x+1.5,y+1.5,.03);trees.append((x,y,0,h))
    for _ in range(260):
        x,y=R.uniform(13,25),R.uniform(-18,16)
        if R.random()<.35:x=-R.uniform(17,23);y=R.uniform(-8,16)
        plants.append((R.choice(('shrub','grass','fern','flower','grass')),(x,y,0),R.uniform(.5,1.4)))
