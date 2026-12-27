"""The drone route to every floor: from the ring, in along the slope to the storey, up and over it, and down onto the open plan.
Keys 0..WH see the whole tower, keys WH..LAST see it with the floors above taken off. Key 0 is ring picture GATE."""
import math,json,os
GATE=33;WH=7;LAST=13;GH,FH=6.6,3.5
OFF=[(0,0),(2.6,-1.6),(-2.4,1.2),(1.8,1.8),(-1.2,-1.4)];BL=[0]*5+[1]*4+[2]*4+[3]*4+[4]*3
RING=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../data/cams.json'))
sm=lambda x:x*x*(3-2*x)
def key(f,j):
    """camera of key j on the way to floor f: position, target, lens"""
    ox,oy=OFF[BL[f]];z=GH+f*FH;az=math.radians(196);S=RING[GATE];T0=(1,0,40.5)
    low=max(z+2.4,27.);r=43.;B=(ox+r*math.sin(az),oy+r*math.cos(az),low);Tb=(ox,oy,z+1.2)
    if j<=WH:
        t=j/WH;d0=math.dist(S,T0);k=(math.dist(B,Tb)/d0)**t;u=(1-k)/(1-math.dist(B,Tb)/d0)   # each step covers the same share of what is left
        p=[a+(b-a)*u for a,b in zip(S,B)];w=sm(min(1,u*1.15));return p,[a+(b-a)*w for a,b in zip(T0,Tb)],32.
    t=(j-WH)/(LAST-WH);e0=math.atan2(low-z,r);e1=math.atan2(36,31);d0=math.hypot(r,low-z);d1=math.hypot(31,36);e=e0+(e1-e0)*t;d=d0+(d1-d0)*t
    return [ox+d*math.cos(e)*math.sin(az),oy+d*math.cos(e)*math.cos(az),z+d*math.sin(e)],[ox,oy-.6*t,z+1.2*(1-t)],32-7.5*t
if __name__=='__main__':
    json.dump([[[round(v,3) for v in p+t]+[round(18/l,5)] for p,t,l in (key(f,j) for j in range(LAST+1))] for f in range(20)],open(os.path.dirname(os.path.abspath(__file__))+'/../site/src/fly.json','w'),separators=(',',':'))
