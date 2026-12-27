"""Open elevation tiles around Phewa Lake, Pokhara -> metres"""
import math,io,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def grid(lat0,lon0,z,half,step):
    n=2**z;mx=lambda lo:(lo+180)/360*n*256;my=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n*256
    k=int(half/step);ax=np.arange(-k,k+1)*step;lon=lon0+ax/(111320*math.cos(math.radians(lat0)));lat=lat0+ax/110850
    X=np.array([mx(v) for v in lon]);Y=np.array([my(v) for v in lat]);tx=range(int(X.min()//256),int(X.max()//256)+1);ty=range(int(Y.min()//256),int(Y.max()//256)+1)
    def get(t):
        with urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{t[0]}/{t[1]}.png',timeout=30) as r:a=np.asarray(Image.open(io.BytesIO(r.read())).convert('RGB')).astype(float)
        return t,a[...,0]*256+a[...,1]+a[...,2]/256-32768
    M=np.zeros((len(ty)*256,len(tx)*256))
    with ThreadPoolExecutor(8) as e:
        for (i,j),a in e.map(get,[(i,j) for i in tx for j in ty]):M[(j-ty[0])*256:(j-ty[0]+1)*256,(i-tx[0])*256:(i-tx[0]+1)*256]=a
    x=X-tx[0]*256-.5;y=Y-ty[0]*256-.5;x0=np.clip(np.floor(x).astype(int),0,M.shape[1]-2);y0=np.clip(np.floor(y).astype(int),0,M.shape[0]-2);fx=(x-x0)[None,:];fy=(y-y0)[:,None]
    return ax,(M[y0][:,x0]*(1-fx)+M[y0][:,x0+1]*fx)*(1-fy)+(M[y0+1][:,x0]*(1-fx)+M[y0+1][:,x0+1]*fx)*fy
