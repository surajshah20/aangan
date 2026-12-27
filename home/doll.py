"""One floor opened from above. Both homes furnished, the floors above lifted away as a separate layer.
doll.py out w h spp [fast] parity:turn ..."""
from home import *
import time
from mathutils import Matrix
PICK={(1,0):11,(0,0):10,(1,1):7,(0,1):6}
def one(w,h,spp,par,turn,full=True):
    f=PICK[(par,turn)];tower.SHOW=None;tower.BARE=f;s=setup(w,h,spp);s.cycles.diffuse_bounces=4;R=random.Random(7);pl=[];tr=[]
    lo=[];before=set()
    for q in range(max(0,f-6),f+1):moved(q,lambda A,B_,q=q:storey(q,R,A,B_,lambda f,x:q<f0[0]),pl,tr)
    flush(mats,'base');before=set(bpy.data.objects);interior(random.Random(4));flush(mats,'home');ob=[o for o in bpy.data.objects if o not in before]
    lamps(False);ob=[o for o in bpy.data.objects if o not in before];C=bpy.data.collections.new('home')
    for o in ob:
        C.objects.link(o)
        for c in list(o.users_collection):
            if c is not C:c.objects.unlink(o)
    ox,oy=OFF[block(f)];M=Matrix.Translation((ox,oy,zf(f)))@Matrix.Rotation(PI/2*turn,4,'Z');back=Matrix.Translation((-OX,-OY,-Z))
    for a in(0,PI):
        e=bpy.data.objects.new('h',None);e.instance_type='COLLECTION';e.instance_collection=C;e.matrix_world=M@Matrix.Rotation(a,4,'Z')@(Matrix.Identity(4) if par else Matrix.Scale(-1,4,(0,1,0)))@back;bpy.context.collection.objects.link(e)
    if full:houses();flush(mats)
    base=set(bpy.data.objects)
    # the lid: two storeys above
    P2=[];T2=[]
    moved(f+1,lambda A,B_:storey(f+1,R,A,B_,lambda f,x:True),P2,T2);moved(f+2,lambda A,B_:roofing(f+2,R,A,B_),P2,T2)
    flush(mats,'lid');import world
    world.FOREST=False;b=set(bpy.data.objects);plant(R,P2,T2);lid=[o for o in bpy.data.objects if o not in base]
    land();
    if full:haze_town()
    world.FOREST=full;plant(R,pl,tr);return s,f,lid
f0=[0]
def roofing(q,R,A,T):
    # the closed lid: just the next floor's deck, its courtyards and its green edge
    ox,oy=tower.plate(q);z=zf(q);ax,ay=HX-NX,HY-NY;tower.slab(q,R,A);t={}
    for s in(-1,1):tower.rail(ox+s*(HX+OUT-.32),oy-ay,ox+s*(HX+OUT-.32),oy+ay,z,R,A,1);tower.rail(ox-ax,oy+s*(HY+OUT-.32),ox+ax,oy+s*(HY+OUT-.32),z,R,A,1)
    for sx,sy in tower.yard(q):tx,ty=ox+sx*(ax+NX*.62),oy+sy*(ay+NY*.62);tower.strip('conc',tx-1.15,ty-1.15,tx+1.15,ty+1.15,z,z+.5);T.append((tx,ty,z+.45,5))
def view(s,f):
    ox,oy=OFF[block(f)];z=zf(f);a=math.radians(196);r=31;cam(s,(ox+r*math.sin(a),oy+r*math.cos(a),z+36),(ox,oy-.6,z),35)
if __name__=='__main__':
    out,w,h,spp,mode=sys.argv[1],*[int(v) for v in sys.argv[2:5]],sys.argv[5];os.makedirs(out,exist_ok=True)
    for j in sys.argv[6:]:
        par,turn,m=j.split(':');par,turn=int(par),int(turn);f0[0]=PICK[(par,turn)];s,f,lid=one(w,h,spp,par,turn,mode!='fast');view(s,f)
        for m in m.split(','):
            t0=time.time();dusk=m=='dusk';light(s,*((26,232) if not dusk else SKY['dusk']),2.3 if not dusk else 4.1);lamps(dusk,.8)
            for o in lid:o.hide_render=m!='lid'
            if m=='lid':
                s.render.film_transparent=True
                for o in bpy.data.objects:
                    if o not in lid and o.type in('MESH','EMPTY') :o.is_holdout=False;o.visible_camera=False
                for o in bpy.data.collections['home'].objects:o.visible_camera=False
                s.render.image_settings.color_mode='RGBA'
            s.render.filepath=f'{out}/doll_{par}{turn}_{m}.png';bpy.ops.render.render(write_still=True);print('T',j,m,round(time.time()-t0),flush=True)
        for n in list(MATS):del MATS[n]
        SRC.clear();LAMPS.clear()
