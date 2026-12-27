"""The show home: floor 12, east side. A living room that opens onto its own courtyard."""
import sys
sys.path.append('/home/user/ghaam/render')
import tower
from world import *
import furnish as G
from furnish import pbr,ph,rug,pillow,nanglo,suntala,tea,weave,orange,straw,lathe
FL=11;tower.SHOW=(FL,1);Z=zf(FL);HC=FH-.36
OX,OY=OFF[block(FL)]
def P(x,y,z=0):return (OX+x,OY+y,Z+z)
def bx(m,x0,y0,z0,x1,y1,z1,skip=''):box(m,OX+x0,OY+y0,Z+z0,OX+x1,OY+y1,Z+z1,skip)
def interior(R):
    M=MATS;M['wool']=pbr('wool','rough_linen',2.2,(.96,.9,.8),1,.35,.4,grey=1.35);M['linen']=pbr('linen','rough_linen',3,(.98,.9,.78),1,.22,.2,grey=1.35);M['clay']=pbr('clay','rough_linen',3,(.55,.2,.1),1,.5,.2,grey=1.25);M['moss']=pbr('moss','rough_linen',3,(.2,.24,.12),1,.5,.2,grey=1.2);M['rugm']=pbr('rugm','rough_linen',.9,(.52,.42,.3),1,1.3,.3,grey=1.25)
    M['oak']=pbr('oak','oak_veneer_01',1.2,(1,.82,.62),1,.4,0,True);M['floorw']=pbr('floorw','wood_floor',.42,(.95,.86,.74),.75,.6);M['plas']=pbr('plas','white_plaster_02',.5,(1,.96,.9),1,.35);M['pbrick']=pbr('pbrick','red_brick_03',.75,(.95,.8,.72),1,1);M['ccove']=glow('ccove','#ffcf96',14);M['travertine']=pbr('travertine','concrete_wall_006',.6,(.95,.86,.74),.6,.4)
    # floor, ceiling, and the brick of the core
    bx('floorw',3.45,-3.95,.0,13.95,3.95,.02);bx('floorw',.12,4,.0,7.35,9.9,.02);bx('floorw',.12,2.42,0,7.35,4,.02)
    bx('plas',3.45,-3.95,HC-.03,13.95,3.95,HC-.012,'t');bx('oak',3.42,-2.42,0,3.6,2.42,HC,'');
    for i in range(40):bx('oak',3.6,-2.4+i*.12,0,3.65,-2.34+i*.12,HC-.03)
    bx('pbrick',3.45,-4.0,0,7.4,-3.7,HC)
    # a timber raft in the ceiling with light round it
    bx('oak',6.6,-2.6,HC-.16,12.9,2.6,HC-.1);
    for i in range(52):bx('oak',6.62+i*.121,-2.6,HC-.21,6.66+i*.121,2.6,HC-.16)
    for a in((6.7,-2.5,12.8,-2.44),(6.7,2.44,12.8,2.5),(6.7,-2.44,6.76,2.44),(12.74,-2.44,12.8,2.44)):bx('ccove',a[0],a[1],HC-.098,a[2],a[3],HC-.09)
    # sofa, two sides, looking at the courtyard
    def sofa(cx,cy,L,rz,n):
        c,s=math.cos(rz),math.sin(rz);T=lambda u,v:(OX+cx+u*c-v*s,OY+cy+u*s+v*c)
        for u,v,w,d,z0,z1 in((0,.02,L,.94,.1,.2),):
            a=[T(-w/2,-d/2),T(w/2,-d/2),T(w/2,d/2),T(-w/2,d/2)]
            quad('oak',[q+(Z+z1,) for q in a]);
            for p,q in zip(a,a[1:]+a[:1]):quad('oak',[p+(Z+z0,),q+(Z+z0,),q+(Z+z1,),p+(Z+z1,)],[(0,0),(1,0),(1,.1),(0,.1)])
        for u in(-L/2+.15,L/2-.15):
            for v in(-.3,.36):x,y=T(u,v);cube('bronze',x,y,Z+.05,.025,.025,.05)
        for i in range(n):
            w=L/n;x,y=T(-L/2+w*(i+.5),.04);pillow('seat',MATS['wool'],w-.004,.92,.27,(x,y,Z+.33),(0,0,rz),.16,i,0);x,y=T(-L/2+w*(i+.5),-.34);pillow('back',MATS['wool'],w-.03,.5,.25,(x,y,Z+.66),(math.pi/2-.2,0,rz+math.pi),.25,i+9)
        return T
    T1=sofa(9.9,-2.75,3.3,0,3);T2=sofa(12.75,-.35,2.2,math.pi/2,2)
    for T,u,m,rz in((T1,-1.35,'clay',.2),(T1,-.95,'linen',-.1),(T1,1.2,'moss',.1),(T2,-.75,'clay',math.pi/2+.15),(T2,.7,'linen',math.pi/2-.15)):x,y=T(u,-.12);pillow('c',MATS[m],.5,.5,.19,(x,y,Z+.64),(1.12,.05,rz+math.pi),.35,int(u*10))
    rug(MATS['rugm'],OX+10.1,OY-.6,4.4,3.4,Z+.022,0,.016,None,3)
    ph('modern_coffee_table_01',P(10,-.95,.036),0,1.0);ph('ceramic_vase_01',P(10.35,-.95,.43),.4,.6);tea(*P(9.7,-.75,.43));ph('wooden_bowl_01',P(9.65,-1.1,.43),0,.75)
    ph('mid_century_lounge_chair',P(8.2,1.5,.03),math.radians(35),1);ph('side_table_01',P(7.5,.75,.02),0,.9)
    ph('potted_plant_01',P(13.2,3.2,.02),1.9,1.15);ph('potted_plant_02',P(3.95,3.3,.02),.6,1.5);ph('modern_ceiling_lamp_01',P(10,-.8,HC-1.15),0,1.1)
    # dining by the core
    ph('dining_table',P(5.2,.9,.02),math.pi/2,1)
    # low shelf on the brick
    bx('oak',3.7,-3.7,.32,7.2,-3.28,.38);bx('oak',3.7,-3.7,.7,7.2,-3.36,.74)
    for x in(3.8,5.4,7.05):bx('bronze',x,-3.66,.02,x+.04,-3.3,.7)
    x=4.1
    for i in range(24):
        w=R.uniform(.018,.045);bx('bk%d'%(i%4),x,-3.62,.38,x+w,-3.62+R.uniform(.15,.2),.38+R.uniform(.19,.27));x+=w+.003
    ph('brass_pot_01',P(5.9,-3.5,.38),0,.6);ph('brass_vase_03',P(6.7,-3.53,.74),0,.8);ph('ceramic_vase_01',P(4.4,-3.53,.74),0,.7)
    for i,c in enumerate(('#b9a88c','#7d3b2b','#34495c','#d8c9a8')):M['bk%d'%i]=plain('bk%d'%i,c,.8)
    # courtyard: mat, cushions, suntala, a swing seat's worth of life
    MATS['straw']=straw();rug(MATS['straw'],OX+9.6,OY+5.3,1.9,1.25,Z+.032,.12,.007,None,8,.004);pillow('f1',MATS['clay'],.6,.6,.17,P(9.1,5.45,.13),(0,0,.4),.3,11,.18);pillow('f2',MATS['linen'],.55,.55,.17,P(10.05,5.1,.13),(0,0,-.2),.3,12,.18);nanglo(*P(9.65,5.5,.04),.24,weave());o=orange()
    for dx,dy in((-.09,.08),(-.015,.115),(.065,.085),(-.12,0),(-.045,.03),(.05,0)):suntala(OX+9.65+dx,OY+5.5+dy,Z+.05,.037,o,None,R)
VIEWS=dict(z1=((9,-1,1.5),(13.9,3.9,1.4),45),lake=((12.9,-3.35,1.55),(8.7,5.2,1.0),18),living=((6.9,-3.3,1.5),(11.4,3.4,1.1),18),yard=((13.3,9.6,1.55),(8.2,1.0,1.2),20))
if __name__=='__main__':
    # home.py out w h spp fast|full view:alt:az:exp ...
    import time
    out,w,h,spp=sys.argv[1],*[int(v) for v in sys.argv[2:5]];t0=time.time();s=setup(w,h,spp);s.cycles.max_bounces=12;s.cycles.diffuse_bounces=7;R=random.Random(7);plants=[];trees=[]
    for f in range(FL-1,FL+3):moved(f,lambda A,B_,f=f:storey(f,R,A,B_,lambda f,x:True),plants,trees)
    houses();MATS['floorw']=None;del MATS['floorw'];interior(random.Random(4));flush(mats);land();haze_town();import world
    if sys.argv[5]=='fast':world.FOREST=False
    plant(R,plants,trees);print('built',round(time.time()-t0),flush=True)
    for j in sys.argv[6:]:
        n,*v=j.split(':');v=[float(q) for q in v];t0=time.time();light(s,*v[:3]);p,t,l=VIEWS[n];cam(s,P(*p),P(*t),l);s.render.filepath=f'{out}/{n}.png';bpy.ops.render.render(write_still=True);print('T',n,round(time.time()-t0),'s',flush=True)
