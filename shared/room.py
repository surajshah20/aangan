"""The hero room: fifth floor, east side. Living room facing south."""
import sys,time
from kit import *
import scene,house
from scene import *
F,S=4,1;Z=GH+F*FH;X0,X1=house.living(F,S);Y0,Y1=-D+house.T,.6
ZC=Z+FH-.28
def pillow(name,m,sx,sy,sz,loc,rot=(0,0,0),e=.45,seed=0,sag=0):
    """a stuffed cushion: rounded box, pinched seams, soft creases"""
    n=28;V=[];Fc=[];from mathutils import noise
    for i in range(n+1):
        for j in range(2*n):
            v=-math.pi/2+math.pi*i/n;u=2*math.pi*j/(2*n);p=lambda c,q:math.copysign(abs(c)**q,c);x=p(math.cos(v),.32)*p(math.cos(u),e);y=p(math.cos(v),.32)*p(math.sin(u),e);z=p(math.sin(v),.9)
            r=max(abs(x),abs(y));z*=(1-.45*r**4);w=noise.noise(Vector((x*2.3+seed,y*2.3,z*1.2)))*.06+noise.noise(Vector((x*7+seed,y*7,z*3)))*.018;V.append((x*sx/2*(1+w*.3),y*sy/2*(1+w*.3),z*sz/2*(1+w)-(sag*(1-x*x)*(1-y*y)*sz if z>0 else 0)))
    for i in range(n):
        for j in range(2*n):Fc.append((i*2*n+j,i*2*n+(j+1)%(2*n),(i+1)*2*n+(j+1)%(2*n),(i+1)*2*n+j))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],Fc);me.uv_layers.new().data.foreach_set('uv',[c for f in Fc for q in f for c in(V[q][0],V[q][1])]);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);me.update();o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler=rot;bpy.context.collection.objects.link(o);return o
def lathe(name,m,prof,loc,n=48):
    V=[(r*math.cos(6.2832*i/n),r*math.sin(6.2832*i/n),z) for r,z in prof for i in range(n)];Fc=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(len(prof)-1) for i in range(n)];me=bpy.data.meshes.new(name);me.from_pydata(V,[],Fc);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new(name,me);o.location=loc;bpy.context.collection.objects.link(o);return o
def cloth(name,c,sc=420,r=.95,c2=None):
    k=N(name).set(Roughness=r);u=k.uv();a=k.n('TexWave',_Scale=sc/6,wave_type='BANDS',bands_direction='X');b=k.n('TexWave',_Scale=sc/6,wave_type='BANDS',bands_direction='Y');k.l(u,a.inputs[0]);k.l(u,b.inputs[0]);x=k.n('Math',operation='ADD');k.l(a.outputs[1],x.inputs[0]);k.l(b.outputs[1],x.inputs[1]);k.bump(x.outputs[0],.35,.0015);z=k.n('TexNoise',_Scale=5,_Detail=8);k.l(u,z.inputs[0]);k.l(k.ramp(z,(.3,c2 or c),(.7,c)),k.b.inputs['Base Color']);k.b.inputs['Sheen Weight'].default_value=.25;return k.m
def boards():
    """wide timber boards laid toward the window"""
    k=N('boards').set(Roughness=.42);u=k.uv(1,math.pi/2);b=k.n('TexBrick',_Scale=1,_Mortar_Size=.0018,_Mortar_Smooth=.1,_Brick_Width=1.9,_Row_Height=.16,offset=.37);b.inputs['Color1'].default_value=(.0,)*3+(1,);b.inputs['Color2'].default_value=(1,1,1,1);b.inputs['Mortar'].default_value=(.5,.5,.5,1);k.l(u,b.inputs[0]);m=k.uv((14,1.1,1));ad=k.n('VectorMath',operation='ADD');k.l(m,ad.inputs[0]);sc=k.n('VectorMath',operation='SCALE');sc.inputs[3].default_value=9;k.l(b,sc.inputs[0]);k.l(sc,ad.inputs[1]);z=k.n('TexNoise',_Scale=1.6,_Detail=10,_Distortion=1.1);k.l(ad,z.inputs[0]);r=k.ramp(z,(.28,'#8f7356'),(.72,'#c2a37d'));hs=k.n('MixRGB',blend_type='MULTIPLY');hs.inputs[0].default_value=1;k.l(r,hs.inputs[1]);k.l(k.ramp(b,(0,.8),(1,1.06)),hs.inputs[2]);j=k.n('MixRGB');k.l(b.outputs[1],j.inputs[0]);k.l(hs,j.inputs[1]);j.inputs[2].default_value=lin('#3d2a1b');k.l(j,k.b.inputs['Base Color']);k.bump(z.outputs[0],.06,.003);return k.m
def shell():
    MATS['boards']=boards();MATS['lime']=plain('lime','#e9e2d4',.95,.035,1.1,0,.06);MATS['ceil']=plain('ceil','#efeae0',.95,.02)
    quad('boards',[(X0,-D+.05,Z+.004),(X1,-D+.05,Z+.004),(X1,Y1,Z+.004),(X0,Y1,Z+.004)],[(X0,-D),(X1,-D),(X1,Y1),(X0,Y1)])
    box('lime',X0-.12,Y0,Z,X0,Y1,ZC);box('lime',X0,Y1,Z,X1,Y1+.12,ZC);quad('ceil',[(X0,Y1,ZC-.002),(X1,Y1,ZC-.002),(X1,Y0,ZC-.002),(X0,Y0,ZC-.002)])
    # plaster over the brick inside, with the window reveals left deep
    a,b=X0+.35,X1-.35;box('lime',X0,Y0,Z,a,Y0+.02,ZC);box('lime',b,Y0,Z,X1,Y0+.02,ZC);box('lime',a,Y0,Z+2.52,b,Y0+.02,ZC)
    for x0,x1 in((a-.001,a+.012),(b-.012,b+.001)):box('wood',x0,-D+.2,Z,x1,Y0+.03,Z+2.52)
    box('wood',a,-D+.2,Z+2.505,b,Y0+.03,Z+2.525)
    x=X1-.02;q=(-2.6,-1.2);box('lime',x,Y0,Z,X1,q[0],ZC);box('lime',x,q[1],Z,X1,Y1,ZC);box('lime',x,q[0],Z,X1,q[1],Z+.9);box('lime',x,q[0],Z+2.45,X1,q[1],ZC);box('wood',X1-.1,q[0]-.05,Z+.87,X1+.12,q[1]+.05,Z+.91)
    box('wood',X0,Y0+.02,Z,X0+.012,Y1,Z+.09);box('wood',X1-.032,Y0+.02,Z,X1-.02,Y1,Z+.09)
    house.curtain(X0+.3,X0+1.0,Y0+.13,Z+.02,Z+2.66);house.curtain(X1-.95,X1-.28,Y0+.13,Z+.02,Z+2.66);box('steel',X0+.2,Y0+.12,Z+2.66,X1-.2,Y0+.14,Z+2.68)
def room(w,h,spp,view='main',far=True):
    s=setup(w,h,spp);R=random.Random(11);building((F,S));shell()
    if far:town(R);trees(R)
    flush(mats);
    if far:terrain()
    v=dict(main=((X0+.35,Y1-.2,Z+1.45),(X1-1.9,Y0-.6,Z+.95),19))[view];cam(s,*v);s.cycles.max_bounces=12;s.cycles.diffuse_bounces=8;return s
if __name__=='__main__':
    out,w,h,spp,month=sys.argv[1],*[int(v) for v in sys.argv[2:6]];s=room(w,h,spp)
    for t in sys.argv[6:]:
        t0=time.time();a=daylight(s,month,float(t),2.0);haze(a[0]);s.render.filepath=f'{out}/room_{month}_{t}.png';bpy.ops.render.render(write_still=True);print('T',t,a,round(time.time()-t0),'s',flush=True)
