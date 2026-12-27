"""The drone keys of one floor and one hour in a single picture, thirteen above each other, so a flight is a few
requests in place of forty-five. Rows are padded to 656 px: a WebP block then never holds two pictures.
01 to 07, 07c, 08 to 12 from the renders; 13 stays by itself (larger) and so do the lifted floors (they have alpha)."""
import os,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
K=[f'{i:02d}' for i in range(1,8)]+['07c']+[f'{i:02d}' for i in range(8,13)];S='key';D='site/public/v/k'
def job(a):
    f,t=a;o=f'{D}/{f:02d}/'
    if t=='z':
        s=Image.new('RGB',(480,300*13))
        for i,k in enumerate(K):s.paste(Image.open(f'{S}/{f:02d}/z{k}.webp').convert('RGB'),(0,300*i))
        s.save(o+'z.webp',lossless=True,quality=90,method=5);return
    s=Image.new('RGB',(1040,656*13))
    for i,k in enumerate(K):
        im=Image.open(f'fly/{"day" if t=="d" else "dusk"}_{f:02d}_{k}.png').convert('RGB');s.paste(im,(0,656*i));s.paste(im.crop((0,649,1040,650)).resize((1040,6)),(0,656*i+650))
    s.save(o+t+'.webp',quality=66,method=4)
if __name__=='__main__':
    # single keys are kept beside the site, only the sheets ship
    if not os.path.isdir(S):os.rename(D,S)
    import shutil
    for f in range(20):
        os.makedirs(f'{D}/{f:02d}',exist_ok=True)
        for n in['d13','n13','z13','dup','nup','zup']:shutil.copy2(f'{S}/{f:02d}/{n}.webp',f'{D}/{f:02d}/')
    with ThreadPoolExecutor(4) as e:list(e.map(job,[(f,t) for f in range(20) for t in 'dnz']))
    print(sum(len(x[2]) for x in os.walk(D)))
