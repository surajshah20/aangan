"""EXR depth -> 480x300 picture, 10/z in 16 bits over red and green (lossless WebP). Ring views, and with "fly" the drone keys."""
import OpenEXR,numpy as np,glob,os,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def read(f):
    F=OpenEXR.File(f);c={k:v for q in F.parts for k,v in q.channels.items()};n=next((k for k in c if 'depth' in k.lower()),None)
    if n:p=c[n].pixels
    else:k=c.get('RGB') or c.get('RGBA');p=k.pixels[...,0] if k else c['R'].pixels
    p=p.astype(float);return np.where((p<=0)|~np.isfinite(p),1e6,p)
def shrink(z,W=480,H=300):
    # nearest thing in each cell, so thin edges stay with the building
    h,w=z.shape
    if (w,h)==(W,H):return z
    y=(np.arange(H+1)*h/H).astype(int);x=(np.arange(W+1)*w/W).astype(int);return np.minimum.reduceat(np.minimum.reduceat(z,y[:-1],0),x[:-1],1)
def save(z,o):
    q=(np.clip(10/z,0,1)*65535).astype(int);r=np.zeros(z.shape+(3,),'u1');r[...,0]=q>>8;r[...,1]=q&255;Image.fromarray(r).save(o,lossless=True,quality=90,method=5)
if __name__=='__main__':
    os.makedirs('small/z',exist_ok=True)
    def ring(f):save(shrink(read(f)),f'small/z/{os.path.basename(f)[1:3]}.webp')
    with ThreadPoolExecutor(3) as e:list(e.map(ring,sorted(glob.glob('ring/z*.exr'))))
