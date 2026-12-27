import sys,os,time,numpy as np
from kit import *
import house;from house import W,D,GH,FH,NF
from sun import sun
HERE=os.path.dirname(os.path.abspath(__file__))
def setup(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.max_bounces=8;c.diffuse_bounces=4;c.transparent_max_bounces=24;c.sample_clamp_indirect=8;c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=w,h;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;return s
def daylight(s,month,hour,exp=0):
    alt,az=sun(month,21,hour);n=s.world.node_tree;n.nodes.clear();sk=n.nodes.new('ShaderNodeTexSky');bg=n.nodes.new('ShaderNodeBackground');o=n.nodes.new('ShaderNodeOutputWorld')
    sk.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in [e.identifier for e in sk.bl_rna.properties['sky_type'].enum_items] else 'NISHITA'
    sk.sun_disc=False;sk.sun_elevation=math.radians(max(alt,-4));sk.sun_rotation=math.radians(az);sk.altitude=1300
    for k,v in(('air_density',1.1),('aerosol_density',1.6),('dust_density',1.6),('ozone_density',1.6)):
        if hasattr(sk,k):setattr(sk,k,v)
    n.links.new(sk.outputs[0],bg.inputs[0]);n.links.new(bg.outputs[0],o.inputs[0]);bg.inputs[1].default_value=.075
    # the sun itself: colour and strength fall away as it nears the ridge
    L=bpy.data.lights.get('sun') or bpy.data.lights.new('sun','SUN');O=bpy.data.objects.get('sun') or bpy.data.objects.new('sun',L)
    if O.name not in bpy.context.collection.objects:bpy.context.collection.objects.link(O)
    m=1/max(.02,math.sin(math.radians(max(alt,.6)))+.15*(max(alt,.6)+3.885)**-1.253);t=[math.exp(-k*m) for k in(.10,.17,.33)];L.color=(1,t[1]/t[0],t[2]/t[0]);L.energy=6.4*t[0]*max(0,min(1,(alt+.5)/2));L.angle=.0093
    a,b=math.radians(az),math.radians(alt);v=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)));O.rotation_euler=v.to_track_quat('Z','Y').to_euler();s.view_settings.exposure=exp;return alt,az
MATS={}
def mats(n):
    if n in MATS:return MATS[n]
    f=dict(brick=brick,concrete=lambda:plain('concrete','#b9b2a6',.8,.14,1.3,0,.25),wood=wood,frame=lambda:plain('frame','#2b2723',.4,.05),glass=glass,steel=lambda:plain('steel','#26241f',.4,.05,3,.6),plaster=lambda:plain('plaster','#e6ddcd',.9,.04),plaster2=lambda:plain('plaster2','#d6b48a',.9,.05),floor=lambda:wood('floor','#a5744a','#7c5231',.4),
     sofa=lambda:plain('sofa','#b9a68a',.9),sheer=lambda:sheer(),glow=lambda:glow('glow','#ffb765',26),stone=lambda:plain('stone','#8d877c',.8,.2,2,0,.3),tile=lambda:plain('tile','#a4583b',.8,.2,2),road=lambda:plain('road','#6d675f',.95,.15,.6,0,.3),earth=lambda:plain('earth','#8c7a5c',1,.3,.4,0,.4),grass=lambda:plain('grass','#6d7440',1,.35,1.2,0,.5),
     tank=lambda:plain('tank','#151515',.45),panel=lambda:plain('panel','#10182a',.15),dark=lambda:plain('dark','#20262a',.2),h0=lambda:aged('h0','#cbbfa9'),h1=lambda:aged('h1','#b58f74'),h2=lambda:aged('h2','#8f5a45'),h3=lambda:aged('h3','#b3aa9b'),h4=lambda:aged('h4','#c4a880'),h5=lambda:aged('h5','#94968c'),**{'wash%d'%i:(lambda c=c,i=i:plain('wash%d'%i,c,.9)) for i,c in enumerate(('#e9e4da','#a8443a','#3f5f7d','#d7a441'))},pot=lambda:plain('pot','#b0603d',.8))
    MATS[n]=f[n]();return MATS[n]
def aged(name,c):
    '''painted plaster after a few monsoons: grey streaks running down, dirt in patches'''
    k=N(name).set(Roughness=.92);g=k.n('NewGeometry');m=k.n('Mapping');m.inputs['Scale'].default_value=(1.6,1.6,.13);k.l(g.outputs['Position'],m.inputs[0]);a=k.n('TexNoise',_Scale=1.5,_Detail=7,_Roughness=.65);k.l(m,a.inputs[0]);b=k.n('TexNoise',_Scale=.35,_Detail=8,_Roughness=.7);k.l(g.outputs['Position'],b.inputs[0]);r1=k.ramp(a,(.3,.55),(.6,1.0));r2=k.ramp(b,(.3,.72),(.68,1.08));x=k.n('MixRGB',blend_type='MULTIPLY');x.inputs[0].default_value=1;x.inputs[1].default_value=lin(c);k.l(r1,x.inputs[2]);y=k.n('MixRGB',blend_type='MULTIPLY');y.inputs[0].default_value=1;k.l(x,y.inputs[1]);k.l(r2,y.inputs[2]);k.l(y,k.b.inputs['Base Color']);k.bump(b.outputs[0],.2,.02);return k.m
def sheer():
    k=N('sheer');d=k.n('BsdfTranslucent');d.inputs[0].default_value=(.9,.87,.8,1);e=k.n('BsdfDiffuse');e.inputs[0].default_value=(.85,.81,.73,1);t=k.n('BsdfTransparent');a=k.n('MixShader',_Fac=.5);b=k.n('MixShader',_Fac=.3);k.l(d,a.inputs[1]);k.l(e,a.inputs[2]);k.l(a,b.inputs[1]);k.l(t,b.inputs[2]);k.l(b,k.o.inputs[0]);return k.m
def curtain(m,x0,x1,y,z0,z1):house.curtain(x0,x1,y,z0,z1,m)
def cyl(m,x,y,z,r,h,n=20):
    p=[(x+r*math.cos(6.2832*i/n),y+r*math.sin(6.2832*i/n)) for i in range(n+1)]
    for (a,b),(c,d) in zip(p,p[1:]):quad(m,[(a,b,z),(c,d,z),(c,d,z+h),(a,b,z+h)]);quad(m,[(a,b,z+h),(c,d,z+h),(x,y,z+h),(x,y,z+h)])
def terrain():
    t=np.load(HERE+'/../data/terrain.npz');k=N('hills').set(Roughness=1);g=k.n('NewGeometry');sx=k.n('SeparateXYZ');k.l(g.outputs['Position'],sx.inputs[0]);mr=k.n('MapRange');mr.inputs['From Min'].default_value=0;mr.inputs['From Max'].default_value=6500;k.l(sx.outputs[2],mr.inputs[0]);nz=k.n('TexNoise',_Scale=.0016,_Detail=8);k.l(g.outputs['Position'],nz.inputs[0]);ad=k.n('Math',operation='MULTIPLY_ADD');k.l(nz.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.16;k.l(mr.outputs[0],ad.inputs[2])
    r=k.ramp(ad.outputs[0],(.08,'#8c8460'),(.16,'#4c5a35'),(.4,'#59593f'),(.62,'#7b7468'),(.7,'#eef2f6'))
    # distance haze, thicker low in the valley
    cd=k.n('CameraData');e=k.n('Math',operation='MULTIPLY');e.inputs[1].default_value=-1/21000;k.l(cd.outputs['View Distance'],e.inputs[0]);ex=k.n('Math',operation='EXPONENT');k.l(e,ex.inputs[0]);k.l(r,k.b.inputs['Base Color']);em=k.n('Emission');em.name='haze';em.inputs[0].default_value=(.55,.66,.8,1);mx=k.n('MixShader');k.l(ex,mx.inputs[0]);k.l(em,mx.inputs[1]);k.l(k.b,mx.inputs[2]);k.l(mx,k.o.inputs[0]);MATS['hills']=k.m
    for ax,H,hole in((t['nx'],t['nh'],700),(t['fx'],t['fh'],13500)):
        n=len(ax);X,Y=np.meshgrid(ax,ax);d2=X*X+Y*Y;Z=H-d2/14.9e6-(0 if hole<1e3 else 30);v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);c=v[q].mean(1);keep=np.maximum(abs(c[:,0]),abs(c[:,1]))>hole;q=q[keep]
        me=bpy.data.meshes.new('hills');me.from_pydata(v.tolist(),[],q.tolist());me.polygons.foreach_set('use_smooth',[True]*len(q));me.materials.append(k.m);o=bpy.data.objects.new('hills',me);bpy.context.collection.objects.link(o)
def town(R):
    """the neighbours: they matter, because they are what takes the winter sun away"""
    def h(x,y,w,d,n,m,near):
        z=0;box(m,x-w,y-d,-6,x+w,y+d,n*3)
        for f in range(1,n+1):box('h3',x-w-.12,y-d-.12,f*3-.16,x+w+.12,y+d+.12,f*3+.03)
        for f in range(n):
            for s in(-1,1):
                k=max(1,int(w/1.5))
                for i in range(k):
                    a=x-w+(i+.5)*2*w/k;q=y+s*d;box('dark',a-.55,q-.03,f*3+.9,a+.55,q+.03,f*3+2.3)
                    if near:
                        box('h3',a-.68,q-.14,f*3+.78,a+.68,q+.14,f*3+.88);box('h3',a-.72,q-.4,f*3+2.36,a+.72,q+.4,f*3+2.44)
                        for u in(-.57,-.03,.51):box('h0',a+u,q-.06,f*3+.9,a+u+.06,q+.06,f*3+2.3)
                k=max(1,int(d/1.7))
                for i in range(k):a=y-d+(i+.5)*2*d/k;q=x+s*w;box('dark',q-.03,a-.55,f*3+.9,q+.03,a+.55,f*3+2.3)
        z=n*3
        for a in((x-w,y-d,x+w,y-d+.12),(x-w,y+d-.12,x+w,y+d),(x-w,y-d,x-w+.12,y+d),(x+w-.12,y-d,x+w,y+d)):box(m,a[0],a[1],z,a[2],a[3],z+.8)
        if R.random()<.7:sx=x+R.choice((-1,1))*(w-1.6);sy=y+R.choice((-1,1))*(d-1.8);box(m,sx-1.5,sy-1.6,z,sx+1.5,sy+1.6,z+2.5);box('h3',sx-1.7,sy-1.8,z+2.5,sx+1.7,sy+1.8,z+2.62);cyl('tank',sx,sy,z+2.62,.6,1.25,14)
        if near and R.random()<.7:
            for i in range(R.randint(3,7)):cyl('pot',x-w+.5+i*.6,y-d+.45,z,.17,.3,10)
        if near and R.random()<.6:
            y0=y+R.uniform(-1,1.5);box('steel',x-2.4,y0,z,x-2.36,y0+.04,z+1.9);box('steel',x+2.36,y0,z,x+2.4,y0+.04,z+1.9);box('steel',x-2.4,y0,z+1.86,x+2.4,y0+.015,z+1.875);q=x-2.2
            while q<x+1.7:l=R.uniform(.4,1);curtain('wash%d'%R.randrange(4),q,q+l,y0,z+1.86-R.uniform(.7,1.3),z+1.86);q+=l+.12
        if R.random()<.4:box('panel',x-1,y-d+.8,z+.5,x+1,y-d+2,z+.56)
    g=13.5
    for i in range(-46,47):
        for j in range(-46,47):
            x,y=i*g+R.uniform(-1.2,1.2),j*g+R.uniform(-1.2,1.2);r=math.hypot(x,y)
            if r>640 or (abs(x)<19 and -31<y<15) or R.random()<.13 or abs(y+21)<5 or abs(x-22)<4:continue
            if -95<y<-26 and abs(x)<60*(-y/70):
                if R.random()<.4:continue
            n=R.choice((2,3,3,3,4,4,5));h(x,y,R.uniform(3.6,5.6),R.uniform(3.8,5.8),min(n,3) if r<45 else n,'h%d'%R.choice((0,0,1,1,2,2,3,4,5)),r<90)
    quad('earth',[(-800,-800,-.32),(800,-800,-.32),(800,800,-.32),(-800,800,-.32)],[(-800,-800),(800,-800),(800,800),(-800,800)])
    box('road',-300,-26,-.4,300,-17,-.28);box('stone',-60,-17,-.4,60,-15.4,-.16);box('grass',-18,-15.4,-.4,18,9,-.2);box('stone',-2,-15.4,-.4,2,-5.5,-.12);wall('h0','x',-18,18,-15.4,-15.16,-.3,1.1,[(-2.6,2.6,-.3,1.1)])
def grab(n):
    """join a scanned plant into meshes that can be placed many times"""
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=HERE+f'/../ph/m/{n}/{n}.gltf');new=[o for o in bpy.data.objects if o not in b];bpy.context.view_layer.update();out=[]
    for o in new:
        if o.type=='MESH':
            me=o.data.copy();me.transform(o.matrix_world);xs=[v.co for v in me.vertices];cx=sum(v.x for v in xs)/len(xs);cy=sum(v.y for v in xs)/len(xs)
            if n!='jacaranda_tree' and n!='tree_small_02':me.transform(__import__('mathutils').Matrix.Translation((-cx,-cy,0)))
            out.append(me)
    for o in new:bpy.data.objects.remove(o)
    return out
def trees(R):
    J,T,Sh,Se=[grab(n) for n in('jacaranda_tree','tree_small_02','shrub_03','searsia_lucida')];HT=lambda L:max(v.co.z for m in L for v in m.vertices)
    hj,ht,hs,he=HT(J),HT(T),HT(Sh),HT(Se);print('heights',round(hj,1),round(ht,1),round(hs,1),round(he,1),[len(q) for q in(J,T,Sh,Se)])
    def put(L,h0,x,y,z,h,one=False):
        rz=R.uniform(0,6.28)
        for m in([R.choice(L)] if one else L):inst(m,(x,y,z),rz,h/h0)
    for x,y,h in((-14.5,-10.5,9.5),(15.2,-11.8,7.5)):put(J,hj,x,y,-.25,h)
    for x,y,h in((15.5,-2,8),(-16.2,1,8.5),(-15.8,-4.6,6)):put(T,ht,x,y,-.25,h)
    for i in range(80):x=R.choice((-1,1))*R.uniform(3,17.4);put(*((Sh,hs) if R.random()<.6 else (Se,he)),x,-14.5+R.uniform(-.2,.7),-.25,R.uniform(1.0,1.7),True)
    for i in range(16):s=R.choice((-1,1));put(Sh,hs,s*R.uniform(9.9,10.6),R.uniform(-5,4),-.25,R.uniform(.5,1),True)
    for i in range(110):
        a,r=R.uniform(0,6.283),R.uniform(36,420);put(T,ht,r*math.cos(a),r*math.sin(a),-.3,R.uniform(6,11))
    z=GH+NF*FH
    for x in(-8.7,-7.6,-6,-4.6,3.4,5.2,7.6,8.7):cyl('pot',x,-5,z,.24,.42,16);put(Sh,hs,x,-5,z+.4,R.uniform(.7,1.2),True)
    for f in range(NF):
        for s in(1,-1):
            a,b=house.living(f,s)
            for _ in range(R.choice((2,3,4))):x=R.uniform(a+.4,b-.4);cyl('pot',x,-D-1.25,GH+f*FH,.16,.3,14);put(*R.choice(((Sh,hs),(Se,he))),x,-D-1.25,GH+f*FH+.28,R.uniform(.7,1.15),True)
def cam(s,loc,look,lens,shift=(0,0)):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=2e5;c.clip_start=.05;c.shift_x,c.shift_y=shift;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.camera=o;return o
def haze(alt):
    e=MATS['hills'].node_tree.nodes['haze'];k=max(0,min(1,(alt+3)/18));e.inputs[0].default_value=(.95-.4*k,.62+.05*k,.5+.32*k,1);e.inputs[1].default_value=.08+.75*k
def exterior(w,h,spp,lit=False):
    s=setup(w,h,spp);R=random.Random(11);z=building(None,lit);cyl('tank',-5.2,3.4,z+.5,.75,1.5,24);box('steel',-6,2.6,z,-4.4,4.2,z+.5)
    for x in(-8.3,-6.4):
        quad('panel',[(x,-3.6,z+.35),(x+1.6,-3.6,z+.35),(x+1.6,-2.2,z+1.25),(x,-2.2,z+1.25)]);box('steel',x-.05,-2.15,z+1.2,x+1.65,-1.8,z+1.55)
    town(R);trees(R);flush(mats);terrain();cam(s,(25,-45,15.5),(.4,0,11.6),37,(0,.02));return s
if __name__=='__main__':
    out,w,h,spp,month=sys.argv[1],*[int(v) for v in sys.argv[2:6]];s=exterior(w,h,spp,False)
    for t in sys.argv[6:]:
        t0=time.time();a=daylight(s,month,float(t),.45);haze(a[0]);s.render.filepath=f'{out}/ext_{month}_{t}.png';bpy.ops.render.render(write_still=True);print('T',t,a,round(time.time()-t0),'s',flush=True)
