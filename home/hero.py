"""Two large dusk pictures for the case page and cover"""
import tower;tower.SHOW=None
from world import *
import time
s=make(2880,1700,14);light(s,-1.2,245,4.35)
import sys as _s
J=[j for j in(('hero',2880,1700,203,140,26,-1,41,33,-.17),('herom',1170,2080,203,150,26,1,36,26,0),('cover',2880,1370,203,140,26,-1,40,24.5,-.15)) if len(_s.argv)<2 or j[0] in _s.argv[1:]]
for n,w,h,az,r,z,tx,tz,l,sh in J:
    s.render.resolution_x,s.render.resolution_y=w,h;p,t=orbit(az,r,z,tz);cam(s,p,t,l);c=s.camera.data;c.sensor_fit='HORIZONTAL' if w>h else 'VERTICAL';c.shift_x=sh;s.render.filepath=HERE+f'/../look/{n}.png';t0=time.time();bpy.ops.render.render(write_still=True);print('T',n,round(time.time()-t0),flush=True)
