"""PNG renders -> what the site loads. Skips what is up to date."""
import os,glob,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D='site/public/v'
for d in 'hlzpf':os.makedirs(f'{D}/{d}',exist_ok=True)
def new(a,b):return not os.path.exists(b) or os.path.getmtime(b)<os.path.getmtime(a)
def lift(im,n):
    # open the shadows of the bath, which has one window, and of the shaded roof
    g=.76 if n.startswith('bath_day') else .8 if n.startswith('bath_dusk') else .8 if n.startswith('roof_day') else 0
    return im.point([round(255*(i/255)**g) for i in range(256)]*3) if g else im
def one(f):
    n=os.path.basename(f)[:-4]
    try:
        if '/ring/' in f:
            for d,w,q in(('h',1600,76),('../small/l',960,64)):
                o=f'{D}/{d}/{n}.webp'
                if new(f,o):im=Image.open(f).convert('RGB');(im if im.width==w else im.resize((w,w*5//8),1)).save(o,quality=q,method=5)
        elif '/pano/' in f:
            o=f'{D}/p/{n}.webp'
            if new(f,o):
                im=Image.open(f).convert('RGB');u=n[-1] in 'ud';s=PANO;im=lift(im,n)
                im.resize((s,s),1).save(o,quality=55 if u else 78,method=5)
        elif '/doll/' in f:
            o=f'{D}/f/{n[5:]}.webp'
            if new(f,o):Image.open(f).save(o,quality=80,method=5)
    except Exception as e:print('skip',n,repr(e)[:60])
PANO=1280
if __name__=='__main__':
    F=glob.glob('ring/d*.png')+glob.glob('pano/*.png');F=['./'+f for f in F]
    with ThreadPoolExecutor(3) as e:list(e.map(one,F))
    for k in {os.path.basename(f)[:-6] for f in F if '/pano/' in f}:
        p=[f'pano/{k}_{c}.png' for c in 'neswud'];o=f'{D}/p/{k}_low.webp'
        if all(map(os.path.exists,p)) and any(new(q,o) for q in p):
            c=Image.new('RGB',(1536,256))
            for i,q in enumerate(p):c.paste(lift(Image.open(q).convert('RGB'),k).resize((256,256),1),(i*256,0))
            c.save(o,quality=60)
    print({d:len(os.listdir(f'{D}/{d}')) for d in 'hlzpf'})
