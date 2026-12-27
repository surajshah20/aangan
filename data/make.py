from tiles import *
LAT,LON=28.206-560/110850,83.948+80/(111320*.8812)
G=[grid(LAT,LON,14,3000,12),grid(LAT,LON,12,14000,50),grid(LAT,LON,10,75000,250)];h0=float(G[0][1][len(G[0][0])//2,len(G[0][0])//2]);print('site',h0)
np.savez_compressed('terrain.npz',**{k:v for i,(a,H) in enumerate(G) for k,v in((f'a{i}',a),(f'h{i}',H-h0))},lake=798.3-h0)
a,H=G[0];c=len(a)//2
for d in(-240,-120,-60,-24,0,24,60,120,240):print(d,'N-S',round(H[c+d//12,c]-h0),'E-W',round(H[c,c+d//12]-h0))
