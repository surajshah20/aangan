"""The show home, floor 12, east side: six rooms round one courtyard. Built at its place in the tower."""
import sys
sys.path.append('/home/user/ghaam/render')
import tower
from world import *
from furnish import pbr,ph,rug,pillow,nanglo,suntala,tea,weave,orange,straw,lathe,drape
FL=11;tower.SHOW=(FL,1);Z=zf(FL);HC=FH-.36
OX,OY=OFF[block(FL)]
PI=math.pi
def P(x,y,z=0):return (OX+x,OY+y,Z+z)
def bx(m,x0,y0,z0,x1,y1,z1,skip=''):box(m,OX+x0,OY+y0,Z+z0,OX+x1,OY+y1,Z+z1,skip)
def wl(m,ax,a0,a1,b0,b1,z0,z1,op=()):
    o,q=(OX,OY) if ax=='x' else (OY,OX);wall(m,ax,o+a0,o+a1,q+b0,q+b1,Z+z0,Z+z1,[(o+a,o+b,Z+c,Z+d) for a,b,c,d in op])
def mats_home():
    M=MATS
    for k,t,sc,ti,n in(('wool','rough_linen',2.2,(.96,.9,.8),.35),('linen','rough_linen',3,(.98,.9,.78),.22),('sheet','rough_linen',2,(1,.97,.92),.15),('clay','rough_linen',3,(.55,.2,.1),.5),('moss','rough_linen',3,(.2,.24,.12),.5),('must','rough_linen',4,(.75,.42,.09),.6),('rugm','rough_linen',.9,(.52,.42,.3),1.3),('rugr','rough_linen',.9,(.42,.16,.09),1.3)):M[k]=pbr(k,t,sc,ti,1,n,.3,grey=1.3)
    M['oak']=pbr('oak','oak_veneer_01',1.2,(1,.82,.62),1,.4,0,True);M['oakd']=pbr('oakd','oak_veneer_01',1.2,(.5,.33,.2),1,.4,0,True);M['floorw']=pbr('floorw','wood_floor',.42,(.95,.86,.74),.75,.6);M['plas']=pbr('plas','white_plaster_02',.5,(1,.95,.87),1,.35,grey=1.75);M['pbrick']=pbr('pbrick','red_brick_03',.75,(.95,.8,.72),1,1);M['trav']=pbr('trav','concrete_wall_006',.6,(1,.8,.6),.55,.4,grey=2.8);M['tile']=pbr('tile','terracotta_floor_tiles',.9,(1,.9,.8),.8,.8)
    M['ccove']=glow('ccove','#ffcf96',14);M['shade']=glow('shade','#ffd9a6',4);M['brass']=plain('brass','#b98a45',.28,.05,4,1);M['porc']=plain('porc','#f1ece2',.14,.02);M['mirror']=plain('mirror','#e8e8e6',.02,0,1,1);M['steel']=plain('steel','#8d8a84',.3,.05,4,1);M['black']=plain('black','#191715',.25,.1)
    M['water']=pool();mats('bronze')
    for i,c in enumerate(('#b9a88c','#7d3b2b','#34495c','#d8c9a8')):M['bk%d'%i]=plain('bk%d'%i,c,.8)
def sofa(cx,cy,L,rz,n):
    c,s=math.cos(rz),math.sin(rz);T=lambda u,v:(OX+cx+u*c-v*s,OY+cy+u*s+v*c)
    a=[T(-L/2,-.45),T(L/2,-.45),T(L/2,.49),T(-L/2,.49)];quad('oak',[q+(Z+.2,) for q in a])
    for p,q in zip(a,a[1:]+a[:1]):quad('oak',[p+(Z+.1,),q+(Z+.1,),q+(Z+.2,),p+(Z+.2,)],[(0,0),(1,0),(1,.1),(0,.1)])
    for u in(-L/2+.15,L/2-.15):
        for v in(-.3,.36):x,y=T(u,v);cube('bronze',x,y,Z+.05,.025,.025,.05)
    for i in range(n):
        w=L/n;x,y=T(-L/2+w*(i+.5),.04);pillow('seat',MATS['wool'],w-.004,.92,.27,(x,y,Z+.33),(0,0,rz),.16,i,0);x,y=T(-L/2+w*(i+.5),-.34);pillow('back',MATS['wool'],w-.03,.5,.25,(x,y,Z+.66),(PI/2-.2,0,rz+PI),.25,i+9)
    return T
def books(R,x0,x1,y,z,d=1):
    x=x0
    while x<x1:
        w=R.uniform(.018,.045);y0,y1=sorted((y,y+d*R.uniform(.14,.2)));bx('bk%d'%R.randrange(4),x,y0,z,x+w,y1,z+R.uniform(.18,.27));x+=w+.003
def lampstand(x,y,h=1.5):
    lathe('ls',MATS['bronze'],[(0,0),(.14,0),(.14,.015),(.012,.03),(.012,h)],P(x,y,.02));lathe('sh',MATS['shade'],[(.17,h),(.13,h+.26),(.128,h+.26),(.168,h)],P(x,y,.02));LAMPS.append(P(x,y,h+.12))
def pendant(x,y,z,r=.2):bx('black',x-.004,y-.004,z,x+.004,y+.004,HC-.05);lathe('pd',MATS['brass'],[(0,.16),(.05,.15),(r,0),(r-.006,0),(.045,.14)],P(x,y,z));lathe('pb',MATS['shade'],[(0,.03),(.045,.05),(.05,.08),(0,.12)],P(x,y,z));LAMPS.append(P(x,y,z-.02))
LAMPS=[]
def art(n,loc,rz,s=1):ph(n,P(*loc),rz,s)
def interior(R):
    mats_home()
    # floors
    for a in((3.45,-3.95,13.95,3.95),(2.95,3.95,7.35,9.95),(.1,-9.95,7.35,-3.95)):bx('floorw',a[0],a[1],0,a[2],a[3],.02)
    bx('trav',.1,3.95,0,2.95,9.95,.022)
    # walls: brick on the south, plaster on the north, doors framed in oak
    wl('pbrick','x',3.45,7.4,-4.05,-3.8,0,HC,[(6.1,7.1,0,2.4)]);wl('plas','x',.12,7.36,3.9,4.08,0,HC,[(3.75,4.75,0,2.4)]);wl('plas','y',4.08,9.94,2.9,3.02,0,HC,[(4.35,5.25,0,2.4)]);wl('plas','y',-9.94,-4.05,2.9,3.02,0,HC);wl('plas','x',.12,3.5,2.3,2.42,0,HC)
    for x0,x1,y0,y1 in((6.1,7.1,-4.07,-3.78),(3.75,4.75,3.88,4.1)):
        bx('oak',x0-.05,y0,0,x0+.01,y1,2.45);bx('oak',x1-.01,y0,0,x1+.05,y1,2.45);bx('oak',x0,y0,2.4,x1,y1,2.45)
    bx('oak',2.88,4.3,0,3.04,4.36,2.45);bx('oak',2.88,5.24,0,3.04,5.3,2.45);bx('oak',2.88,4.36,2.4,3.04,5.24,2.45)
    # oak lining of the core, with the kitchen let into it
    bx('oakd',3.42,-3.8,0,3.6,2.42,HC)
    for i in range(12):bx('oak',3.6,1.0+i*.12,0,3.65,1.06+i*.12,HC-.03)
    # ---- kitchen
    bx('oak',3.6,-3.75,.1,4.24,.95,.88);bx('black',3.62,-3.75,0,4.18,.95,.1);bx('trav',3.6,-3.78,.88,4.28,.97,.92);bx('trav',3.6,-3.75,.92,3.63,.95,1.5);bx('oak',3.6,-3.75,1.98,3.95,.95,HC-.02);bx('ccove',3.64,-3.7,1.965,3.67,.9,1.978)
    for i in range(1,8):y=-3.75+i*.588;bx('black',4.238,y-.003,.12,4.243,y+.003,.86);bx('black',3.948,y-.003,2,3.953,y+.003,HC-.04)
    bx('oak',3.6,-3.3,1.5,3.86,-1.6,1.53);bx('black',3.72,-1.45,.921,4.16,-.75,.928);bx('steel',3.72,-3.05,.86,4.14,-2.4,.9215)
    lathe('tap',MATS['brass'],[(.018,0),(.018,.3)],P(3.7,-2.72,.92));bx('brass',3.69,-2.735,1.21,3.95,-2.705,1.235);bx('brass',3.92,-2.735,1.14,3.95,-2.705,1.21)
    ph('vintage_electric_kettle',P(3.88,-1.12,.928),2.2,.85);ph('wooden_cutting_board',P(3.9,-.25,.92),1.4,1);ph('lemon',P(3.86,-.2,1.0),0,1);ph('lemon',P(3.95,-.32,1.0),1,1);ph('pot_enamel_01',P(3.9,.55,.92),1,1);ph('wine_bottles_01',P(3.72,.1,.92),PI/2,.7);ph('ceramic_vase_02',P(3.73,-3.0,1.53),0,.6);ph('ceramic_vase_04',P(3.73,-2.55,1.53),0,.6);ph('wooden_bowl_01',P(3.73,-2.1,1.53),0,.7);ph('brass_pot_01',P(3.73,-1.8,1.53),0,.5);ph('potted_plant_04',P(3.8,-3.55,.92),1,1.2)
    bx('trav',5.35,-2.95,.86,6.25,-.35,.92);bx('trav',5.35,-2.95,0,6.25,-2.89,.86);bx('trav',5.35,-.41,0,6.25,-.35,.86);bx('oak',5.4,-2.89,.05,5.95,-.41,.86)
    for y in(-2.4,-1.65,-.9):stool(6.42,y)
    ph('wooden_bowl_01',P(5.8,-1.9,.92),0,1.25)
    for i,(dx,dy) in enumerate(((-.07,.02),(.05,.06),(.03,-.07),(-.03,.09))):ph('food_apple_01',P(5.8+dx,-1.9+dy,.95+.01*i),i,1)
    ph('ceramic_vase_03',P(5.75,-.85,.92),0,.9)
    for y in(-2.35,-1.65,-.95):pendant(5.8,y,1.75)
    # ---- dining
    ph('dining_table',P(5.75,1.75,.02),PI/2,.86)
    for x,y,r in((5.0,1.3,PI/2),(5.0,2.2,PI/2),(6.55,1.3,-PI/2),(6.55,2.2,-PI/2)):ph('dining_chair_02',P(x,y,.02),r,1)
    ph('tea_set_01',P(5.75,1.75,.78),1.2,.6);pendant(5.75,1.75,1.62,.34)
    # ---- living
    rug(MATS['rugm'],OX+10.1,OY-.6,4.4,3.4,Z+.022,0,.016,None,3)
    T1=sofa(9.9,-2.75,3.3,0,3);T2=sofa(12.75,-.35,2.2,PI/2,2)
    for T,u,m,rz in((T1,-1.35,'clay',.2),(T1,-.95,'linen',-.1),(T1,1.2,'moss',.1),(T2,-.75,'clay',PI/2+.15),(T2,.7,'must',PI/2-.15)):x,y=T(u,-.12);pillow('c',MATS[m],.5,.5,.19,(x,y,Z+.64),(1.12,.05,rz+PI),.35,int(u*10))
    ph('modern_coffee_table_01',P(10,-.95,.036),0,1.0);ph('ceramic_vase_01',P(10.2,-1.3,.43),.4,.55);tea(*P(9.85,-.75,.43));tea(*P(10.12,-.62,.43));ph('wooden_bowl_01',P(9.95,-1.02,.43),0,.7);bx('bk2',9.8,-.5,.43,10.02,-.36,.455);bx('bk3',9.82,-.49,.455,10.0,-.37,.48)
    ph('mid_century_lounge_chair',P(8.15,-.75,.03),math.radians(-75),1);ph('side_table_01',P(7.75,.55,.02),0,.9);bx('bk1',7.65,.5,.515,7.85,.65,.54);lampstand(7.72,2.9,1.45)
    ph('potted_plant_01',P(13.35,3.3,.02),1.9,1.15);ph('potted_plant_02',P(7.9,-3.35,.02),.6,1.35)
    ph('modern_ceiling_lamp_01',P(10,-.8,HC-1.15),0,1.1)
    # low shelf in front of the south glass
    bx('oak',12.0,-3.7,.3,13.7,-3.36,.35);
    for x in(12.05,13.6):bx('oak',x,-3.68,.02,x+.05,-3.38,.3)
    books(R,12.1,12.8,-3.64,.35);ph('brass_vase_03',P(13.05,-3.53,.35),0,1);ph('carved_wooden_elephant',P(13.4,-3.53,.35),2.6,1.5)
    # ---- bedroom
    bx('oak',3.02,6.0,.0,3.1,9.7,1.15)
    for i in range(1,8):bx('oakd',3.1,6.0+i*.4625-.004,.02,3.104,6.0+i*.4625+.004,1.15)
    bx('oak',3.1,6.75,.12,5.3,8.75,.26);bx('oakd',3.3,6.95,.02,5.1,8.55,.12);pillow('mat',MATS['sheet'],2.1,1.88,.3,P(4.18,7.75,.4),(0,0,0),.12,5);pillow('duv',MATS['linen'],1.45,2.02,.2,P(4.6,7.75,.54),(0,0,0),.2,8)
    for y in(7.27,8.23):pillow('pi',MATS['sheet'],.5,.8,.2,P(3.42,y,.66),(0,-.75,0),.3,int(y*9));pillow('pi2',MATS['clay' if y<8 else 'must'],.42,.46,.16,P(3.68,y,.68),(0,-.95,0),.3,int(y*7))
    throw(R)
    for y in(6.35,9.2):bx('oak',3.1,y-.24,.3,3.52,y+.24,.36);bx('oak',3.1,y-.24,.52,3.52,y+.24,.56);bx('oak',3.1,y-.24,.36,3.13,y+.24,.52)
    for y in(6.35,9.2):lathe('nl',MATS['trav'],[(0,0),(.07,0),(.05,.16),(0,.16)],P(3.28,y,.56));lathe('nls',MATS['shade'],[(.13,.17),(.09,.36),(.088,.36),(.128,.17)],P(3.28,y,.56));LAMPS.append(P(3.3,y,.85))
    ph('ceramic_vase_04',P(3.4,9.32,.56),0,.5);bx('bk1',3.3,6.48,.56,3.46,6.58,.59)
    rug(MATS['rugm'],OX+5.15,OY+7.75,2.7,2.9,Z+.022,0,.014,None,5);ph('Ottoman_01',P(5.75,7.75,.02),PI/2,.8);ph('modern_arm_chair_01',P(6.45,9.1,.02),math.radians(-140),.9);ph('potted_plant_01',P(3.5,5.55,.02),.7,1)
    bx('oak',5.15,4.1,.02,7.2,4.68,HC-.02)
    for i in range(1,4):bx('black',5.15+i*.512-.003,4.678,.05,5.15+i*.512+.003,4.683,HC-.05);bx('brass',5.15+i*.512-.05,4.68,1.0,5.15+i*.512-.03,4.71,1.4)
    art('hanging_picture_frame_02',(3.04,7.75,1.75),PI/2,1.2)
    # ---- bath
    bx('trav',.12,4.09,0,.16,9.94,HC);bx('trav',.12,4.08,0,2.9,4.12,HC);tub(1.55,8.75)
    bx('oak',.16,5.9,.52,.66,7.7,.8);bx('trav',.16,5.88,.8,.68,7.72,.85);bx('mirror',.17,5.95,1.15,.185,7.65,2.15);bx('ccove',.165,5.93,1.12,.18,7.67,1.135)
    for y in(6.35,7.25):lathe('bas',MATS['porc'],[(0,.01),(.12,.01),(.2,.12),(.21,.13),(.195,.12),(.11,.03),(0,.03)],P(.43,y,.85));lathe('tp',MATS['brass'],[(.012,0),(.012,.28)],P(.23,y,.85));bx('brass',.22,y-.01,1.11,.38,y+.01,1.13)
    bx('gl',.16,5.35,.02,1.9,5.362,2.2);bx('bronze',.16,5.34,2.2,1.9,5.37,2.22);bx('brass',.7,4.125,1.0,.73,4.15,2.25);bx('brass',.7,4.15,2.23,.73,4.6,2.25);lathe('rose',MATS['brass'],[(0,.012),(.12,.012),(.12,0),(0,0)],P(.715,4.6,2.215))
    ph('wooden_stool_01',P(2.55,8.0,.02),.3,.9);pillow('tw',MATS['sheet'],.36,.26,.12,P(2.55,8.0,.48),(0,0,.2),.2,3);ph('potted_plant_02',P(2.45,9.45,.02),1,1.05);ph('potted_plant_04',P(.42,6.8,.85),1,.9);ph('wicker_basket_02',P(2.6,5.75,.02),1.5,1.1)
    # ---- study, a guest room when needed
    rug(MATS['rugr'],OX+5.4,OY-7.1,2.9,2.3,Z+.022,.05,.014,None,8);ph('vintage_day_bed',P(3.55,-7.2,.02),PI/2,1.0)
    bx('oak',4.0,-4.75,.72,5.95,-4.08,.76)
    for x in(4.03,5.88):
        for y in(-4.72,-4.14):bx('oak',x,y,.02,x+.05,y+.05,.72)
    ph('desk_lamp_arm_01',P(4.3,-4.3,.85),PI,.7);LAMPS.append(P(4.3,-4.55,1.25));bx('steel',4.8,-4.55,.76,5.14,-4.3,.775);bx('black',4.8,-4.3,.775,5.14,-4.285,.99);books(R,5.35,5.8,-4.12,.76,-1);ph('gallinera_chair',P(4.95,-5.2,.02),PI,.92)
    for z in(1.45,1.85):bx('oak',4.0,-4.3,z,5.95,-4.05,z+.03)
    books(R,4.1,4.9,-4.08,1.48,-1);books(R,5.0,5.8,-4.08,1.88,-1);ph('brass_vase_03',P(5.3,-4.18,1.48),0,1);ph('ceramic_vase_02',P(4.4,-4.18,1.88),0,.7);ph('concrete_cat_statue',P(5.65,-4.18,1.48),PI,.8)
    ph('round_wooden_table_02',P(5.6,-7.2,.03),0,.75);ph('chess_set',P(5.6,-7.2,.6),.2,.85);ph('modern_arm_chair_01',P(6.35,-8.2,.02),math.radians(-150),.9);ph('Ukulele_01',P(3.25,-9.3,.05),.4,1.3);ph('potted_plant_01',P(6.85,-9.4,.02),0,1.1);art('hanging_picture_frame_01',(3.06,-7.2,1.75),PI/2,1.1);lampstand(3.5,-8.75,1.4)
    # ---- entrance, and a second bath behind it
    wl('plas','x',.12,2.9,-7.2,-7.08,0,HC,[(1.9,2.7,0,2.4)]);bx('trav',.12,-9.94,0,2.9,-7.2,.024);bx('oak',.16,-6.7,.42,.56,-4.6,.48);bx('oak',.14,-6.7,1.6,.18,-4.6,1.72)
    for i in range(5):bx('brass',.18,-6.4+i*.4,1.64,.28,-6.37+i*.4,1.67)
    rug(MATS['rugr'],OX+1.6,OY-5.6,1.1,2.0,Z+.022,0,.012,None,9);ph('wicker_basket_01',P(.36,-5.1,.48),1.57,1)
    bx('oak',.16,-8.6,.55,.6,-7.5,.8);bx('trav',.16,-8.62,.8,.62,-7.48,.84);lathe('b3',MATS['porc'],[(0,.01),(.12,.01),(.2,.12),(.21,.13),(.195,.12),(.11,.03),(0,.03)],P(.4,-8.05,.84));bx('mirror',.17,-8.5,1.1,.185,-7.6,2.1);bx('gl',1.7,-9.9,.02,1.712,-8.6,2.1);bx('porc',2.3,-8.3,.3,2.85,-7.95,.42);bx('porc',2.7,-8.35,.42,2.86,-7.9,1.1)
    # ---- courtyard
    MATS['straw']=straw();rug(MATS['straw'],OX+9.6,OY+6.9,1.9,1.25,Z+.032,.12,.007,None,8,.004);pillow('f1',MATS['clay'],.6,.6,.17,P(9.0,7.05,.13),(0,0,.4),.3,11,.18);pillow('f2',MATS['linen'],.55,.55,.17,P(10.15,6.75,.13),(0,0,-.2),.3,12,.18);nanglo(*P(9.6,6.95,.04),.24,weave());o=orange()
    for dx,dy in((-.09,.08),(-.015,.115),(.065,.085),(-.12,0),(-.045,.03),(.05,0)):suntala(OX+9.6+dx,OY+6.95+dy,Z+.05,.037,o,None,R)
    tea(*P(9.95,7.2,.04));ph('brass_diya_lantern',P(8.45,5.35,.44),0,1);ph('brass_diya_lantern',P(12.6,5.1,.04),1,1);ph('potted_plant_01',P(14.6,4.9,.03),2,1.3);ph('potted_plant_02',P(8.1,10.6,.03),2,1.4);ph('watering_can_metal_01',P(13.4,8.6,.03),1,1) if os.path.exists(PH+'watering_can_metal_01') else None
    ph('outdoor_table_chair_set_01',P(13.9,6.6,.03),PI/2,1);bx('bk2',13.1,7.0,.03,13.3,7.14,.05)
def stool(x,y):
    lathe('st',MATS['oak'],[(0,.0),(.17,.0),(.185,.02),(.18,.045),(0,.04)],P(x,y,.64))
    for a in range(4):
        c,s=math.cos(a*PI/2+.785),math.sin(a*PI/2+.785);bx('bronze',x+c*.16-.011,y+s*.16-.011,.02,x+c*.16+.011,y+s*.16+.011,.64)
    bx('bronze',x-.115,y-.115,.24,x+.115,y-.1,.255);bx('bronze',x-.115,y+.1,.24,x+.115,y+.115,.255)
def throw(R):
    prof=[(6.6,.18),(6.64,.36),(6.72,.55)]+[(6.8+i*.095,.655) for i in range(21)]+[(8.82,.55),(8.9,.36),(8.94,.18)]
    drape(MATS['clay'],OX+4.7,OX+5.22,[(OY+a,Z+b) for a,b in prof],4)
def tub(x,y):
    """a freestanding bath under the north window"""
    n=64;prof=[(.72,0),(.8,.06),(.9,.3),(1,.6),(1.0,.62),(.96,.62),(.86,.3),(.72,.1),(0,.09)];V=[];
    def ring(r,z):return [(x+.86*r*math.copysign(abs(math.cos(t))**.8,math.cos(t)),y+.42*r*math.copysign(abs(math.sin(t))**.8,math.sin(t)),z) for t in [2*PI*i/n for i in range(n)]]
    for r,z in prof:V+=[P(a,b,c+.02) for a,b,c in ring(r,z)]
    F=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(len(prof)-1) for i in range(n)];me=bpy.data.meshes.new('tub');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(MATS['porc']);bpy.context.collection.objects.link(bpy.data.objects.new('tub',me))
    me=bpy.data.meshes.new('tw');me.from_pydata([P(a,b,.44) for a,b,c in ring(.91,0)],[],[tuple(range(n))]);me.materials.append(MATS['water']);bpy.context.collection.objects.link(bpy.data.objects.new('tw',me))
    lathe('ft',MATS['brass'],[(.016,0),(.016,.95)],P(x-.98,y,.02));bx('brass',x-.99,y-.012,.95,x-.7,y+.012,.975)
def ceiling():
    for a in((3.45,-3.8,13.95,3.9),(3.02,4.08,7.35,9.95),(.12,4.08,2.9,9.95),(3.02,-9.95,7.35,-4.05)):bx('plas',a[0],a[1],HC-.03,a[2],a[3],HC-.012,'t')
    bx('oak',7.4,-2.6,HC-.16,12.9,2.6,HC-.1)
    for i in range(46):bx('oak',7.42+i*.1205,-2.6,HC-.21,7.46+i*.1205,2.6,HC-.16)
    for a in((7.5,-2.5,12.8,-2.44),(7.5,2.44,12.8,2.5),(7.5,-2.44,7.56,2.44),(12.74,-2.44,12.8,2.44)):bx('ccove',a[0],a[1],HC-.098,a[2],a[3],HC-.09)
    for x,y in((4.7,5.4),(6.5,6.6),(6.5,9.0),(1.5,5.0),(1.0,6.8),(1.6,8.8),(5.4,-5.6),(4.6,-8.6),(4.9,-3.0),(4.9,0)):lathe('dl',MATS['shade'],[(0,0),(.045,0),(.05,.012)],P(x,y,HC-.036))
STOPS=dict(living=(10.5,2.5,1.5),kitchen=(6.95,-.1,1.5),courtyard=(8.6,8.75,1.5),bedroom=(5.95,5.75,1.45),bath=(2.2,6.9,1.45),study=(5.4,-5.95,1.45))
def lamps(on,k=1.):
    for i,p in enumerate(LAMPS):
        n=f'L{i}';L=bpy.data.lights.get(n)
        if not L:L=bpy.data.lights.new(n,'POINT');O=bpy.data.objects.new(n,L);bpy.context.collection.objects.link(O);O.location=p;L.shadow_soft_size=.07;L.color=(1,.72,.42)
        L.energy=(13 if on else 0)*k
    for g,(d,e) in dict(ccove=(6,9),shade=(1.5,14)).items():
        for q in MATS[g].node_tree.nodes:
            if q.type=='EMISSION':q.inputs[1].default_value=(d,e)[on]
SKY=dict(day=(30,118),dusk=(-1.0,245))
EXP_=0;EXP=dict(day=dict(living=3.3,kitchen=3.8,courtyard=2.3,bedroom=3.6,bath=3.8,study=3.2),dusk={k:3.75 for k in STOPS})
def build(w,h,spp,forest=True):
    s=setup(w,h,spp);s.cycles.max_bounces=12;s.cycles.diffuse_bounces=7;R=random.Random(7);plants=[];trees=[]
    for f in range(FL-1,FL+3):moved(f,lambda A,B_,f=f:storey(f,R,A,B_,lambda f,x:True),plants,trees)
    if forest:houses()
    interior(random.Random(4));ceiling();flush(mats);land();haze_town() if forest else None;import world
    world.FOREST=forest;plant(R,plants,trees);return s
if __name__=='__main__':
    # home.py out w h spp fast|full stop:light[:yaw:fov[:exp]] ...
    import time
    out,w,h,spp=sys.argv[1],*[int(v) for v in sys.argv[2:5]];t0=time.time();s=build(w,h,spp,sys.argv[5]!='fast');print('built',round(time.time()-t0),flush=True)
    for j in sys.argv[6:]:
        n,m,*v=j.split(':');v=[float(q) for q in v];t0=time.time();light(s,*SKY[m],v[2] if len(v)>2 else EXP[m][n]);lamps(m=='dusk');p=P(*STOPS[n]);a=math.radians(v[0]);cam(s,p,(p[0]+math.sin(a),p[1]+math.cos(a),p[2]-.12),18/math.tan(math.radians(v[1])/2));s.render.filepath=f'{out}/{n}_{m}_{int(v[0])}.png';bpy.ops.render.render(write_still=True);print('T',n,m,round(time.time()-t0),'s',flush=True)
