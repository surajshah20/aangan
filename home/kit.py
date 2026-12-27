"""Ghaam geometry helpers. Metres. x east, y north, z up. Every face carries UVs in metres."""
import bpy,math,random
from mathutils import Vector
B={}
def quad(m,p,uv=None):
    v,f,u=B.setdefault(m,([],[],[]));i=len(v);v+=p;f.append((i,i+1,i+2,i+3));u+=uv or [(0,0)]*4
def box(m,x0,y0,z0,x1,y1,z1,skip=''):
    if x1-x0<1e-4 or y1-y0<1e-4 or z1-z0<1e-4:return
    if 's' not in skip:quad(m,[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],[(x0,z0),(x1,z0),(x1,z1),(x0,z1)])
    if 'n' not in skip:quad(m,[(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],[(-x1,z0),(-x0,z0),(-x0,z1),(-x1,z1)])
    if 'e' not in skip:quad(m,[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],[(y0+.11,z0),(y1+.11,z0),(y1+.11,z1),(y0+.11,z1)])
    if 'w' not in skip:quad(m,[(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],[(-y1,z0),(-y0,z0),(-y0,z1),(-y1,z1)])
    if 't' not in skip:quad(m,[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    if 'b' not in skip:quad(m,[(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)],[(x0,y1),(x1,y1),(x1,y0),(x0,y0)])
def wall(m,ax,a0,a1,b0,b1,z0,z1,op=()):
    """wall running along x or y from a0 to a1, thickness b0..b1, with openings (a,b,zlow,zhigh)"""
    bx=(lambda a,b,c,d:box(m,a,b0,c,b,b1,d)) if ax=='x' else (lambda a,b,c,d:box(m,b0,a,c,b1,b,d))
    p=a0
    for a,b,c,d in sorted(op):bx(p,a,z0,z1);bx(a,b,z0,c);bx(a,b,d,z1);p=b
    bx(p,a1,z0,z1)
def flush(mats,prefix=''):
    out=[]
    for m,(v,f,u) in B.items():
        me=bpy.data.meshes.new(prefix+m);me.from_pydata(v,[],f);l=me.uv_layers.new();l.data.foreach_set('uv',[c for q in u for c in q]);me.materials.append(mats(m));me.update()
        o=bpy.data.objects.new(prefix+m,me);bpy.context.collection.objects.link(o);out.append(o)
    B.clear();return out
def lin(h):h=h.lstrip('#');return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
class N:
    """tiny node builder"""
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=next(n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED');s.o=next(n for n in s.t.nodes if n.type=='OUTPUT_MATERIAL')
    def n(s,k,**a):
        q=s.t.nodes.new('ShaderNode'+k)
        for i,v in a.items():
            if i.startswith('_'):q.inputs[i[1:].replace('_',' ')].default_value=v
            else:setattr(q,i,v)
        return q
    def l(s,a,b,i=0):s.t.links.new(a.outputs[i] if hasattr(a,'outputs') else a,b)
    def set(s,**a):
        for i,v in a.items():s.b.inputs[i.replace('_',' ')].default_value=v
        return s
    def uv(s,sc=1,rot=0):
        c=s.n('TexCoord');m=s.n('Mapping');m.inputs['Scale'].default_value=(sc,)*3 if not isinstance(sc,tuple) else sc;m.inputs['Rotation'].default_value=(0,0,rot);s.l(c.outputs['UV'],m.inputs[0]);return m
    def ramp(s,f,*st):
        r=s.n('ValToRGB');e=r.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for q,(p,c) in zip(e,st):q.position=p;q.color=lin(c) if isinstance(c,str) else (c,c,c,1)
        s.l(f,r.inputs[0]);return r
    def bump(s,f,st=.3,d=.01):q=s.n('Bump',_Strength=st,_Distance=d);s.l(f,q.inputs['Height']);s.l(q,s.b.inputs['Normal']);return q
def plain(name,c,r=.6,var=.12,sc=3,metal=0,bump=0):
    k=N(name).set(Roughness=r,Metallic=metal);co=k.n('TexCoord');z=k.n('TexNoise',_Scale=sc,_Detail=6);k.l(co.outputs['Object'],z.inputs[0]);q=lin(c)
    R=k.n('ValToRGB');R.color_ramp.elements[0].position=.3;R.color_ramp.elements[1].position=.7;R.color_ramp.elements[0].color=tuple(x*(1-var) for x in q[:3])+(1,);R.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in q[:3])+(1,);k.l(z,R.inputs[0]);k.l(R,k.b.inputs['Base Color'])
    if bump:k.bump(z.outputs[0],bump,.01)
    return k.m
def brick():
    k=N('brick').set(Roughness=.86);u=k.uv();b=k.n('TexBrick',_Scale=1,_Mortar_Size=.006,_Mortar_Smooth=.3,_Bias=0,_Brick_Width=.235,_Row_Height=.065,offset=.5)
    b.inputs['Color1'].default_value=lin('#99583f');b.inputs['Color2'].default_value=lin('#7c4330');b.inputs['Mortar'].default_value=lin('#9d8f80');k.l(u,b.inputs[0])
    z=k.n('TexNoise',_Scale=.7,_Detail=8);k.l(u,z.inputs[0]);w=k.ramp(z,(.35,.72),(.7,1.12));mx=k.n('MixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=1;k.l(b,mx.inputs[1]);k.l(w,mx.inputs[2])
    g=k.n('TexNoise',_Scale=60,_Detail=4);k.l(u,g.inputs[0]);w2=k.ramp(g,(.3,.82),(.7,1.1));m2=k.n('MixRGB',blend_type='MULTIPLY');m2.inputs[0].default_value=1;k.l(mx,m2.inputs[1]);k.l(w2,m2.inputs[2]);k.l(m2,k.b.inputs['Base Color'])
    iv=k.n('MapRange');iv.inputs['To Min'].default_value=1;iv.inputs['To Max'].default_value=0;k.l(b.outputs[1],iv.inputs[0]);k.bump(iv.outputs[0],.7,.008);return k.m
def wood(name='wood',a='#8a5a34',b='#5d381f',r=.5):
    k=N(name).set(Roughness=r);c=k.n('TexCoord');m=k.n('Mapping');m.inputs['Scale'].default_value=(9,9,.9);k.l(c.outputs['Object'],m.inputs[0]);z=k.n('TexNoise',_Scale=2.2,_Detail=9,_Distortion=1.4);k.l(m,z.inputs[0]);k.l(k.ramp(z,(.3,b),(.72,a)),k.b.inputs['Base Color']);k.bump(z.outputs[0],.15,.004);return k.m
def glass(tint=(.86,.93,.9,1)):
    k=N('glass');t=k.n('BsdfTransparent');t.inputs[0].default_value=tint;g=k.n('BsdfGlossy',_Roughness=.01);f=k.n('Fresnel',_IOR=1.5);ge=k.n('NewGeometry');io=k.n('MapRange');io.inputs['To Min'].default_value=1.5;io.inputs['To Max'].default_value=1/1.5;k.l(ge.outputs['Backfacing'],io.inputs[0]);k.l(io.outputs[0],f.inputs['IOR']);x=k.n('MixShader');lp=k.n('LightPath');mu=k.n('Math',operation='MULTIPLY');su=k.n('Math',operation='SUBTRACT');su.inputs[0].default_value=1;k.l(lp.outputs['Is Shadow Ray'],su.inputs[1]);k.l(f,mu.inputs[0]);k.l(su,mu.inputs[1]);k.l(mu,x.inputs[0]);k.l(t,x.inputs[1]);k.l(g,x.inputs[2]);k.l(x,k.o.inputs[0]);return k.m
def glow(name,c,s):k=N(name);e=k.n('Emission',_Strength=s);e.inputs[0].default_value=lin(c);k.l(e,k.o.inputs[0]);return k.m
def leafmat(name='leaf',a='#4d6b2c',b='#26401a'):
    k=N(name).set(Roughness=.55);oi=k.n('ObjectInfo');z=k.n('TexNoise',_Scale=.9);c=k.n('NewGeometry');k.l(c.outputs['Position'],z.inputs[0]);r=k.ramp(z,(.3,b),(.7,a));k.l(r,k.b.inputs['Base Color']);t=k.n('BsdfTranslucent');k.l(r,t.inputs[0]);x=k.n('MixShader');x.inputs[0].default_value=.35;k.l(k.b,x.inputs[1]);k.l(t,x.inputs[2]);k.l(x,k.o.inputs[0]);return k.m
def tree(name,h,sp,seed,leaf,bark,n=6500,ls=.13):
    """trunk that forks, leaves gathered in clumps round the twig ends"""
    R=random.Random(seed);V=[];F=[];tips=[]
    def limb(p,d,l,r,k):
        q=p+d*l;a=d.orthogonal().normalized();b=d.cross(a);i=len(V)
        for c,rr in((p,r),(q,r*.68)):
            for s in range(6):V.append(tuple(c+(a*math.cos(s*1.047)+b*math.sin(s*1.047))*rr))
        for s in range(6):F.append((i+s,i+(s+1)%6,i+6+(s+1)%6,i+6+s))
        if k==0:tips.append(q);return
        for _ in range(3 if k>1 else 4):
            e=(d+Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.25,.75)))*sp).normalized();limb(q,e,l*R.uniform(.62,.85),r*.62,k-1)
    limb(Vector((0,0,0)),Vector((R.uniform(-.06,.06),R.uniform(-.06,.06),1)).normalized(),h*.34,h*.022,4)
    nb=len(F)
    for _ in range(n):
        t=R.choice(tips);g=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.8)))*h*.05;c=t+g;a=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();b=a.orthogonal().normalized();s=ls*R.uniform(.7,1.4);i=len(V)
        V+=[tuple(c-a*s),tuple(c+b*s*.45),tuple(c+a*s),tuple(c-b*s*.45)];F.append((i,i+1,i+2,i+3))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.materials.append(bark);me.materials.append(leaf);me.polygons.foreach_set('material_index',[0]*nb+[1]*(len(F)-nb));me.update();return me
def inst(me,loc,rz=0,s=1):o=bpy.data.objects.new(me.name,me);o.location=loc;o.rotation_euler=(0,0,rz);o.scale=(s,)*3;bpy.context.collection.objects.link(o);return o
