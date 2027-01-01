"""escolhe.py: ouve por número cada gravação e fica com a que mais obedece à partitura (ECO, seção 9.3).

  python3 escolhe.py plano.json PASTA_DOS_WAV escolha.json 5,5M,12     [--so 03,07]
  python3 escolhe.py --testar          sem modelo e sem áudio

Mede, frase por frase: palavra forte (altura, duração e volume da sílaba forte contra as outras), desenho do fim, velocidade e som limpo;
a pronúncia também (../pronuncia/pron.py). NÃO diz se a emoção convence, e em sussurro não há tom para medir (use ../atuacao.py):
número bom não é aprovação, o ouvido é do Matheus. Pede numpy, scipy, soundfile, praat-parselmouth, torch, transformers e o modelo do ../pronuncia."""
import sys,os,json,re,warnings; warnings.filterwarnings('ignore'); H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../limpeza',H+'/../pronuncia']
import numpy as np
from lingua import *
LEVE=set('a o e as os um uma de do da dos das em no na nos nas que se me te lhe por pra pro com mas ou é tá ele ela você eu seu sua isso aqui'.split())
def ouve(wav,frs):
    import soundfile as sf,parselmouth as pm,scipy.signal as S,alinha,pron; from limpa import medida; pron.A=alinha
    x,sr=sf.read(wav); x=x if x.ndim==1 else x.mean(1); T=' '.join(f['fala'] for f in frs); R,ws=pron.letras(np.asarray(alinha.a16(x.astype('float32'),sr),'float32'),16000,T)
    p=pm.Sound(x,sr).to_pitch(None,55,420); F=p.selected_array['frequency']; t=p.xs(); med=np.median(F[F>0]) if (F>0).any() else 100; st=np.where(F>0,12*np.log2(np.maximum(F,1)/med),np.nan); st[np.abs(st)>11]=np.nan      # voz rachada: salto de oitava do medidor nao e melodia
    L=[[r for r in R if r[0]==k] for k in range(len(ws))]; db=lambda a,b:10*np.log10(np.mean(x[int(a*sr):max(int(a*sr)+200,int(b*sr))]**2)+1e-10)
    def alto(a,b,q=90): z=st[(t>=a)&(t<=b)]; z=z[~np.isnan(z)]; return float(np.percentile(z,q)) if len(z)>1 else None
    def tom(a,b):       z=st[(t>=a)&(t<=b)]; z=z[~np.isnan(z)]; return float(np.median(z)) if len(z)>1 else None
    ruim=[o for o in pron.analisa(wav,T) if pron.ruim(o)]
    O=[]; k=0
    for f in frs:
        n=len(f['fala'].split()); W=list(range(k,k+n)); k+=n; W=[w for w in W if L[w]]; D={}
        for j,w in enumerate(W):
            lets=''.join(r[1] for r in L[w]); i=tonica(lets); a,b=L[w][0][2],L[w][-1][3]
            if i is None or i>=len(L[w]): i=0
            va=L[w][i][2]; vb=L[w][i+1][2] if i+1<len(L[w]) else min(b+.12,L[W[j+1]][0][2] if j+1<len(W) else b+.12)
            D[w]=dict(p=ws[w],a=a,b=b,va=va,vb=max(vb,va+.03),dur=max(vb-va,.03),db=db(va,max(vb,va+.04)),alt=alto(max(a-.01,va-.05),vb+.05))
        a,b=D[W[0]]['a'],D[W[-1]]['b']; cont=[w for w in W if re.sub(r'\W','',ws[w].lower()) not in LEVE] or W; m=tom(a,b+.1) or 0
        ult=W[-1]; u=D[ult]; fim=tom(max(u['vb']-.02,b-.03),b+.18); 
        if fim is None: fim=tom(u['va'],b+.18)
        r=dict(texto=f['texto'],a=round(a,3),b=round(b,3),vel=round(f['sil']/max(.2,b-a-sum(max(0,D[W[j+1]]['a']-D[W[j]]['b']-.06) for j in range(len(W)-1))),1),forte_fim=None if u['alt'] is None else round(u['alt']-m,1),fim=None if fim is None else round(fim-m,1),comeco=None if (tom(a,a+.3) is None) else round(tom(a,a+.3)-m,1),palavras=[[ws[w],round(D[w]['a'],3),round(D[w]['b'],3)] for w in W])
        pr=[]
        for q in f['fortes']:
            c=[w for w in W if re.sub(r'\W','',ws[w].lower())==re.sub(r'\W','',q.split()[-1].lower())]
            if not c: continue
            w=c[0]; out=[D[z] for z in cont if z!=w] or [D[z] for z in W if z!=w] 
            if not out: continue
            da=(D[w]['alt'] or 0)-np.median([z['alt'] or 0 for z in out]); dd=np.log2(D[w]['dur']/np.median([z['dur'] for z in out])); dv=D[w]['db']-np.median([z['db'] for z in out])
            if w==W[-1] and f['tipo'] in('afirma','qu','exclama'): da+=3; dv+=4; dd-=.25      # ultima palavra: em portugues a voz ja cai ali, entao a comparacao desconta a queda normal
            pr.append(round(float(da/3+dd/.5+dv/3)/3,2)); r['forte']=dict(p=q,tom=round(float(da),1),dur=round(float(2**dd),2),vol=round(float(dv),1))
        r['destaque']=pr[0] if pr else None; O.append(r)
    for o in ruim:
        for r in O:
            if r['a']-.05<=o['t']<=r['b']+.1: r.setdefault('ruim',[]).append(o['w']+':'+o['tipo'])
    return O,medida(x if sr==48000 else S.resample_poly(x,48000,sr),48000)
def nota(r,f,emo):
    """0 a 100 da frase, e por que perdeu ponto"""
    n=100; q=[]; c={'sobe':'simnao','desce':'afirma','no ar':'suspende'}.get(f.get('contorno'),f['tipo']); fi,fo=r['fim'],r['forte_fim']
    if emo=='sussurro': fi=fo=r['destaque']=r['comeco']=None; c='sussurro'                 # só ar: não há tom
    if c in('afirma','exclama','qu') and fi is not None and fi>-1.5: n-=min(25,8*(fi+1.5)); q.append(f'fim não desce ({fi:+})')
    if c in('simnao','né','eco') and max(fo if fo is not None else -9,fi if fi is not None else -9)<2: n-=30; q.append(f'pergunta não sobe ({fo})')
    if c=='qu' and r['comeco'] is not None and r['comeco']<0: n-=10; q.append('pergunta não começa alta')
    if r['destaque'] is not None and r['destaque']<.35: n-=min(25,30*(.35-r['destaque'])); q.append(f"\"{r['forte']['p']}\" fraca ({r['destaque']})")
    lo,hi=(3.8,6.2) if emo!='animada' else (4.8,7.4); v=r['vel']
    if v<lo or v>hi: n-=min(20,12*max(lo-v,v-hi)); q.append(f'velocidade {v}'+(' (rápido demais para ser gente: o alinhamento pode ter errado, ouça)' if v>9 else ''))
    if r.get('ruim'): n-=18*len(r['ruim']); q.append('pronúncia '+', '.join(r['ruim']))
    return round(max(0,n)),q
def testar():
    n=0
    def ok(c,m):
        nonlocal n; n+=not c; print('ok   ' if c else 'FALHA',m)
    b=dict(fim=-4,forte_fim=-1,comeco=1,destaque=.6,vel=5.5,forte=dict(p='buscar')); N=lambda f,e='suspense',**k:nota(dict(b,**k),f,e)[0]; A=dict(tipo='afirma'); Q=dict(tipo='simnao')
    ok(N(A)==100,'obedeceu: 100'); ok(N(A,fim=1)<N(A),'afirmação que não desce perde'); ok(N(Q,forte_fim=5)==100 and N(Q,forte_fim=-2,fim=-3)<=70,'pergunta tem de subir')
    ok(N(A,destaque=-.2)<N(A,destaque=.3)<100,'palavra forte fraca perde'); ok(N(A,vel=8)<100 and N(A,vel=3)<100,'rápida ou lenta demais'); ok(N(A,ruim=['rede:CHI'])==82,'pronúncia ruim')
    ok(N(Q,'sussurro',forte_fim=None,fim=None,destaque=-1)==100,'sussurro não é medido pelo tom'); print(n,'falha(s)'); return n
if __name__=='__main__':
    if '--testar' in sys.argv: sys.exit(1 if testar() else 0)
    SO=set(sys.argv[sys.argv.index('--so')+1].split(',')) if '--so' in sys.argv else set(); AR=[x for i,x in enumerate(sys.argv) if x!='--so' and sys.argv[i-1]!='--so']
    if len(AR)<4: sys.exit(__doc__)
    T=json.load(open(AR[1],encoding='utf-8')); D=AR[2]; S_=(AR[4] if len(AR)>4 else '5,5M,12').split(','); out=json.load(open(AR[3],encoding='utf-8')) if os.path.exists(AR[3]) else {}
    for t in T['tomadas']:
        if SO and t['id'] not in SO: continue
        C=out.get(t['id'],{}).get('todas',{})
        for s in S_:
            w=f"{D}/{T['nome']}{t['id']}_{s}.wav"
            if s in C or not os.path.exists(w): continue
            O,m=ouve(w,t['frases']); N=[nota(r,f,t['emo']) for r,f in zip(O,t['frases'])]; som=0
            if m['vogal']>-27: som=8                                # régua da seção 15
            if m['estalos']>2: som+=5
            C[s]=dict(wav=w,frases=O,notas=[x[0] for x in N],porque=[x[1] for x in N],som=m,nota=round(np.mean([x[0] for x in N])*.6+min(x[0] for x in N)*.4-som))
        if not C: print('!!! SEM ÁUDIO',t['id']); continue
        b=max(C,key=lambda s:C[s]['nota']); out[t['id']]=dict(melhor=b,todas=C); print(t['id'],' '.join(f"{s}:{C[s]['nota']}" for s in C),'-> ',b,'|',' ; '.join(f"{f['texto'][:34]}: {', '.join(q) or 'ok'}" for f,q in zip(t['frases'],C[b]['porque'])),flush=True)
        json.dump(out,open(AR[3],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
