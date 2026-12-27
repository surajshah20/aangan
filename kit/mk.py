"""Website kit. python3 kit/mk.py SHOTS KIT [basta project.json]"""
import json,os,shutil,sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');S=sys.argv[1]+'/';K=os.path.abspath(sys.argv[2]);W=K+'/public/work/aangan/';u='/work/aangan/'
shutil.rmtree(K,ignore_errors=True);os.makedirs(W);os.makedirs(K+'/content');shutil.copytree('site/dist',K+'/public/concepts/aangan')
op=lambda n:Image.open(S+n+'.png').convert('RGB');R=lambda n:Image.open(f'ring/{n}.png').convert('RGB')
def sv(i,n,widths,q=84):
    out=[]
    for w in widths:
        j=i if w==i.width else i.resize((w,round(i.height*w/i.width)),1);f=n+('' if w==widths[-1] else f'-{w}')+'.webp';j.save(W+f,quality=q,method=6);out.append(f'{u}{f} {w}w')
    return i.size,', '.join(out)
def im(i,n,alt):
    i=op(i) if isinstance(i,str) else i;(w,h),ss=sv(i,n,(i.width//2,i.width));return dict(src=f'{u}{n}.webp',alt=alt,width=w,height=h,srcset=ss)
def sec(l,t,b,i):return dict(label=l,title=t,body=b,layout='full',images=[i])
c=Image.open('look/cover.png').convert('RGB');c.save(W+'cover-2880x1370.jpg',quality=88,progressive=True)
for x in(1280,1920,2880):c.resize((x,round(1370*x/2880)),1).save(W+f'cover-{x}.webp',quality=84,method=6)
c.resize((1324,630),1).crop((62,0,1262,630)).save(K+'/public/og-aangan.jpg',quality=88)
H=Image.open('look/hero.png').convert('RGB');hero=im(H,'hero','The Aangan tower at dusk, lit from inside, with dark hills and the Himalaya behind')
m=Image.open('look/herom.png').convert('RGB').resize((1170,2080),1);(mw,mh),_=sv(m,'hero-mobile',[1170])
P=[]
for s,n,a,cap in[('p_tower','phone-tower','Phone: the tower by day','Turn the tower'),('p_floor','phone-home','Phone: a home seen from above with its plan','Open a floor'),('p_walk','phone-room','Phone: standing in the living room','Walk in'),('p_book','phone-visit','Phone: the visit form','Plan a visit')]:(pw,ph),_=sv(op(s),n,[1170]);P.append(dict(src=f'{u}{n}.webp',alt=a,caption=cap,width=pw,height=ph))
J=dict(slug='aangan',title='Aangan',year='2026',liveUrl='/concepts/aangan/',showOnHome=False,
 homeCard=dict(year='2026',middle='BRAND + INTERACTIVE',right='SELF-INITIATED CONCEPT',title='AANGAN',barBackground='#1D2A20',barText='#F4EFE4'),
 workCard=dict(meta='2026 · CONCEPT · PROPERTY + 3D',line='Forty homes above Phewa Lake, each with its own courtyard, to buy or rent'),
 cover=dict(alt='The Aangan tower at dusk, lit from inside, with dark hills and the Himalaya behind',width=2880,height=1370,src=u+'cover-2880x1370.jpg',srcset=', '.join(f'{u}cover-{x}.webp {x}w' for x in(1280,1920,2880))),
 hero=dict(desktop=hero,mobile=dict(media='(max-width: 767px), (orientation: portrait)',src=u+'hero-mobile.webp',width=mw,height=mh),titleColor='#F4EFE4',backgroundFallback='#141C33'),
 tagline='IDENTITY · ARCHITECTURE · 3D',intro='Every home keeps its courtyard.',description='A concept website for a tower of forty homes in Pokhara. Turn the tower, fly to a floor and walk through the rooms.',
 facts={'Type':'Self-initiated concept','Scope':'Naming, identity, architecture, 3D, website','Built with':'Blender, WebGL, JavaScript','Year':'2026'},
 sections=[
 sec('THE IDEA','City flats lose the courtyard',['An aangan is the open courtyard of a Nepali house, where grain dries, children play and the family sits in the sun. We designed a tower that gives every home one, twenty floors up.','The website sells the homes, to buy or to rent. It starts with the building itself: drag to walk round it, by day, at dusk or at night.'],im('s_tower','screen-tower','Website: the tower by day with a panel of all forty homes')),
 sec('THE NAMES','Forty homes, forty trees',['Each home is named after the Nepali tree that would grow in its courtyard: Champa, Kafal, Lapsi, Laliguras. A name is easier to go back to than a flat number.','Point at any floor and the home names itself, with its price.'],im('s_dusk','screen-dusk','Website: the tower at dusk with one home picked out by name and price')),
 sec('THE FLOOR','A drone takes you to your floor',['Choose a floor and the camera flies in, level with it. The floors above lift off and you look down into both homes, furnished, with the forest far below. A card gives the plan, size, price and which way the rooms face.','For homes that can be bought or rented, the site asks how long you will stay and compares the two costs.'],im('s_floor','screen-floor','Website: one floor open from above beside a card with plan, price and a buy or rent comparison')),
 sec('THE ROOMS','Walk in and look round',['There are eight places to stand, each a full picture all the way round you. Arrows lead from room to room and a small plan shows where you are looking.'],im('s_walk','screen-living','Website: standing in the living room by day')),
 sec('THE EVENING','See it when the lamps are on',['The same slider that lights the tower lights the rooms. Most people come home after dark, so the evening matters as much as the view.'],im('s_night','screen-evening','Website: the bedroom at dusk with its lamps on and the lake outside')),
 sec('THE PLACE','The building is invented. The hill is real.',['The hills, Phewa Lake and the mountains are shaped from open elevation data for the slope south of the lake in Pokhara. The forest and the town houses are ours, placed on that ground.'],im('s_yard','screen-courtyard','Website: the courtyard with its tree and the mountains beyond'))],
 phones=dict(title='On a phone',images=P),
 palette=[['Forest shade','#1D2A20'],['Lime plaster','#F4EFE4'],['Brick','#A8401F'],['To buy','#FFB84D'],['To rent','#5FD0DC']],
 disclaimer='Self-initiated concept by RASH Studio. The building, homes, prices and availability are invented, and nothing is for sale. Elevation data: Terrain Tiles, from SRTM and other public sources. Some furniture, plants and textures are from Poly Haven (CC0).',
 seo=dict(title='Aangan · RASH Studio',description='A self-initiated concept: forty homes above Phewa Lake in Pokhara, each with its own courtyard. Turn the tower, open a floor and walk in.',ogImage='/og-aangan.jpg'))
if len(sys.argv)>3:b=json.load(open(sys.argv[3]));print('keys missing',[k for k in b if k not in J],'extra',[k for k in J if k not in b])
json.dump(J,open(K+'/content/project.json','w'),ensure_ascii=False,indent=2);shutil.copy('kit/PROMPT.md',K+'/PROMPT.md')
def walk(x):
    if isinstance(x,dict):[walk(v) for v in x.values()]
    elif isinstance(x,list):[walk(v) for v in x]
    elif isinstance(x,str) and x.startswith(('/work/','/og')):
        for p in x.split(', '):assert os.path.exists(K+'/public'+p.split(' ')[0]),p
walk(J);print('all image paths exist')
