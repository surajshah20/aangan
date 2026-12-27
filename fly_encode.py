"""Drone keys -> what the site loads. fly_encode.py [floor ...]"""
import glob,os,sys,re
import numpy as np
from scipy.ndimage import grey_closing
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from depth import read,shrink,save
O='key';F='site/public/v/f'
def new(a,b):return not os.path.exists(b) or os.path.getmtime(b)<os.path.getmtime(a)
def one(p):
    m=re.match(r'(day|dusk)_(\d\d)_(\w+)$',os.path.basename(p)[:-4]);t,f,k=m.groups();d=f'{O}/{f}';os.makedirs(d,exist_ok=True);o=f'{d}/{"d" if t=="day" else "n"}{k}.webp'
    if not new(p,o):return
    try:im=Image.open(p);im.load()
    except Exception as e:print('skip',p,e);return
    if k=='13':
        os.makedirs(F,exist_ok=True);im.convert('RGB').save(f'{F}/{f}_{t}.webp',quality=78,method=5);im=im.resize((1200,750),1)
    if k=='up':
        # carry colour and depth a little way out past the edge, so neither turns black there
        a=np.asarray(im).astype(float);c,al=a[...,:3],a[...,3:]/255;b=np.asarray(Image.fromarray((c*al).astype('u1')).resize((75,47),1)).astype(float);w=np.asarray(Image.fromarray((al[...,0]*255).astype('u1')).resize((75,47),1)).astype(float)[...,None]/255
        g=np.asarray(Image.fromarray(np.clip(b/np.maximum(w,.02),0,255).astype('u1')).resize(im.size,1));x=np.where(al>.1,c,g).astype('u1');Image.fromarray(np.dstack([x,a[...,3].astype('u1')])).save(o,quality=74,method=5,exact=True)
    else:im.convert('RGB').save(o,quality=66,method=5)
    e=p[:-4]+'.exr'
    if t=='day' and os.path.exists(e):
        z=read(e)
        if k=='up':
            z=1/grey_closing(1/z,size=(7,7));z=shrink(z);z[z>1e4]=1e6
            for _ in range(300):
                n=np.pad(z,1,mode='edge');q=np.minimum.reduce([n[1:-1,:-2],n[1:-1,2:],n[:-2,1:-1],n[2:,1:-1]]);b=(z>=1e6)&(q<1e6)
                if not b.any():break
                z=np.where(b,q,z)
            save(z,f'{d}/zup.webp')
        else:
            # light passes glass or stops on it by chance; close those pinholes so a pane is one surface
            i=grey_closing(1/z,size=(7,7));save(shrink(1/i),f'{d}/z{k}.webp')
if __name__=='__main__':
    w=sys.argv[1:];l=[p for p in sorted(glob.glob('fly/*.png')) if not w or os.path.basename(p).split('_')[1] in w]
    with ThreadPoolExecutor(3) as e:list(e.map(one,l))
    os.system(f'du -sh {O} {F} | cat')
