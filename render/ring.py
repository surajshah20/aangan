"""The turn round the tower: N angles, day and dusk, and a depth map for each. Skips what exists."""
from world import *
import time,json
N_=60
def camz(i):
    # keep clear of the hill on the east side
    def need(a):
        x,y=1+152*math.sin(a),152*math.cos(a);return max(44,float(ground(x,y))+32)
    n=[need(math.radians(i*6+d)) for d in range(-48,49,6)];w=[math.cos(d/54*math.pi/2) for d in range(-48,49,6)];return sum(a*b for a,b in zip(n,w))/sum(w)
def pose(i):a=math.radians(i*360/N_);return (1+152*math.sin(a),152*math.cos(a),camz(i)),(1,0,40.5)
SKY=dict(day=(26,232,2.15),dusk=(-1.2,245,4.35))
def once(f):
    if os.path.exists(f):return False
    return True
if __name__=='__main__':
    out,w,h,spp,mode=sys.argv[1],*[int(v) for v in sys.argv[2:5]],sys.argv[5];ids=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else list(range(0,N_,2))+list(range(1,N_,2));os.makedirs(out,exist_ok=True)
    json.dump([[round(v,3) for v in pose(i)[0]] for i in range(N_)],open(HERE+'/../data/cams.json','w'));s=make(w,h,spp);print('built',flush=True)
    if mode=='depth':
        k=N('Z');c=k.n('CameraData');e=k.n('Emission');k.l(c.outputs['View Z Depth'],e.inputs[0]);k.l(e,k.o.inputs[0]);s.view_layers[0].material_override=k.m;s.cycles.use_denoising=False;s.view_settings.view_transform='Raw';s.view_settings.look='None';s.view_settings.exposure=0;s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.cycles.pixel_filter_type='BOX';s.cycles.filter_width=.01;s.world.node_tree.nodes.clear()
        for i in ids:p,t=pose(i);cam(s,p,t,32);s.render.filepath=f'{out}/z{i:02d}.exr';once(s.render.filepath) and bpy.ops.render.render(write_still=True)
    else:
        light(s,*SKY[mode])
        for i in ids:
            f=f'{out}/{mode}{i:02d}.png'
            if not once(f):continue
            t0=time.time();p,t=pose(i);cam(s,p,t,32);s.render.filepath=f;bpy.ops.render.render(write_still=True);print('T',mode,i,round(time.time()-t0),flush=True)
