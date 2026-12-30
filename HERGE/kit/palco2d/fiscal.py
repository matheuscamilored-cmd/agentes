"""fiscal.py epNN [passo] : passa o vídeo quadro a quadro (sem gravar) e anota todo braço: punho torcido, cotovelo alto, osso esticado, cotovelo/mão que pula; e lista as cenas em que alguém anda"""
import os; RAIZ=os.path.abspath(os.environ.get('PALCO_RAIZ','.'))  # pasta que guarda epNN/
import sys,math,importlib.util,skia; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import gente as g, palco as pc
pc.surf0=pc.surf; pc.fig0=pc.figura; LOG=[]; _b=g.braco; _g=g.gente
def cena_():
    f=sys._getframe(2); n='?'
    while f:
        q=f.f_code.co_name
        if f.f_code.co_filename.endswith('cenas.py') and q[0]=='s' and (q[1:2].isdigit() or q=='sseg'): n=q
        f=f.f_back
    return n
def espia(c,a,b,p,dobra=1,w=66,L=(215,205),pose='relax',lado=1,ang=None,s=1.,*r,**k):
    m=c.getTotalMatrix(); e,b2=g.cotovelo(a,b,L[0],L[1],dobra); fa=math.degrees(math.atan2(b2[1]-e[1],b2[0]-e[0]))+90; wr=0 if ang is None else abs((ang-fa+180)%360-180); esc=math.hypot(m.getScaleX(),m.getSkewY()) or 1
    LOG.append(('b',cena_(),str(p.get('roupa'))+str(lado),[(q.x(),q.y()) for q in(m.mapXY(*a),m.mapXY(*e),m.mapXY(*b2))],math.hypot(b[0]-a[0],b[1]-a[1])/(L[0]+L[1]),wr,(a,e,b2),esc)); return _b(c,a,b,p,dobra,w,L,pose,lado,ang,s,*r,**k)
def gent(c,p,x,y,s=1.,t=0,*a,**k):
    if isinstance(k.get('pernas'),tuple): LOG.append(('p',cena_(),str(p.get('roupa')),k['pernas']))
    return _g(c,p,x,y,s,t,*a,**k)
_sf={}
def surfinha(k,w=8,h=8,*a,**b): return _sf.setdefault(k,skia.Surface(8,8)) # tela minúscula: só as contas importam, o desenho cai fora e fica rápido
def figsimples(c,fn,*a,**k): n=c.save(); fn(c); c.restoreToCount(n)
M=None
def carrega(ep):
    sp=importlib.util.spec_from_file_location('cenas',f'{RAIZ}/{ep}/cenas.py'); m=importlib.util.module_from_spec(sp); g.braco=espia; g.gente=gent; sp.loader.exec_module(m)
    for q in list(sys.modules.values())+[m]:
        for n,v,o in(('braco',espia,_b),('gente',gent,_g),('surf',surfinha,pc.surf0),('figura',figsimples,pc.fig0)):
            try:
                if q.__dict__.get(n) is o and q is not sys.modules['__main__']: setattr(q,n,v)
            except Exception: pass
    return m
def faixa(j):
    global M; ep,f0,f1,pa=j
    if M is None: M=carrega(ep)
    S=skia.Surface(8,8); c=S.getCanvas(); R={}; ant={}
    def nota(k,v): R.setdefault(k,[]).append(v)
    for f in range(f0,f1,pa):
        LOG.clear(); c.restoreToCount(1); c.resetMatrix(); M.quadro_em(c,f/24+1e-4,f); seq={}
        for x in LOG:
            if x[0]=='p': nota((x[1],x[2],'ANDA'),(round(f/24,2),round(x[3][1]))); continue
            _,ce,q,P,e,wr,(a,el,b),esc=x; k=(ce,q,sum(1 for z in seq if z[:2]==(ce,q))); seq[k]=P; T=round(f/24,2)
            if e>1.03: nota((ce,q,'estica'),(T,round(e,2)))
            if wr>78: nota((ce,q,'punho torcido'),(T,round(wr)))
            if el[1]<a[1]-15 and b[1]>a[1]+20: nota((ce,q,'cotovelo alto'),(T,round(a[1]-el[1])))
            if k in ant:
                A=ant[k]; o=math.hypot(P[0][0]-A[0][0],P[0][1]-A[0][1]); d=max(math.hypot(P[i][0]-A[i][0],P[i][1]-A[i][1]) for i in(1,2))
                if d-o>62*pa*max(.5,esc): nota((ce,q,'pulo'),(T,round(d)))
        ant=seq
    return R
if __name__=='__main__':
    ep=sys.argv[1]; pa=int(sys.argv[2]) if len(sys.argv)>2 else 2; m=carrega(ep); N=int(m.DUR*24); q=max(48,N//32); R={}
    with Pool(4) as p:
        for r in p.imap_unordered(faixa,[(ep,i,min(N,i+q),pa) for i in range(0,N,q)]):
            for k,v in r.items(): R.setdefault(k,[]).extend(v)
    print('==',ep)
    for k,v in sorted(R.items()): v.sort(); print(*k,len(v),v[0],'..',v[-1],'max',max(x[1] for x in v))
