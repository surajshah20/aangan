"""The building: open ground floor, six floors, two flats on each. Front faces south (-y)."""
from kit import *
W,D,GH,FH,NF=9.6,5.6,3.7,3.15,6   # half width, half depth, ground height, floor height, floors
T=.24
def living(f,s):
    """living room span for floor f, side s(+1 east): it swaps with the bedroom on alternate floors"""
    a,b=(4.0,9.36) if f%2==0 else (1.6,6.96);return (a,b) if s>0 else (-b,-a)
def bed(f,s):
    a,b=(1.0,3.8) if f%2==0 else (7.16,9.36);return (a,b) if s>0 else (-b,-a)
def rail(x0,x1,y0,y1,z):
    """thin steel balusters and a timber hand rail"""
    if x1-x0>y1-y0:
        n=int((x1-x0)/.11)
        for i in range(n+1):x=x0+(x1-x0)*i/n;box('steel',x-.007,y0+.02,z,x+.007,y0+.034,z+1.02)
        box('wood',x0,y0-.005,z+1.02,x1,y0+.06,z+1.07);box('steel',x0,y0+.01,z+.06,x1,y0+.045,z+.09)
    else:
        n=int((y1-y0)/.11)
        for i in range(n+1):y=y0+(y1-y0)*i/n;box('steel',x0+.02,y-.007,z,x0+.034,y+.007,z+1.02)
        box('wood',x0-.005,y0,z+1.02,x0+.06,y1,z+1.07)
def screen(x0,x1,y,z0,z1):
    """timber lattice shutter, after the tikijhya windows of the old towns"""
    for a in(x0,x1-.06):box('wood',a,y,z0,a+.06,y+.045,z1)
    for c in(z0,z1-.06):box('wood',x0,y,c,x1,y+.045,c+.06)
    n=int((x1-x0)/.075)
    for i in range(1,n):x=x0+(x1-x0)*i/n;box('wood',x-.011,y+.008,z0,x+.011,y+.02,z1)
    n=int((z1-z0)/.075)
    for i in range(1,n):z=z0+(z1-z0)*i/n;box('wood',x0,y+.022,z-.011,x1,y+.034,z+.011)
def window(x0,x1,y,z0,z1,k,mat='frame'):
    """framed glass in the south or north plane"""
    for i in range(k):
        a=x0+(x1-x0)*i/k;b=x0+(x1-x0)*(i+1)/k
        for p in((a,z0,a+.05,z1),(b-.05,z0,b,z1),(a,z0,b,z0+.06),(a,z1-.06,b,z1)):box(mat,p[0],y,p[1],p[2],y+.07,p[3])
        quad('glass',[(a,y+.035,z0),(b,y+.035,z0),(b,y+.035,z1),(a,y+.035,z1)])
def winside(x,y0,y1,z0,z1,k):
    for i in range(k):
        a=y0+(y1-y0)*i/k;b=y0+(y1-y0)*(i+1)/k
        for p in((a,z0,a+.05,z1),(b-.05,z0,b,z1),(a,z0,b,z0+.06),(a,z1-.06,b,z1)):box('frame',x,p[0],p[1],x+.07,p[2],p[3])
        quad('glass',[(x+.035,a,z0),(x+.035,b,z0),(x+.035,b,z1),(x+.035,a,z1)])
def curtain(x0,x1,y,z0,z1,m='sheer'):
    n=int((x1-x0)/.03);p=[(x0+(x1-x0)*i/n,y+.045*math.sin(i*1.05)+.012*math.sin(i*2.7)) for i in range(n+1)]
    for (a,b),(c,d) in zip(p,p[1:]):quad(m,[(a,b,z0),(c,d,z0),(c,d,z1),(a,b,z1)],[(a,z0),(c,z0),(c,z1),(a,z1)])
def ground():
    # ground floor: columns, a brick core, shop glass
    for x in(-9.3,-5.4,-1.7,1.7,5.4,9.3):
        for y in(-5.3,0,5.3):box('concrete',x-.2,y-.2,0,x+.2,y+.2,GH)
    wall('brick','x',-W,W,D-T,D,0,GH,[(-6,-3,1,2.6),(3,6,1,2.6)]);wall('brick','y',-1.2,D,-W,-W+T,0,GH);wall('brick','y',-1.2,D,W-T,W,0,GH,[(1,3.4,1,2.7)]);window(-9.2,-1.9,-1.2,.1,GH-.5,5);window(1.9,9.2,-1.2,.1,GH-.5,5);box('plaster',-W,2.4,0,W,2.5,GH);wall('brick','x',-1.7,1.7,-1.3,-1.06,0,GH,[(-.8,.8,0,2.5)]);box('wood',-.8,-1.2,0,.8,-1.14,2.5);box('stone',-W-.3,-D-.3,-.3,W+.3,D+.3,.03)
def slab(f):
    z=GH+f*FH;box('concrete',-W-.06,-D-.06,z-.28,W+.06,D+.06,z)
def storey(f,real=False,lit=False):
    R=random.Random(40+f);z=GH+f*FH;zt=z+FH-.28;op=[];
    for s in(1,-1):
        a,b=living(f,s);c,d=bed(f,s);op+=[(a+.35,b-.35,z+.02,z+2.52),(c+.3,d-.3,z+.45,z+2.52)]
    op.sort();wall('brick','x',-W,W,-D,-D+T,z,zt,op)
    wall('brick','x',-W,W,D-T,D,z,zt,[(-8,-6.4,z+.9,z+2.4),(-4.4,-3.2,z+1.1,z+2.4),(-1,1,z+.3,z+2.6),(3.2,4.4,z+1.1,z+2.4),(6.4,8,z+.9,z+2.4)])
    for s in(1,-1):
        x=W-T if s>0 else -W;wall('brick','y',-D+T,D-T,x,x+T,z,zt,[(-2.6,-1.2,z+.9,z+2.45),(1.8,3.6,z+.9,z+2.45)]);winside(x+.1,-2.6,-1.2,z+.9,z+2.45,1);winside(x+.1,1.8,3.6,z+.9,z+2.45,2)
        for q,r in((-2.6,-1.2),(1.8,3.6)):box('concrete',x-.05 if s<0 else x,q-.04,z+.84,x+T+(.05 if s>0 else 0),r+.04,z+.9)
        a,b=living(f,s);c,d=bed(f,s)
        window(a+.35,b-.35,-D+.12,z+.02,z+2.52,4);window(c+.3,d-.3,-D+.12,z+.45,z+2.52,2)
        box('concrete',c+.26,-D-.05,z+.39,d-.26,-D+.14,z+.45)
        # half of the bedroom window sits behind a lattice shutter
        m=(c+d)/2;q=(c+.25,m+.02) if R.random()<.5 else (m-.02,d-.25)
        if R.random()<.8:screen(q[0],q[1],-D-.07,z+.42,z+2.55)
        # balcony
        box('concrete',a,-D-1.6,z-.2,b,-D-.06,z-.01);rail(a+.03,b-.03,-D-1.57,-D-1.5,z)
        for xx in(a+.03,b-.09):rail(xx,xx+.06,-D-1.55,-D-.02,z)
        if R.random()<.55 and (f,s)!=(4,1):screen(b-1.15,b-.05,-D-1.5,z+.02,z+FH-.24) if R.random()<.5 else screen(a+.05,a+1.15,-D-1.5,z+.02,z+FH-.24)
        if not real:
            # enough of a home to believe in from the street
            g='glow' if lit and R.random()<.72 else None;box('plaster',a-.12,-D+T,z,a,.6,zt);box('plaster',b,-D+T,z,b+.12 if b<9 else b+.001,.6,zt);box('plaster2',a,.5,z,b,.6,zt);box('floor',-W+T if s<0 else 1,-D+T,z,-1 if s<0 else W-T,.5,z+.02)
            if R.random()<.8:curtain(a+.4,a+1.2,-D+.4,z+.03,z+2.6)
            if R.random()<.6:curtain(b-1.1,b-.4,-D+.4,z+.03,z+2.6)
            if R.random()<.6:curtain(c+.3,(c+d)/2,-D+.4,z+.4,z+2.6)
            sx=a+R.uniform(1,2);box('sofa',sx,-1.2,z+.12,sx+2.2,-.3,z+.45);box('sofa',sx,-.5,z+.45,sx+2.2,-.25,z+.85)
            if g:box('glow',(a+b)/2-.25,-2.7,z+2.1,(a+b)/2+.25,-2.2,z+2.3);box('glow',(c+d)/2-.15,-2.7,z+2.2,(c+d)/2+.15,-2.4,z+2.35)
def roof():
    # roof: brick parapet, stair head, pergola, solar heater, the black tank every roof here has
    z=GH+NF*FH;wall('brick','x',-W,W,-D,-D+.2,z,z+.95);wall('brick','x',-W,W,D-.2,D,z,z+.95);wall('brick','y',-D+.2,D-.2,-W,-W+.2,z,z+.95);wall('brick','y',-D+.2,D-.2,W-.2,W,z,z+.95);box('concrete',-W-.03,-D-.03,z+.95,W+.03,-D+.24,z+1.02);box('concrete',W-.24,-D,z+.95,W+.03,D,z+1.02);box('concrete',-W-.03,-D,z+.95,-W+.24,D,z+1.02);box('concrete',-W,D-.24,z+.95,W,D+.03,z+1.02)
    box('brick',-1.9,1.6,z,1.9,D-.2,z+2.7);box('concrete',-2.1,1.4,z+2.7,2.1,D,z+2.86);box('wood',-.5,1.55,z,.5,1.62,z+2.1);box('tile',-W+.2,-D+.2,z,W-.2,D-.2,z+.03)
    for x in(3.2,6,8.8):
        for y in(-4.6,-1):box('wood',x-.06,y-.06,z,x+.06,y+.06,z+2.4)
    for y in(-4.6,-1):box('wood',2.9,y-.05,z+2.4,9.1,y+.05,z+2.56)
    for i in range(20):x=2.95+i*.32;box('wood',x,-5,z+2.56,x+.05,-.6,z+2.68)
    return z
