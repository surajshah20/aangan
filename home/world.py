"""The real hill, the lake, the Himalaya behind, and the forest."""
from tower import *
import numpy as np
from sun import sun
import sun as SUNM
SUNM.LAT,SUNM.LON=28.201,83.949
HERE=os.path.dirname(os.path.abspath(__file__));PH=HERE+'/../ph/m/'
T=dict(np.load(HERE+'/../data/terrain.npz'));LAKE=float(T['lake'])-2.5;T['h0']=np.where(T['h0']<LAKE+9,T['h0']-9,T['h0']);PAD=(1,-1,27,20)
def ground(x,y):
    a,H=T['a0'],T['h0'];s=a[1]-a[0];i=np.clip((np.asarray(x)-a[0])/s,0,len(a)-1.001);j=np.clip((np.asarray(y)-a[0])/s,0,len(a)-1.001);i0,j0=i.astype(int),j.astype(int);u,v=i-i0,j-j0
    h=(H[j0,i0]*(1-u)+H[j0,i0+1]*u)*(1-v)+(H[j0+1,i0]*(1-u)+H[j0+1,i0+1]*u)*v
    d=np.maximum(np.maximum(abs(np.asarray(x)-PAD[0])-PAD[2],abs(np.asarray(y)-PAD[1])-PAD[3]),0);k=np.clip(d/70,0,1);k=k*k*(3-2*k);return h*k+(1-k)*np.minimum(h,-.3)*0+(1-k)*-.35
def haze(k,r,L=30000):
    cd=k.n('CameraData');e=k.n('Math',operation='MULTIPLY');e.inputs[1].default_value=-1/L;k.l(cd.outputs['View Distance'],e.inputs[0]);ex=k.n('Math',operation='EXPONENT');k.l(e,ex.inputs[0]);em=k.n('Emission');em.name='haze';em.inputs[0].default_value=(.42,.58,.82,1);mx=k.n('MixShader');k.l(ex,mx.inputs[0]);k.l(em,mx.inputs[1]);k.l(k.b,mx.inputs[2]);k.l(mx,k.o.inputs[0])
def land():
    k=N('hills').set(Roughness=1);g=k.n('NewGeometry');sx=k.n('SeparateXYZ');k.l(g.outputs['Position'],sx.inputs[0]);no=k.n('SeparateXYZ');k.l(g.outputs['Normal'],no.inputs[0])
    nz=k.n('TexNoise',_Scale=.004,_Detail=11,_Roughness=.6);k.l(g.outputs['Position'],nz.inputs[0]);n2=k.n('TexNoise',_Scale=.045,_Detail=12,_Roughness=.7);k.l(g.outputs['Position'],n2.inputs[0])
    mr=k.n('MapRange');mr.inputs['From Max'].default_value=6500;k.l(sx.outputs[2],mr.inputs[0]);ad=k.n('Math',operation='MULTIPLY_ADD');k.l(nz.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.14;k.l(mr.outputs[0],ad.inputs[2])
    hi=k.ramp(ad.outputs[0],(.1,'#1f2f15'),(.3,'#33402a'),(.47,'#6a6250'),(.56,'#7d766c'),(.62,'#f3f6fa'))
    low=k.ramp(nz,(.42,'#1d2c14'),(.53,'#2c3c1b'),(.62,'#4c5630'),(.72,'#7a7247'));x=k.n('MixRGB');s=k.n('MapRange');s.inputs['From Min'].default_value=.02;s.inputs['From Max'].default_value=.1;k.l(mr.outputs[0],s.inputs[0]);k.l(s.outputs[0],x.inputs[0]);k.l(low,x.inputs[1]);k.l(hi,x.inputs[2])
    # bare rock where snow cannot hold
    st=k.n('MapRange');st.inputs['From Min'].default_value=.48;st.inputs['From Max'].default_value=.36;k.l(no.outputs[2],st.inputs[0]);hh=k.n('MapRange');hh.inputs['From Min'].default_value=.45;hh.inputs['From Max'].default_value=.6;k.l(mr.outputs[0],hh.inputs[0]);mu=k.n('Math',operation='MULTIPLY');k.l(st.outputs[0],mu.inputs[0]);k.l(hh.outputs[0],mu.inputs[1]);y=k.n('MixRGB');k.l(mu.outputs[0],y.inputs[0]);k.l(x,y.inputs[1]);y.inputs[2].default_value=lin('#6b6a70')
    m=k.n('MixRGB',blend_type='MULTIPLY');m.inputs[0].default_value=1;k.l(y,m.inputs[1]);k.l(k.ramp(n2,(.36,.5),(.64,1.2)),m.inputs[2]);k.l(m,k.b.inputs['Base Color']);k.bump(n2.outputs[0],1,14);haze(k,None);MATS['hills']=k.m
    for q,hole in((0,0),(1,2850),(2,13500)):
        ax,H=T[f'a{q}'],T[f'h{q}'];
        if q==0:
            # finer near the building
            ax=np.concatenate([np.arange(-3000,-240,12),np.arange(-240,240,4),np.arange(240,3001,12)]).astype(float);X,Y=np.meshgrid(ax,ax);H=ground(X,Y)
        n=len(ax);X,Y=np.meshgrid(ax,ax);Z=H-(X*X+Y*Y)/14.9e6-(0,8,40)[q];v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);c=v[f].mean(1);f=f[np.maximum(abs(c[:,0]),abs(c[:,1]))>=hole]
        me=bpy.data.meshes.new('land');me.from_pydata(v.tolist(),[],f.tolist());me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(k.m);o=bpy.data.objects.new('land',me);bpy.context.collection.objects.link(o)
    w=N('lake').set(Roughness=.07);w.b.inputs['Base Color'].default_value=(.012,.05,.06,1);w.b.inputs['IOR'].default_value=1.33;g=w.n('NewGeometry');z=w.n('TexNoise',_Scale=.35,_Detail=6);w.l(g.outputs['Position'],z.inputs[0]);w.bump(z.outputs[0],.12,.25);haze(w,None)
    me=bpy.data.meshes.new('lake');L=LAKE+4.0;me.from_pydata([(-4500,-900,L),(3200,-900,L),(3200,4200,L),(-4500,4200,L)],[],[(0,1,2,3)]);me.materials.append(w.m);bpy.context.collection.objects.link(bpy.data.objects.new('lake',me))
SRC={}
def grab(n,pick=None):
    """load a Poly Haven plant once; returns meshes with their transform applied, base at zero"""
    if n in SRC:return SRC[n]
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=PH+f'{n}/{n}.gltf');new=[o for o in bpy.data.objects if o not in b];out=[];bpy.context.view_layer.update()
    for o in new:
        if o.type=='MESH':me=o.data.copy();me.transform(o.matrix_world);xs=[v.co for v in me.vertices];cx=sum(v.x for v in xs)/len(xs);cy=sum(v.y for v in xs)/len(xs);z=min(v.z for v in xs);me.transform(__import__('mathutils').Matrix.Translation((-cx,-cy,-z)));out.append((me,max(v.co.z for v in me.vertices),len(me.polygons)))
    for o in new:bpy.data.objects.remove(o)
    SRC[n]=out;return out
def vine(R,leaf,n=520):
    V=[];F=[]
    for _ in range(n):
        s=R.gauss(0,.33);d=R.random()**1.3;x=s;y=.36+.05*math.sin(s*9)+R.gauss(0,.05);z=.1-d*(1.05+.35*math.sin(s*7+1))
        if d<.12:y=R.uniform(-.1,.4);z=.1+R.uniform(0,.15)
        a=Vector((R.gauss(0,1),R.gauss(0,.4),R.gauss(-.6,.5))).normalized();b=a.cross(Vector((0,1,.3))).normalized();w=R.uniform(.035,.07);i=len(V);c=Vector((x,y,z));V+=[tuple(c-a*w),tuple(c+b*w*.7),tuple(c+a*w),tuple(c-b*w*.7)];F.append((i,i+1,i+2,i+3))
    me=bpy.data.meshes.new('vine');me.from_pydata(V,[],F);me.materials.append(leaf);return me
def plant(R,plants,trees):
    leaf=leafmat('leafv','#5d7a2f','#2c4a1c');lf2=leafmat('leaft','#5a7a30','#28451b');lf3=leafmat('leafd','#41602a','#1d3516');bark=plain('bark','#5a4632',.9,.2,8,0,.4)
    V=[vine(R,leaf) for _ in range(5)];K=dict(shrub=grab('shrub_03')+grab('searsia_lucida'),fern=grab('fern_02'),grass=grab('grass_medium_02'),flower=grab('flower_gazania'))
    keep=R
    for i,q in enumerate(plants+ROOF):
        if i==len(plants):R=random.Random(5)      # the roofs draw their own numbers, so nothing else moves
        if q[0]=='vine':
            # hang outwards: try both sides, the wall side is hidden by the slab
            for s in(0,math.pi):inst(R.choice(V),q[1],q[3]+s,q[2]*R.uniform(.8,1.1))
        else:me,h,_=R.choice(K[q[0]]);inst(me,q[1],R.uniform(0,6.28),q[2]/max(h,.05))
    R=keep
    TT=[tree(f'ct{i}',5,.75,40+i,lf2,bark,9000,.085) for i in range(5)]
    for x,y,z,h in trees:inst(R.choice(TT),(x,y,z),R.uniform(0,6.28),h/5)
    if not FOREST:return
    # the forest: cheap trees, many of them
    FT=[tree(f'ft{i}',10,.8,70+i,(lf2,lf3)[i%2],bark,2600+i*300,.34) for i in range(6)];JT=grab('jacaranda_tree')
    rs=np.random.default_rng(3);n=0
    for r0,r1,cnt in((34,130,1500),(130,420,9000),(420,1300,26000)):
        a=rs.uniform(0,2*np.pi,cnt);r=np.sqrt(rs.uniform(r0*r0,r1*r1,cnt));x=r*np.cos(a);y=r*np.sin(a);z=ground(x,y);clump=np.sin(x*.013+1)*np.cos(y*.017)+.4*np.sin(x*.05)*np.sin(y*.043)
        for X,Y,Z,c in zip(x,y,z,clump):
            if Z<LAKE+7 or (abs(X-1)<30 and abs(Y+1)<21) or c<-.55 or (abs(X-ROAD(Y))<7 and Y<0):continue
            inst(FT[rs.integers(6)],(X,Y,Z-.4),rs.uniform(0,6.28),rs.uniform(.6,1.0)*(.9+.5*rs.random()**3));n+=1
    # the far bank: bigger clumps, thick in the folds, thin on the fields
    m=520000;x=rs.uniform(-5200,5200,m);y=rs.uniform(-5000,7000,m);ins=(abs(x)<2850)&(abs(y)<2850);A,HH=T['a1'],T['h1'];st=A[1]-A[0];i=((x-A[0])/st).astype(int);j=((y-A[0])/st).astype(int);u=(x-A[0])/st-i;v=(y-A[0])/st-j;far=(HH[j,i]*(1-u)+HH[j,i+1]*u)*(1-v)+(HH[j+1,i]*(1-u)+HH[j+1,i+1]*u)*v-8
    z=np.where(ins,ground(np.clip(x,-2990,2990),np.clip(y,-2990,2990)),far);cl=np.sin(x*.006+2*np.sin(y*.004))+np.cos(y*.0075+1.5*np.sin(x*.005))+rs.normal(0,.45,m);ok=(z>LAKE+9)&(cl>-.55)&(x*x+y*y>1280**2)&((y>900)|(x*x+y*y<4600**2))
    x,y,z=x[ok],y[ok],z[ok];z=z-(x*x+y*y)/14.9e6-1;n+=len(x);which=rs.integers(0,6,len(x));sc=rs.uniform(1.3,2.3,len(x));an=rs.uniform(0,6.28,len(x))
    for t in range(6):
        k=which==t;r=sc[k]/math.sqrt(2);co=np.stack([np.stack([x[k]+r*np.cos(an[k]+q*math.pi/2),y[k]+r*np.sin(an[k]+q*math.pi/2),z[k]],-1) for q in range(4)],1).reshape(-1,3)
        me=bpy.data.meshes.new('carry');me.from_pydata(co.tolist(),[],np.arange(len(co)).reshape(-1,4).tolist());c=bpy.data.objects.new('carry',me);bpy.context.collection.objects.link(c);c.instance_type='FACES';c.use_instance_faces_scale=True;c.show_instancer_for_render=False
        o=bpy.data.objects.new('far',FT[t]);bpy.context.collection.objects.link(o);o.parent=c
    print('trees',n,'plants',len(plants),flush=True)
ROAD=lambda y:14+10*math.sin(y/38)
MATS={}
def mats(n):
    if n in MATS:return MATS[n]
    f=dict(brick=brick,conc=lambda:plain('conc','#cfc8bb',.75,.08,1.1,0,.12),soffit=lambda:boards('soffit','#a8703f','#7f4e2a'),deck=lambda:boards('deck','#a99a84','#8a7a64'),paver=lambda:slabs(),stone=lambda:plain('stone','#7f776b',.9,.22,1.2,0,.5),brass_=lambda:plain('brass_','#b98a45',.3,.05,4,1),stonef=lambda:slabs(),bronze=lambda:plain('bronze','#2c241c',.35,.05,3,.7),fin=lambda:wood('fin','#a06a3c','#6e4323'),
     gl=glass,sheer=sheer,soil=lambda:plain('soil','#3a2c20',1,.3,6),white=lambda:plain('white','#e4dccd',.9,.04),panel=lambda:wood('panel','#8f5c34','#5f3a20'),lamp=lambda:glow('lamp','#ffc27a',LAMP),line=lambda:glow('line','#ffb866',7),town=lambda:glow('town','#ffb060',26),sofa=lambda:plain('sofa','#8a9a80',.95),throw=lambda:plain('throw','#b0562c',.9),art=lambda:plain('art','#c9782f',.8,.5,3),waterb=lambda:plain('waterb','#20383a',.6),pool=pool,road=lambda:plain('road','#8b8275',.95,.15,.6,0,.2))
    MATS[n]=f[n]();return MATS[n]
LAMP=9;FOREST=True
def boards(name,a,b):
    k=N(name).set(Roughness=.55);u=k.uv();w=k.n('TexBrick',_Scale=1,_Mortar_Size=.004,_Brick_Width=2.4,_Row_Height=.14,offset=.37);w.inputs['Color1'].default_value=lin(a);w.inputs['Color2'].default_value=lin(b);w.inputs['Mortar'].default_value=lin('#2a1a10');k.l(u,w.inputs[0]);k.l(w,k.b.inputs['Base Color']);return k.m
def slabs():
    k=N('stonef').set(Roughness=.8);u=k.uv();w=k.n('TexBrick',_Scale=1,_Mortar_Size=.006,_Brick_Width=1.2,_Row_Height=.6,offset=.5);w.inputs['Color1'].default_value=lin('#b0a595');w.inputs['Color2'].default_value=lin('#988c7b');w.inputs['Mortar'].default_value=lin('#4e463c');k.l(u,w.inputs[0]);z=k.n('TexNoise',_Scale=3,_Detail=10);k.l(u,z.inputs[0]);m=k.n('MixRGB',blend_type='MULTIPLY');m.inputs[0].default_value=1;k.l(w,m.inputs[1]);k.l(k.ramp(z,(.3,.78),(.7,1.12)),m.inputs[2]);k.l(m,k.b.inputs['Base Color']);k.bump(z.outputs[0],.2,.01);return k.m
def pool():
    k=N('pool').set(Roughness=.02);k.b.inputs['Base Color'].default_value=(.01,.03,.03,1);k.b.inputs['IOR'].default_value=1.33;g=k.n('NewGeometry');z=k.n('TexNoise',_Scale=2.2,_Detail=3);k.l(g.outputs['Position'],z.inputs[0]);k.bump(z.outputs[0],.05,.02);return k.m
def sheer():
    k=N('sheer');d=k.n('BsdfTranslucent');d.inputs[0].default_value=(.9,.87,.8,1);e=k.n('BsdfDiffuse');e.inputs[0].default_value=(.85,.81,.73,1);t=k.n('BsdfTransparent');a=k.n('MixShader',_Fac=.5);b=k.n('MixShader',_Fac=.25);k.l(d,a.inputs[1]);k.l(e,a.inputs[2]);k.l(a,b.inputs[1]);k.l(t,b.inputs[2]);k.l(b,k.o.inputs[0]);return k.m
def front(R,plants,trees):
    """the garden below the arrival court"""
    for _ in range(900):
        x=R.uniform(-30,32);y=-20-14*R.random()**1.5;k=math.sin(x*.5)+math.cos(y*.7+x*.2)
        if abs(x-ROAD(y))<4.2 or abs(x-1)<5.5 and y>-22.5 or k<-.5:continue
        plants.append((('grass','grass','shrub','fern','flower')[int((k+R.random())*2)%5],(x,y,float(ground(x,y))),R.uniform(.5,1.5)))
    for x,y,h in((-14,-25,7),(-22,-22.5,8),(-6,-29,7.5),(26,-24,8.5),(4,-31,7),(-27,-29,9),(22,-31,9)):trees.append((x,y,float(ground(x,y)),h))
def houses():
    """the town across the lake: only seen from far away"""
    rs=np.random.default_rng(9);a,H=T['a0'],T['h0'];g=[(T['a1'],T['h1'])][0];n=0
    for c in('#d9d3c6','#c9b8a0','#b9c3c4','#c79a7a'):MATS['t'+c]=plain('t'+c,c,.9)
    MATS['troof']=plain('troof','#9a5a44',.8);cs=['t#d9d3c6','t#c9b8a0','t#b9c3c4','t#c79a7a'];A,HH=g;st=A[1]-A[0]
    for _ in range(60000):
        x,y=rs.uniform(-3500,8500),rs.uniform(300,8000);i,j=int((x-A[0])/st),int((y-A[0])/st);z=HH[j,i];sl=abs(HH[j,i+1]-HH[j,i-1])+abs(HH[j+1,i]-HH[j-1,i])
        flat=sl<9 and x>800
        if z<LAKE+14 or z>LAKE+500 or sl>45 or (not flat and rs.random()>.2):continue
        if max(abs(x),abs(y))<2850:z=float(ground(x,y))
        else:z-=8
        z-=(x*x+y*y)/14.9e6;w,d,h=rs.uniform(4,8),rs.uniform(4,8),rs.choice((3,6,9,9,12)) if flat else rs.choice((3,6));box(cs[rs.integers(4)],x-w,y-d,z-5,x+w,y+d,z+h,'b')
        if rs.random()<.75:q=rs.uniform(-.7,.7);hh=rs.uniform(1,max(1.5,h-1.6));box('town',x+q*w-.9,y-d-.15,z+hh,x+q*w+.9,y-d-.05,z+hh+1.5);box('town',x-w-.15,y+q*d-.9,z+hh,x-w-.05,y+q*d+.9,z+hh+1.5)
        if rs.random()<.3:box('troof',x-w-.5,y-d-.5,z+h,x+w+.5,y+d+.5,z+h+.8,'b')
        n+=1
    print('houses',n)
def road():
    ys=[-20-i*4 for i in range(80)];p=[(ROAD(y),y) for y in ys]
    for (a,b),(c,d) in zip(p,p[1:]):
        za,zc=float(ground(a,b)),float(ground(c,d));quad('road',[(a-3,b,za+.12),(a+3,b,za+.12),(c+3,d,zc+.12),(c-3,d,zc+.12)])
def haze_town():
    for n,m in MATS.items():
        if n.startswith('t#') or n=='troof':
            k=N.__new__(N);k.m=m;k.t=m.node_tree;k.b=next(q for q in k.t.nodes if q.type=='BSDF_PRINCIPLED');k.o=next(q for q in k.t.nodes if q.type=='OUTPUT_MATERIAL');haze(k,None)
def setup(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.max_bounces=7;c.diffuse_bounces=3;c.glossy_bounces=4;c.transparent_max_bounces=20;c.sample_clamp_indirect=8;c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=w,h;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True;s.world=bpy.data.worlds.new('w');s.world.use_nodes=True;return s
def light(s,alt,az,exp,dens=1.):
    n=s.world.node_tree;n.nodes.clear();sk=n.nodes.new('ShaderNodeTexSky');bg=n.nodes.new('ShaderNodeBackground');o=n.nodes.new('ShaderNodeOutputWorld');ids=[e.identifier for e in sk.bl_rna.properties['sky_type'].enum_items];sk.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in ids else 'NISHITA';sk.sun_disc=False;sk.sun_elevation=math.radians(max(alt,-5));sk.sun_rotation=math.radians(az);sk.altitude=900
    for k,v in(('air_density',1.),('aerosol_density',.7*dens),('dust_density',.7*dens),('ozone_density',2.)):
        if hasattr(sk,k):setattr(sk,k,v)
    # thin high cloud, painted into the sky
    tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.3,1.3,6);n.links.new(tc.outputs['Generated'],mp.inputs[0]);z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.7;z.inputs['Detail'].default_value=9;z.inputs['Roughness'].default_value=.58;z.inputs['Distortion'].default_value=.5;n.links.new(mp.outputs[0],z.inputs[0]);r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.52;r.color_ramp.elements[1].position=.78;r.color_ramp.elements[1].color=(.7,.7,.7,1);n.links.new(z.outputs[0],r.inputs[0]);mx=n.nodes.new('ShaderNodeMixRGB');n.links.new(r.outputs[0],mx.inputs[0]);n.links.new(sk.outputs[0],mx.inputs[1])
    m=1/max(.02,math.sin(math.radians(max(alt,.6)))+.15*(max(alt,.6)+3.885)**-1.253);t=[math.exp(-k*m) for k in(.10,.17,.33)];day=max(0,min(1,(alt+3)/14));mx.inputs[2].default_value=(11*day*t[0]/.86,10.6*day*t[1]/.8+.02,11*day*t[2]/.68+.05,1)
    n.links.new(mx.outputs[0],bg.inputs[0]);n.links.new(bg.outputs[0],o.inputs[0]);bg.inputs[1].default_value=.075 if alt<3 else .1
    L=bpy.data.lights.get('sun') or bpy.data.lights.new('sun','SUN');O=bpy.data.objects.get('sun') or bpy.data.objects.new('sun',L)
    if O.name not in bpy.context.collection.objects:bpy.context.collection.objects.link(O)
    L.color=(1,t[1]/t[0],t[2]/t[0]);L.energy=6.4*t[0]*max(0,min(1,(alt+.5)/2));L.angle=.0093;a,b=math.radians(az),math.radians(alt);v=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)));O.rotation_euler=v.to_track_quat('Z','Y').to_euler();s.view_settings.exposure=exp
    on=1 if alt<3 else 0
    for g,(d,e) in dict(line=(.15,3.6),town=(0,9),lamp=(2.5,5.5)).items():
        m_=bpy.data.materials.get(g)
        if m_:
            for q in m_.node_tree.nodes:
                if q.type=='EMISSION':q.inputs[1].default_value=(d,e)[on]
    hz=(.42*.75*t[0]*max(.02,day)+.006,.58*.75*t[1]*max(.02,day)+.012,.82*.75*t[2]*max(.02,day)+.03,1)
    for m_ in bpy.data.materials:
        e=m_.node_tree and m_.node_tree.nodes.get('haze')
        if e:e.inputs[0].default_value=hz;e.inputs[1].default_value=.5
def cam(s,p,t,lens,sy=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=200000;c.shift_y=sy;o=bpy.data.objects.new('cam',c);o.location=p;d=Vector(t)-Vector(p);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);s.camera=o
def orbit(a,r,h,tz=40):a=math.radians(a);return (1+r*math.sin(a),r*math.cos(a),h),(1,0,tz)
def make(w,h,spp,forest=True):
    s=setup(w,h,spp);R=random.Random(7);plants=[];trees=[];dark={(f,x) for f in range(NF) for x in(-1,1) if R.random()<.22};L=lambda f,x:(f,x) not in dark
    for f in range(NF):moved(f,lambda P,TR,f=f:storey(f,R,P,TR,L),plants,trees);moved(f,lambda P,TR,f=f:top(f,P),ROOF,[])
    moved(NF-1,lambda P,TR:crown(R,P,TR),plants,trees);base(R,plants,trees);front(R,plants,trees);road();houses();flush(mats);land();haze_town();plant(R,plants,trees);return s
if __name__=='__main__':
    # world.py out w h spp  name:camAz:dist:height:target:lens:sunalt:sunaz:exp ...
    import time
    out,w,h,spp=sys.argv[1],*[int(v) for v in sys.argv[2:5]];t0=time.time();s=make(w,h,spp);print('built',round(time.time()-t0),flush=True)
    for j in sys.argv[5:]:
        n,*v=j.split(':');v=[float(q) for q in v];t0=time.time();light(s,v[5],v[6],v[7]);p,t=orbit(*v[:4]);cam(s,p,t,v[4]);s.render.filepath=f'{out}/{n}.png';bpy.ops.render.render(write_still=True);print('T',n,round(time.time()-t0),'s',flush=True)
