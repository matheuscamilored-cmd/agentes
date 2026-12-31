"""curva_boca.py: do tempo dos sons (som_boca.alinha) para o movimento da boca, quadro a quadro.
Regras usadas (animacao classica + coarticulacao de Cohen e Massaro):
 - a boca chega ANTES do som (ANTES = 50 ms, ~2 quadros de 24); - p/b/m fecham de verdade e f/v encostam o labio no dente por pelo menos 2 quadros;
 - consoante de lingua (t d n l r k g) quase nao tem forma propria: herda a vogal do lado; - "o" e "u" comecam a arredondar na consoante anterior;
 - silaba forte abre mais, fraca abre menos, e o volume da voz manda no tamanho; - silencio curto nao fecha a boca toda.
Canais: abre 0..1 | largo -1 (bico) .. +1 (esticada) | dente 0..1 (labio de baixo no dente) | fecha 0..1 | cerra 0..1 (dentes juntos)"""
import numpy as np
ANTES=.05; CANAIS=('abre','largo','dente','fecha','cerra')
#          abre  largo dente fecha cerra | peso: abre largo resto, alcance (s)
ALVO={'a':(.95,.05,0,0,0, 1.,.7,1.,.075),'ã':(.62,.05,0,0,0,1.,.6,1.,.075),'e':(.52,.50,0,0,0,1.,.9,1.,.07),'é':(.70,.35,0,0,0,1.,.9,1.,.07),'i':(.26,.85,0,0,.2,.9,1.1,1.,.065),
 'ó':(.80,-.62,0,0,0,1.,1.8,1.,.085),'o':(.56,-.92,0,0,0,1.2,2.2,1.,.09),'u':(.26,-1.,0,0,0,1.,2.,1.,.09),'w':(.22,-1.,0,0,0,.7,1.4,1.,.08),
 'x':(.16,-.45,0,0,.9,1.1,.9,1.2,.05),'j':(.18,-.45,0,0,.8,1.1,.9,1.2,.05),'s':(.12,.30,0,0,1.,1.2,.5,1.3,.045),
 'f':(.08,.10,1.,0,0,2.2,.5,3.,.04),'v':(.10,.10,1.,0,0,2.,.5,3.,.04),'p':(0,.0,0,1.,0,3.,.3,4.,.038),'b':(0,.0,0,1.,0,3.,.3,4.,.038),'m':(0,.0,0,1.,0,3.,.3,4.,.042),
 't':(.20,.1,0,0,.5,.7,.15,.7,.035),'d':(.24,.1,0,0,.3,.6,.15,.6,.035),'n':(.26,.1,0,0,.1,.5,.15,.5,.035),'l':(.34,.1,0,0,0,.45,.15,.5,.035),'r':(.32,.05,0,0,0,.4,.12,.4,.03),
 'lh':(.30,.3,0,0,.1,.6,.3,.5,.04),'nh':(.26,.3,0,0,.1,.6,.3,.5,.04),'k':(.34,.05,0,0,0,.35,.1,.4,.035),'g':(.32,.05,0,0,0,.35,.1,.4,.035),'rr':(.36,.05,0,0,0,.35,.1,.4,.035),'_':(0,0,0,0,0,.8,.8,.8,.07)}
def curvas(S,vol,dur,fps=30,exagero=1.,sobra=.4,fechado_no_silencio=1.):
    """-> t (centro de cada quadro), dict canal -> vetor. vol = energia em dB a cada 20 ms"""
    n=int(np.ceil((dur+sobra)*fps)); t=np.arange(n)/fps; q=t+ANTES
    v=np.asarray(vol,float); hi=np.percentile(v[v>v.max()-25],80); g=np.clip(1+(v-hi)/22,.35,1.12); tv=np.arange(len(v))*.02+.01
    num=np.zeros((5,n)); den=np.full((5,n),1e-6); sil=np.zeros(n)
    for i,s in enumerate(S):
        al=ALVO.get(s['som'],ALVO['_']); a,b=s['a'],s['b']; me=(b-a)/2; c=(a+b)/2; vg=s['cl'] in('aa','E','ih','oh','ou'); T=np.array(al[:5]); wj,wl,wr,al_=al[5:]
        if s['som']=='_':
            if .02<b-a<.14 and 0<i<len(S)-1: continue                    # respiro curtinho no meio da frase: a boca nao fecha
            T[3]=0; wj=wl=wr=1.2
        elif vg: k=float(np.interp(c,tv,g)); T[0]*=(.55+.45*s['ton'])*(.45+.55*k)*exagero; T[1]*=.8+.2*s['ton']
        w=np.array([wj,wl,wr,wr,wr])[:,None]; d=np.maximum(np.abs(q-c)-me*.55,0)
        ar=al_*(1.35 if s['som'] in 'oóuw' else 1.); esq=q<c; al2=np.where(esq,ar*(1.5 if s['som'] in 'oóuw' else 1.),ar)   # o bico comeca antes
        D=w*np.exp(-(d/al2)**1.5)[None]; num+=D*T[:,None]; den+=D; sil+=D[0]*(s['som']=='_')
    sil+=np.where(q>dur,1e-3,0)+np.where(q<S[0]['a'],1e-3,0); R=num/den; fala=1-np.clip(sil/(den[0]),0,1)*fechado_no_silencio
    g3=np.exp(-.5*(np.arange(-2,3)/.7)**2); g3/=g3.sum(); R[1]=np.convolve(np.pad(R[1],2,'edge'),g3,'valid')
    for i,s in enumerate(S):                                             # o que TEM que encostar, encosta por 2 quadros
        if s['som'] in('p','b','m','f','v'):
            c=(s['a']+s['b'])/2; h=max((s['b']-s['a'])/2*.7,1.05/fps); k=np.clip(1-(np.abs(q-c)-h)/(1.6/fps),0,1); k=k*k*(3-2*k); L=3 if s['som'] in 'pbm' else 2
            R[L]=np.maximum(R[L],k); R[0]*=1-k*(1. if L==3 else .85)
    R[4]*=1-np.clip(R[0]*1.6,0,1)*.6
    fala=np.clip(np.maximum(fala*1.25-.12,np.maximum(R[2],R[3])),0,1)
    return t,{**{c:np.clip(R[i],-1 if c=='largo' else 0,1) for i,c in enumerate(CANAIS)},'fala':fala}
def boca_de(wav,texto,fps=30,**k):
    from som_boca import alinha
    S,e,d=alinha(wav,texto); t,C=curvas(S,e,d,fps,**k); return S,t,C
if __name__=='__main__':
    import sys
    S,t,C=boca_de(sys.argv[1],sys.argv[2])
    for i in range(0,len(t)): s=next((x['som'] for x in S if x['a']<=t[i]<x['b']),''); print(f"{t[i]:.2f} {s:3s}",' '.join(f"{c[:2]}{C[c][i]:+.2f}" for c in C))
