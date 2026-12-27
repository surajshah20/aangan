"""Drone flights. fly.py out w h spp day|dusk floor:key,key,... ...   The last key is rendered large: it is the open plan itself."""
from world import *
import tower,time,importlib.util
from mathutils import Matrix
from path import key,WH,LAST
sp=importlib.util.spec_from_file_location('home12',HERE+'/../home/home.py');SHOWHOME=importlib.util.module_from_spec(sp);sp.loader.exec_module(SHOWHOME);tower.SHOW=None
out,w,h,spp=sys.argv[1],*[int(v) for v in sys.argv[2:5]];MODES=sys.argv[5].split(',');os.makedirs(out,exist_ok=True);dusk=False
# ---- the same tower as in the ring pictures, storey by storey, with a second, clear version of each storey
s=setup(w,h,spp);s.cycles.diffuse_bounces=3;R=random.Random(7);pl=[];tr=[];dark={(f,x) for f in range(NF) for x in(-1,1) if R.random()<.22};L=lambda f,x:(f,x) not in dark
want=sorted({int(a.split(':')[0]) for a in sys.argv[6:]});full={};bare={}
for f in range(NF):
    st=R.getstate();moved(f,lambda P,TR,f=f:storey(f,R,P,TR,L),pl,tr);end=R.getstate();full[f]=flush(mats,f's{f}_')
    if f and block(f-1)!=block(f):moved(f-1,lambda P,TR,f=f:top(f-1,P),ROOF,[]);full[f]+=flush(mats,f'r{f}_')
    if f in want:R.setstate(st);tower.BARE=f;moved(f,lambda P,TR,f=f:storey(f,R,P,TR,L),[],[]);tower.BARE=None;bare[f]=flush(mats,f'b{f}_');R.setstate(end)
moved(NF-1,lambda P,TR:crown(R,P,TR),pl,tr);full[NF]=flush(mats,'crown_')
base(R,pl,tr);road();houses();flush(mats);land();haze_town()
# the nearer forest goes in as instances on faces, like the far one: far fewer objects to go through for every picture
import world,collections
grove=collections.defaultdict(list);single=world.inst
def inst(me,loc,rz=0,s=1):
    if not me.name.startswith('ft'):return single(me,loc,rz,s)
    x,y,z=loc;r=s/math.sqrt(2);grove[me.name]+=[(x+r*math.cos(rz+math.pi/4*(5+2*q)),y+r*math.sin(rz+math.pi/4*(5+2*q)),z) for q in range(4)]
world.inst=inst;plant(R,pl,tr);world.inst=single
for n,co in grove.items():
    me=bpy.data.meshes.new('grove');me.from_pydata(co,[],[(k,k+1,k+2,k+3) for k in range(0,len(co),4)]);c=bpy.data.objects.new('grove',me);bpy.context.collection.objects.link(c);c.instance_type='FACES';c.use_instance_faces_scale=True;c.show_instancer_for_render=False
    o=bpy.data.objects.new('tree',bpy.data.meshes[n]);bpy.context.collection.objects.link(o);o.parent=c
for o in list(bpy.data.objects):
    x,y,z=o.location
    if o.type=='MESH' and z>GH-.2 and abs(x)<20 and abs(y)<18 and not o.name.startswith('s'+'_'):full[min(NF,int((z-GH+.2)/FH))].append(o)
H=SHOWHOME;before=set(bpy.data.objects);H.interior(random.Random(4));flush(mats,'home');H.lamps(dusk,.8);C=bpy.data.collections.new('home')
for o in [o for o in bpy.data.objects if o not in before]:
    for c in list(o.users_collection):c.objects.unlink(o)
    C.objects.link(o)
back=Matrix.Translation((-H.OX,-H.OY,-H.Z));homes={}
for f in want:
    ox,oy=OFF[block(f)];M=Matrix.Translation((ox,oy,zf(f)))@Matrix.Rotation(math.pi/2*TURN[block(f)],4,'Z');homes[f]=[]
    for a in(0,math.pi):
        e=bpy.data.objects.new('h',None);e.instance_type='COLLECTION';e.instance_collection=C;e.matrix_world=M@Matrix.Rotation(a,4,'Z')@(Matrix.Identity(4) if f%2 else Matrix.Scale(-1,4,(0,1,0)))@back;bpy.context.collection.objects.link(e);homes[f].append(e)
s.view_layers[0].use_pass_z=True;print('built',flush=True)
def put(o,v):
    if o.hide_render!=v:o.hide_render=v
def show(f,cut):
    for q,l in full.items():
        for o in l:put(o,bool(cut and (q>f or q==f and o.name.startswith(f's{f}_'))))
    for q in want:
        for o in bare[q]+homes[q]:put(o,not(cut and q==f))
cam(s,(0,0,0),(1,0,0),32);C0=s.camera
def aim(p,t,l):C0.data.lens=l;C0.location=p;C0.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
# everything seen with the tower whole comes first: between those pictures only the camera moves
jobs=[(int(a.split(':')[0]),k) for a in sys.argv[6:] for k in a.split(':')[1].split(',')];whole=lambda k:k.isdigit() and int(k)<=WH
first=[11,14];jobs.sort(key=lambda q:(q[0] not in first,q[1]=="up",not whole(q[1]),q[0]))
for mode in MODES:
    dusk=mode=='dusk';light(s,*((26,232,2.15) if not dusk else (-1.2,245,4.35)));H.lamps(dusk,.8)
    for f,k in jobs:
        lid=k=='up';j=WH if lid else int(k.rstrip('c'));cut=not lid and (k.endswith('c') or j>WH);n=f'{out}/{mode}_{f:02d}_'+('up' if lid else f'{j:02d}{"c" if j==WH and cut else ""}')
        if os.path.exists(n+'.png'):continue
        t0=time.time();show(f,cut);p,t,l=key(f,j);u=j/LAST;s.view_settings.exposure=2.15+.15*u if not dusk else 4.35-.25*u;aim(p,t,l)
        if lid:
            # only the floors that will be lifted, on nothing; everything else still throws its light and shade on them
            top={o for q,l_ in full.items() if q>f for o in l_};hid=[o for o in bpy.data.objects if o not in top and o.visible_camera]
            for o in hid:o.visible_camera=False
            s.render.film_transparent=True
        big=j==LAST;s.render.resolution_x,s.render.resolution_y=(1600,1000) if big else (w,h);s.cycles.samples=spp+7 if big else spp
        bpy.ops.render.render();r=bpy.data.images['Render Result'];i=s.render.image_settings
        if not dusk:i.media_type='MULTI_LAYER_IMAGE';i.file_format='OPEN_EXR_MULTILAYER';r.save_render(n+'.exr',scene=s)
        i.media_type='IMAGE';i.file_format='PNG';i.color_mode='RGBA' if lid else 'RGB';r.save_render(n+'.png',scene=s)
        if lid:
            for o in hid:o.visible_camera=True
            s.render.film_transparent=False
        print('T',n,round(time.time()-t0),flush=True)
