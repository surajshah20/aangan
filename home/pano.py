"""360 pictures: six square faces from each stop. pano.py out side spp stop:light ..."""
from home import *
import time
FACES=[('n',(0,1,0)),('e',(1,0,0)),('s',(0,-1,0)),('w',(-1,0,0)),('u',(0,0,1)),('d',(0,0,-1))]
def face(s,p,n,d,side):
    k=1 if d[2]==0 else .5;c=bpy.data.cameras.new('c');c.sensor_fit='HORIZONTAL';c.angle=PI/2;c.clip_start=.05;c.clip_end=200000;o=bpy.data.objects.new('cam',c);o.location=p
    if d[2]==0:o.rotation_euler=(PI/2,0,{'n':0,'e':-PI/2,'s':PI,'w':PI/2}[n])
    else:o.rotation_euler=(PI if d[2]>0 else 0,0,0)
    bpy.context.collection.objects.link(o);s.camera=o;s.render.resolution_x=s.render.resolution_y=int(side*k)
CX,CY=OFF[4]
EXT=dict(arrival=((-2.5,-16.2,1.65),(2.5,4.2)),roof=((CX+9.7,CY-.4,zf(NF)+1.7),(2.2,4.2)))
def evening(k):
    """lamps for the arrival court and the roof: inside the lobby and pavilion, and under their eaves"""
    z=zf(NF);J=[]
    for x in(-8,-5,5,8):
        for y in(-4.7,4.7):J.append(((x,y,GH-.6),110))
    for x in(-2,2):
        for y in(-4.7,4.7):J.append(((x,y,GH-.6),110))
    for x in(-9,-3.5,3.5,9):J.append(((x,-10.4,GH-.9),70))
    for x,y in((4.7,0),(-4.7,0),(0,3.4),(0,-3.4),(4.7,3),(4.7,-3)):J.append(((CX+x,CY+y,z+2.95),45))
    for y in(-4,0,4):J.append(((CX+7.6,CY+y,z+3.05),26))
    for i,(p,e) in enumerate(J):
        n=f'ev{i}';L=bpy.data.lights.get(n)
        if not L:L=bpy.data.lights.new(n,'AREA');L.shape='DISK';L.size=.5;L.color=(1,.7,.42);O=bpy.data.objects.new(n,L);O.location=p;bpy.context.collection.objects.link(O)
        L.energy=e*k
if __name__=='__main__':
    out,side,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(out,exist_ok=True);jobs=[j.split(':') for j in sys.argv[4:]];jobs=[j for j in jobs if any(not os.path.exists(f'{out}/{j[0]}_{j[1]}_{n}.png') for n,_ in FACES)]
    ext=[j for j in jobs if j[0] in EXT];jobs=[j for j in jobs if j not in ext]
    if ext:
        import world;tower.SHOW=None;s=world.make(side,side,spp)
        for st,m in ext:
            t0=time.time();light(s,*((26,232) if m=='day' else (-1.0,245)),EXT[st][1][m=='dusk']);evening(.42*(m=='dusk'))
            for n,d in FACES:
                f=f'{out}/{st}_{m}_{n}.png'
                if not os.path.exists(f):face(s,EXT[st][0],n,d,side);s.render.filepath=f;bpy.ops.render.render(write_still=True)
            print('T',st,m,round(time.time()-t0),flush=True)
        for n in list(MATS):del MATS[n]
        SRC.clear();tower.SHOW=(FL,1);LAMPS.clear()
    if not jobs:sys.exit()
    s=build(side,side,spp)
    for st,m in jobs:
        t0=time.time();light(s,*SKY[m],EXP[m][st]);lamps(m=='dusk')
        for n,d in FACES:
            f=f'{out}/{st}_{m}_{n}.png'
            if os.path.exists(f):continue
            face(s,P(*STOPS[st]),n,d,side);s.render.filepath=f;bpy.ops.render.render(write_still=True)
        print('T',st,m,round(time.time()-t0),flush=True)
