import json,sys,os,urllib.request,concurrent.futures as cf
H={'User-Agent':'asset-fetch/1.0'};D=os.path.dirname(os.path.abspath(__file__))
def g(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=50) as r:return r.read()
def save(u,p):
    q=os.path.normpath(os.path.join(D,p));assert q.startswith(D+'/')and u.startswith('https://dl.polyhaven.org/')
    if not os.path.exists(q):os.makedirs(os.path.dirname(q),exist_ok=True);b=g(u);open(q,'wb').write(b)
def model(n,res='1k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+n));e=f['gltf'][res]['gltf'];L=[(e['url'],f'm/{n}/{n}.gltf')]+[(v['url'],f'm/{n}/{k}') for k,v in e['include'].items()];return L
def tex(n,res='2k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+n));L=[]
    for k,a in(('Diffuse','diff'),('nor_gl','nor'),('Rough','rough')):
        if k in f:L.append((f[k][res]['jpg']['url'],f't/{n}/{a}.jpg'))
    return L
if __name__=='__main__':
    M,T=[a.split(',') if a!='-' else [] for a in sys.argv[1:3]]
    def safe(fn,n):
        try:return fn(n)
        except Exception as e:print('FAIL',n,repr(e)[:90]);return []
    with cf.ThreadPoolExecutor(10) as x:
        L=[i for r in list(x.map(lambda n:safe(model,n),M))+list(x.map(lambda n:safe(tex,n),T)) for i in r]
        for f in [x.submit(save,*i) for i in L]:
            try:f.result()
            except Exception as e:print('ERR',repr(e)[:120])
    print(len(L),'files')
