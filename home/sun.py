"""Where the sun really is over Kathmandu. NOAA solar position. Azimuth clockwise from north, local time UTC+5:45."""
import math
LAT,LON,TZ=27.685,85.305,5.75
def sun(month,day,hour,lat=LAT,lon=LON,tz=TZ,year=2026):
    a=(14-month)//12;y=year+4800-a;m=month+12*a-3;jd=day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045-.5+(hour-tz)/24
    T=(jd-2451545)/36525;r=math.radians;L=(280.46646+T*(36000.76983+T*.0003032))%360;M=357.52911+T*(35999.05029-.0001537*T);e=.016708634-T*.000042037
    C=math.sin(r(M))*(1.914602-T*.004817)+math.sin(r(2*M))*(.019993-.000101*T)+math.sin(r(3*M))*.000289
    om=125.04-1934.136*T;lam=L+C-.00569-.00478*math.sin(r(om));ob=23.4392911-T*.0130042+.00256*math.cos(r(om));dec=math.asin(math.sin(r(ob))*math.sin(r(lam)))
    v=math.tan(r(ob/2))**2;E=4*math.degrees(v*math.sin(2*r(L))-2*e*math.sin(r(M))+4*e*v*math.sin(r(M))*math.cos(2*r(L))-.5*v*v*math.sin(4*r(L))-1.25*e*e*math.sin(2*r(M)))
    ha=r((hour*60+E+4*lon-60*tz)/4-180);p=r(lat);alt=math.asin(math.sin(p)*math.sin(dec)+math.cos(p)*math.cos(dec)*math.cos(ha))
    az=math.atan2(math.sin(ha),math.cos(ha)*math.sin(p)-math.tan(dec)*math.cos(p))+math.pi
    return math.degrees(alt),math.degrees(az)%360
if __name__=='__main__':
    # sanity: noon height = 90 - lat + declination; equinox sun rises due east
    for n,mo,d in(('Dec 21',12,21),('Mar 20',3,20),('Jun 21',6,21)):
        best=max((sun(mo,d,h/60)[0],h) for h in range(600,840));rise=next(h for h in range(240,600) if sun(mo,d,h/60)[0]>-.833);st=next(h for h in range(960,1300) if sun(mo,d,h/60)[0]<-.833)
        print(n,'noon %.1f at %d:%02d'%(best[0],best[1]//60,best[1]%60),'rise %d:%02d az %.0f'%(rise//60,rise%60,sun(mo,d,rise/60)[1]),'set %d:%02d'%(st//60,st%60))
