"""What makes the empty room a home. Scanned pieces from Poly Haven (CC0), the rest made here."""
from room import *
from mathutils import noise,Matrix
PH=HERE+'/../ph/'
def pbr(name,tex,sc=1,tint=None,rough=1,nor=.8,sheen=0,box=False,grey=0):
    k=N(name);c=k.n('TexCoord');m=k.n('Mapping');m.inputs['Scale'].default_value=(sc,)*3;k.l(c.outputs['Object' if box else 'UV'],m.inputs[0])
    def im(f,cs):
        q=k.n('TexImage');q.image=bpy.data.images.load(PH+f't/{tex}/{f}.jpg',check_existing=True);q.image.colorspace_settings.name=cs;k.l(m,q.inputs[0])
        if box:q.projection='BOX';q.projection_blend=.3
        return q
    d=im('diff','sRGB')
    if grey:h=k.n('HueSaturation');h.inputs['Saturation'].default_value=0;h.inputs['Value'].default_value=grey;k.l(d,h.inputs['Color']);d=h
    if tint:x=k.n('MixRGB',blend_type='MULTIPLY');x.inputs[0].default_value=1;k.l(d,x.inputs[1]);x.inputs[2].default_value=tint+(1,);d=x
    k.l(d,k.b.inputs['Base Color']);r=im('rough','Non-Color');mu=k.n('Math',operation='MULTIPLY');mu.inputs[1].default_value=rough;k.l(r,mu.inputs[0]);k.l(mu,k.b.inputs['Roughness']);n=k.n('NormalMap',_Strength=nor);k.l(im('nor','Non-Color'),n.inputs['Color']);k.l(n,k.b.inputs['Normal']);k.b.inputs['Sheen Weight'].default_value=sheen;return k.m
def ph(n,loc,rz=0,s=1,pick=None):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=PH+f'm/{n}/{n}.gltf');new=[o for o in bpy.data.objects if o not in b];e=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(e)
    for o in new:
        if not o.parent:o.parent=e
    if pick is not None:
        ms=[o for o in new if o.type=='MESH']
        for i,o in enumerate(ms):
            if i not in pick:o.hide_render=True
    e.location=loc;e.rotation_euler=(0,0,rz);e.scale=(s,)*3;return e
def rug(m,cx,cy,w,d,z,rz=0,th=.014,fringe=None,seed=1,wave=.006):
    nx,ny=int(w/.02),int(d/.02);V=[];Fc=[];UV=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x,y=-w/2+w*i/nx,-d/2+d*j/ny;ed=min(i,j,nx-i,ny-j);h=(th if ed else 0)+wave*max(0,noise.noise(Vector((x*2+seed,y*2,0))));ex=.006*noise.noise(Vector((x*5,y*5,seed)));V.append((x+ex,y+ex,h));UV.append((x,y))
    Fc=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new('rug');me.from_pydata(V,[],Fc);me.uv_layers.new().data.foreach_set('uv',[c for f in Fc for q in f for c in UV[q]]);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new('rug',me);o.location=(cx,cy,z);o.rotation_euler=(0,0,rz);bpy.context.collection.objects.link(o)
    if fringe:
        R=random.Random(seed);v=[];f=[]
        for s in(-1,1):
            y=-d/2
            while y<d/2:l=R.uniform(.05,.08);a=R.uniform(-.012,.012);i=len(v);v+=[(s*w/2,y,.008),(s*w/2,y+.005,.008),(s*(w/2+l),y+a+.004,.003),(s*(w/2+l),y+a,.003)];f.append((i,i+1,i+2,i+3));y+=.011
        g=bpy.data.meshes.new('fr');g.from_pydata(v,[],f);g.materials.append(fringe);q=bpy.data.objects.new('fr',g);q.location=(cx,cy,z);q.rotation_euler=(0,0,rz);bpy.context.collection.objects.link(q)
    return o
def straw(name='straw',a='#c9ab6a',b='#94743f',red='#8d3327',wv=34):
    """sukul, the woven straw mat: tight ribs, two dyed bands"""
    k=N(name).set(Roughness=.7);u=k.uv();w=k.n('TexWave',_Scale=wv,_Distortion=.6,_Detail=2,wave_type='BANDS',bands_direction='X');k.l(u,w.inputs[0]);z=k.n('TexNoise',_Scale=40,_Detail=5);mm=k.uv((1,.06,1));k.l(mm,z.inputs[0]);r=k.ramp(z,(.3,b),(.68,a));s=k.n('SeparateXYZ');k.l(u,s.inputs[0]);ab=k.n('Math',operation='ABSOLUTE');k.l(s.outputs[0],ab.inputs[0]);su=k.n('Math',operation='COMPARE');su.inputs[1].default_value=.66;su.inputs[2].default_value=.05;k.l(ab,su.inputs[0]);x=k.n('MixRGB');k.l(su,x.inputs[0]);k.l(r,x.inputs[1]);x.inputs[2].default_value=lin(red);k.l(x,k.b.inputs['Base Color']);k.bump(w.outputs[1],.9,.004);return k.m
def drape(m,x0,x1,prof,seed=0,n=60):
    """a throw laid over a profile of (y,z) points"""
    V=[];Fc=[];k=len(prof);UV=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        for j,(y,z) in enumerate(prof):q=noise.noise(Vector((x*6+seed,j*.13,0)))*.018*(1+1.4*abs(j/k-.5));V.append((x+noise.noise(Vector((j*.2,seed,1)))*.03,y+q,z+abs(q)*.7));UV.append((x,j*.03))
    Fc=[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(n) for j in range(k-1)];me=bpy.data.meshes.new('throw');me.from_pydata(V,[],Fc);me.uv_layers.new().data.foreach_set('uv',[c for f in Fc for q in f for c in UV[q]]);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new('throw',me);bpy.context.collection.objects.link(o);o.modifiers.new('s','SOLIDIFY').thickness=.008;return o
def suntala(x,y,z,r,m,leaf,R):
    n=40;V=[];Fc=[]
    for i in range(n+1):
        for j in range(2*n):v=-math.pi/2+math.pi*i/n;u=math.pi*j/n;p=Vector((math.cos(v)*math.cos(u),math.cos(v)*math.sin(u),math.sin(v)*.82));k=1+.012*math.sin(u*9)*max(0,p.z)-.13*max(0,p.z-.68)*3;V.append(tuple(p*r*k))
    Fc=[(i*2*n+j,i*2*n+(j+1)%(2*n),(i+1)*2*n+(j+1)%(2*n),(i+1)*2*n+j) for i in range(n) for j in range(2*n)];me=bpy.data.meshes.new('sun');me.from_pydata(V,[],Fc);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new('sun_o',me);o.location=(x,y,z+r*.8);o.rotation_euler=(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,6));bpy.context.collection.objects.link(o)
def segment(x,y,z,s,m,rz,ti=0):
    n=16;V=[];Fc=[]
    for i in range(n+1):
        a=math.pi*i/n
        for j in range(8):t=2*math.pi*j/8;w=.32*math.sin(a)**.7;V.append((math.cos(a)*s,math.sin(a)*s*(.55+.45*math.cos(t))*.95-.2*s,math.sin(t)*w*s+w*s*.9))
    Fc=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(n) for j in range(8)];me=bpy.data.meshes.new('seg');me.from_pydata(V,[],Fc);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new('seg',me);o.location=(x,y,z);o.rotation_euler=(ti,0,rz);bpy.context.collection.objects.link(o)
def peel(x,y,z,m,R):
    """one curl of peel, orange outside, pale inside"""
    V=[];Fc=[];n=46
    for i in range(n+1):
        t=i/n;a=t*7;r=.016+.03*t;w=.026*math.sin(math.pi*min(1,t*1.02))**.5+.002;zc=.012+.012*math.sin(a*1.3)
        for q in(-1,0,1):V.append((math.cos(a)*(r+q*w*.5),math.sin(a)*(r+q*w*.5),zc+abs(q)*.012))
    Fc=[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(n) for j in range(2)];me=bpy.data.meshes.new('peel');me.from_pydata(V,[],Fc);me.polygons.foreach_set('use_smooth',[True]*len(Fc));me.materials.append(m);o=bpy.data.objects.new('peel',me);o.location=(x,y,z);o.rotation_euler=(0,0,R.uniform(0,6));bpy.context.collection.objects.link(o)
def orange():
    k=N('orange').set(Roughness=.38);k.b.inputs['Subsurface Weight'].default_value=.12;k.b.inputs['Subsurface Radius'].default_value=(.02,.008,.002);c=k.n('TexCoord');z=k.n('TexNoise',_Scale=14,_Detail=3);k.l(c.outputs['Object'],z.inputs[0]);k.l(k.ramp(z,(.35,'#d9680c'),(.7,'#ee8c1c')),k.b.inputs['Base Color']);v=k.n('TexVoronoi',_Scale=420);k.l(c.outputs['Object'],v.inputs[0]);k.bump(v.outputs[0],.25,.0008);return k.m
def tea(x,y,z):
    """the ordinary tea glass, milk tea in it"""
    k=N('teaglass');t=k.n('BsdfTransparent');t.inputs[0].default_value=(.95,.97,.96,1);g=k.n('BsdfGlossy',_Roughness=.02);f=k.n('LayerWeight',_Blend=.25);a=k.n('MixShader');k.l(f.outputs[1],a.inputs[0]);k.l(t,a.inputs[1]);k.l(g,a.inputs[2]);k.l(a,k.o.inputs[0])
    c=N('tea').set(Roughness=.15);c.b.inputs['Base Color'].default_value=lin('#c08a55');c.b.inputs['Subsurface Weight'].default_value=.6;c.b.inputs['Subsurface Radius'].default_value=(.03,.015,.008)
    lathe('glass',k.m,[(0,.004),(.027,.004),(.029,.012),(.0345,.105),(.0325,.105),(.0265,.016),(0,.014)],(x,y,z));lathe('tea',c.m,[(0,.0165),(.0258,.0165),(.0308,.084),(.0305,.0845),(0,.0845)],(x,y,z))
def weave():
    """split bamboo, over and under"""
    k=N('weave').set(Roughness=.6);c=k.n('TexCoord');b=k.n('TexChecker',_Scale=62);k.l(c.outputs['Object'],b.inputs[0]);b.inputs[1].default_value=lin('#c9a45e');b.inputs[2].default_value=lin('#a98146');z=k.n('TexNoise',_Scale=26,_Detail=5);k.l(c.outputs['Object'],z.inputs[0]);m=k.n('MixRGB',blend_type='MULTIPLY');m.inputs[0].default_value=1;k.l(b,m.inputs[1]);k.l(k.ramp(z,(.3,.72),(.7,1.12)),m.inputs[2]);k.l(m,k.b.inputs['Base Color']);k.bump(b.outputs[1],.6,.0015);return k.m
def nanglo(x,y,z,r,m):
    lathe('nanglo',m,[(0,.006),(r*.55,.007),(r*.88,.014),(r,.05),(r*1.015,.052),(r*1.02,.046),(r*.9,.004),(0,0)],(x,y,z),72)
def furnish():
    R=random.Random(5)
    if 'wool' not in MATS:fabrics()
    wool,lin1,rust,indigo,must,rugm,oak=[MATS[k] for k in('wool','linen','rust','indigo','must','rugm','oak')]
    furnish_(R,wool,lin1,rust,indigo,must,rugm,oak)
def fabrics():
    wool=pbr('wool','rough_linen',2.2,(.93,.85,.72),1,.35,.4,grey=1.25);lin1=pbr('linen','rough_linen',3,(.98,.9,.78),1,.22,.2,grey=1.35);rust=pbr('rust','rough_linen',3,(.62,.2,.09),1,.6,.2,grey=1.2);indigo=pbr('indigo','rough_linen',3,(.07,.11,.2),1,.5,.2,grey=1.2);must=pbr('must','rough_linen',4,(.75,.42,.09),1,.6,.4,grey=1.2);rugm=pbr('rugm','rough_linen',1.1,(.72,.55,.38),1,1.3,.3,grey=1.2);oak=pbr('oak','oak_veneer_01',1.4,(.92,.8,.66),1,.4,0,True)
    for k,v in(('wool',wool),('linen',lin1),('rust',rust),('indigo',indigo),('must',must),('rugm',rugm),('oak',oak)):MATS[k]=v
def furnish_(R,wool,lin1,rust,indigo,must,rugm,oak):
    # sofa: oak plinth, three seats, loose backs, against the east wall
    sx,sy0,sy1=X1-.12,-3.55,-.95;L=sy1-sy0;box('oak',sx-.92,sy0,Z+.13,sx-.02,sy1,Z+.2);
    for yy in(sy0+.12,sy1-.2):
        for xx in(sx-.84,sx-.16):box('oak',xx,yy,Z,xx+.06,yy+.06,Z+.14)
    for i in range(3):w=L/3;pillow('seat',wool,w-.004,.9,.27,(sx-.47,sy0+w*(i+.5),Z+.32),(0,0,math.pi/2),.16,i,0)
    for i in range(3):w=L/3;pillow('back',wool,w-.02,.5,.24,(sx-.17,sy0+w*(i+.5),Z+.66),(math.pi/2-.2,0,-math.pi/2),.25,i+9)
    pillow('c1',rust,.5,.5,.2,(sx-.4,sy0+.36,Z+.64),(1.15,.1,-math.pi/2+.35),.35,3);pillow('c2',lin1,.46,.46,.18,(sx-.46,sy0+.78,Z+.61),(1.05,-.08,-math.pi/2-.1),.35,4);pillow('c3',must,.62,.36,.17,(sx-.42,sy1-.42,Z+.57),(1.1,.05,-math.pi/2-.15),.3,6)
    rug(rugm,X1-1.75,-2.2,2.0,2.9,Z+.005,.0,.016,None,3)
    ph('modern_coffee_table_01',(X1-1.72,-2.15,Z+.02),0,.92);tz=Z+.02+.39*.92
    ph('ceramic_vase_01',(X1-1.62,-2.45,tz),.4,.62);ph('potted_plant_04',(X1-1.78,-1.85,tz),1,.7)
    ph('potted_plant_02',(X1-.55,-4.75,Z+.42),.6,1.05);ph('wooden_stool_01',(X1-.55,-4.75,Z),.3,.98);ph('potted_plant_01',(X1-1.22,-4.98,Z),1.9,1.0);ph('potted_plant_01',(X0+.42,-4.72,Z),.4,1.12);ph('modern_ceiling_lamp_01',(X1-1.75,-2.2,ZC-.95),0,1)
    # the spot in the sun
    mx,my=X0+2.0,-3.25;st=straw();rug(st,mx,my,1.75,1.15,Z+.005,.18,.007,cloth('fringe','#b8975a'),8,.004)
    pillow('floor',indigo,.62,.62,.17,(mx-.52,my+.18,Z+.1),(0,0,.4),.3,11,.18);pillow('floor2',lin1,.5,.5,.18,(mx-.72,my+.42,Z+.27),(.62,.1,.65),.35,12)
    nx,ny=mx+.36,my-.02;nanglo(nx,ny,Z+.014,.235,weave());o=orange();z0=Z+.021
    for dx,dy in((-.09,.08),(-.015,.115),(.065,.085),(-.12,.0),(-.045,.03)):suntala(nx+dx,ny+dy,z0+.002,.036*R.uniform(.93,1.05),o,None,R)
    suntala(nx-.045,ny+.072,z0+.05,.035,o,None,R)
    sg=N('seg').set(Roughness=.35);sg.b.inputs['Base Color'].default_value=lin('#ec8a22');sg.b.inputs['Subsurface Weight'].default_value=.3;sg.b.inputs['Subsurface Radius'].default_value=(.02,.008,.002)
    for dx,dy,a in((.06,-.05,.3),(.105,-.02,1.3),(.09,-.1,2.4),(.035,-.11,4)):segment(nx+dx,ny+dy,z0,.022,sg.m,a)
    peel(nx-.04,ny-.09,z0,o,R);peel(nx+.33,ny-.2,Z+.013,o,R);tea(nx+.02,ny+.36,Z+.013)
    # west wall: a low oak bench with books and brass
    bx=X0+.02;box('oak',bx,-3.5,Z+.36,bx+.36,-.95,Z+.4);box('oak',bx+.02,-3.44,Z,bx+.34,-3.4,Z+.36);box('oak',bx+.02,-1.05,Z,bx+.34,-1.01,Z+.36);ph('brass_pot_01',(bx+.18,-3.2,Z+.4),0,.62);ph('wicker_basket_01',(bx+.19,-1.5,Z+.4),1.57,.85)
    y=-2.7
    for i in range(9):w=R.uniform(.018,.04);h=R.uniform(.19,.26);box('bk%d'%(i%4),bx+.05,y,Z+.4,bx+.05+R.uniform(.14,.18),y+w,Z+.4+h);y+=w+.002
def view(s,v):
    for c in [o for o in bpy.data.objects if o.type=='CAMERA']:bpy.data.objects.remove(c)
    c=cam(s,*v)
    return c
VIEWS=dict(main=((X0+.32,Y1-.18,Z+1.5),(X1-1.75,Y0-.4,Z+.72),19),sun=((X0+1.1,-1.75,Z+.95),(X0+2.3,-3.5,Z+.08),36))
def make(w,h,spp,far=True):
    s=setup(w,h,spp);R=random.Random(11);building((F,S));shell()
    for i,c in enumerate(('#b9a88c','#7d3b2b','#34495c','#d8c9a8')):MATS['bk%d'%i]=plain('bk%d'%i,c,.8)
    MATS['boards']=pbr('boards','oak_veneer_01',1) if False else MATS['boards'];furnish()
    if far:town(R);trees(R)
    flush(mats)
    if far:terrain()
    s.cycles.max_bounces=12;s.cycles.diffuse_bounces=8;return s
if __name__=='__main__':
    # furnish.py out w h spp  view:month:hour[:exposure] ...
    out,w,h,spp=sys.argv[1],*[int(v) for v in sys.argv[2:5]];s=make(w,h,spp)
    for j in sys.argv[5:]:
        v,mo,t,*e=j.split(':');t0=time.time();a=daylight(s,int(mo),float(t),float(e[0]) if e else 2.35);haze(a[0]);view(s,VIEWS[v]);s.render.filepath=f'{out}/{v}_{mo}_{t}.png';bpy.ops.render.render(write_still=True);print('T',j,[round(q) for q in a],round(time.time()-t0),'s',flush=True)
