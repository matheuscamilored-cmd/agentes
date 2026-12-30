"""Fiscal de bracos do video pronto (HERGE kit/movimento, v1.15): passa o video quadro a quadro, espia toda chamada de braco()
e aponta osso esticado, punho torcido, cotovelo levantado com a mao embaixo e mao que pula.

uso: python3 fiscal_bracos.py PASTA MODULO [MODULO ...]      ex.: python3 fiscal_bracos.py /tmp/s2d v1 v2
Cada MODULO e um video em Skia: pinta(c,t) desenha o instante t e J['dur'] (ou DUR) da a duracao em segundos. braco() vem do
modulo gente (ou do proprio video), com a assinatura braco(c, ombro, mao, (l1,l2), lado, ..., ang=graus_da_mao) e devolve o cotovelo.
Sai com codigo 1 se achar algo. 'pulo' em 1 ou 2 quadros pode ser entrada de cena de proposito: olhe os quadros antes de mexer."""
import sys,math,importlib,importlib.util
def roda(nome,mods,braco,LOG,passo=4,fps=24):
    import skia
    m=importlib.import_module(nome)
    def espia(c,om,mp,l=(210,200),s=1,*a,**k):
        M=c.getTotalMatrix(); d=math.hypot(mp[0]-om[0],mp[1]-om[1]); ct=braco(c,om,mp,l,s,*a,**k); P=[M.mapXY(*p) for p in(om,ct,mp)]
        an=k.get('ang',a[3] if len(a)>3 else None); fa=math.degrees(math.atan2(mp[1]-ct[1],mp[0]-ct[0])); f=sys._getframe(1)
        LOG.append((tuple((p.x(),p.y()) for p in P),d/(l[0]+l[1]),0 if an is None else abs((an-fa+180)%360-180),om,ct,mp,f.f_lineno,f.f_code.co_name)); return ct
    for q in [m]+mods:
        if hasattr(q,'braco'): q.braco=espia
    s=skia.Surface(270,480); c=s.getCanvas(); R={}; ant={}; dur=m.J['dur'] if hasattr(m,'J') else m.DUR
    def nota(k,v): R.setdefault(k,[]).append(v)
    for f in range(0,int(dur*fps),passo):
        LOG.clear(); c.resetMatrix(); c.scale(.25,.25); c.save(); m.pinta(c,f/fps); c.restore(); seq={}; t=round(f/fps,2)
        for P,e,wr,om,ct,mp,ln,fn in LOG:
            k=(ln,fn,sum(1 for x in seq if x[0]==ln)); seq[k]=P
            if e>1.03: nota((ln,fn,'osso esticado'),(t,round(e,2)))
            if wr>78: nota((ln,fn,'punho torcido'),(t,round(wr)))
            if ct[1]<om[1]-15 and mp[1]>om[1]+20: nota((ln,fn,'cotovelo alto'),(t,round(om[1]-ct[1])))
            if k in ant:
                A=ant[k]; j=max(math.dist(P[i],A[i]) for i in(1,2))*4; o=math.dist(P[0],A[0])*4
                if j-o>95*passo/2*.8: nota((ln,fn,'pulo'),(t,round(j)))
        ant=seq
    print(f'== {nome}: '+('nada a apontar' if not R else f'{len(R)} ponto(s)'))
    for (ln,fn,q),v in sorted(R.items()): print(f'  linha {ln} ({fn}): {q}, {len(v)} vez(es), de {v[0][0]} s a {v[-1][0]} s, pior {max(x[1] for x in v)}')
    return len(R)
if __name__=='__main__':
    if len(sys.argv)<3: print(__doc__); sys.exit(2)
    sys.path.insert(0,sys.argv[1]); LOG=[]; n=0
    import gente
    B=gente.braco; mods=[gente]+[importlib.import_module(x) for x in('cenas',) if importlib.util.find_spec(x)]
    for x in sys.argv[2:]:
        for q in mods:
            if hasattr(q,'braco'): q.braco=B
        n+=roda(x,mods,B,LOG)
    sys.exit(1 if n else 0)
