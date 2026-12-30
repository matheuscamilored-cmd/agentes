"""fura_manga.py epNN : acha quadros em que a manga da roupa some (falha da união de formas do Skia)"""
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import fiscal as F, skia, numpy as np; from palco import *; g=F.g
from multiprocessing import Pool
BAD=[]
def espia(c,a,b,p,dobra=1,w=66,L=(215,205),pose='relax',lado=1,ang=None,s=1.,manga=None,mostra_mao=True,reto=False,*r,**k):
    mg=p['manga'] if manga is None else manga
    if mg>0:
        e,b2=g.cotovelo(a,b,L[0],L[1],dobra); lp=g.lp
        q=g.curva([a,(lp(a[0],e[0],.55),lp(a[1],e[1],.55)),(e[0]*.96+(a[0]+b2[0])*.02,e[1]*.96+(a[1]+b2[1])*.02),(lp(e[0],b2[0],.45),lp(e[1],b2[1],.45)),b2],False,.5) if not reto else g.poli([a,b2],False)
        m=skia.PathMeasure(q,False); rr_=skia.Path(); m.getSegment(0,m.getLength()*mg,rr_,True); t=g.tubo(rr_,w); o=g.oval(a[0],a[1],w*.5,w*.5); T=g.uni(t,o); f=48/(L[0]+L[1]+w)
        def R(ps):
            S=skia.Surface(100,100); x=S.getCanvas(); x.translate(50,50); x.scale(f,f); x.translate(-a[0],-a[1]); [x.drawPath(z,skia.Paint(Color=0xffffffff)) for z in ps]; return S.toarray()[:,:,0]>127
        A=R([T]) if T is not None else np.zeros((100,100),bool); B=R([t,o]); d=(A!=B).sum()
        if d>max(6,.03*B.sum()): BAD.append((F.cena_(),int(d),int(B.sum())))
F.espia=espia; F.gent=lambda *a,**k:F._g(*a,**k); M=None
def faixa(j):
    global M; ep,f0,f1=j
    if M is None: M=F.carrega(ep)
    S=skia.Surface(8,8); c=S.getCanvas(); R={}
    for f in range(f0,f1):
        BAD.clear(); c.restoreToCount(1); c.resetMatrix(); M.quadro_em(c,f/24+1e-4,f)
        for n,d,B in BAD: R.setdefault(n,set()).add(f)
    return R
if __name__=='__main__':
    ep=sys.argv[1]; m=F.carrega(ep); N=int(m.DUR*24); R={}
    with Pool(2) as p:
        for r in p.imap_unordered(faixa,[(ep,i,min(N,i+60)) for i in range(0,N,60)]):
            for k,v in r.items(): R.setdefault(k,set()).update(v)
    print(ep,{k:len(v) for k,v in sorted(R.items())})
