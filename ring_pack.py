"""The turn: small pictures five to a sheet, depth ten to a sheet. Singles stay in small/, only the sheets ship."""
import os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D='site/public/v/'
if not os.path.isdir('small'):
    os.makedirs('small');os.rename(D+'l','small/l');os.rename(D+'z','small/z')
for d in 'lz':os.makedirs(D+d,exist_ok=True)
def job(a):
    t,g=a
    if t=='z':
        s=Image.new('RGB',(480,3000))
        for i in range(10):s.paste(Image.open(f'small/z/{g*10+i:02d}.webp').convert('RGB'),(0,300*i))
        s.save(f'{D}z/{g}.webp',lossless=True,quality=90,method=5);return
    s=Image.new('RGB',(960,608*5))
    for i in range(5):
        im=Image.open(f'ring/{t}{g*5+i:02d}.png').convert('RGB').resize((960,600),1);s.paste(im,(0,608*i));s.paste(im.crop((0,599,960,600)).resize((960,8)),(0,608*i+600))
    s.save(f'{D}l/{t}{g}.webp',quality=64,method=5)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:list(e.map(job,[('z',g) for g in range(6)]+[(t,g) for t in('day','dusk') for g in range(12)]))
