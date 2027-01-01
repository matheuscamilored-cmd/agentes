"""pron.py: confere a PRONUNCIA BRASILEIRA palavra por palavra, pelo som (ECO v1.6, 9.2.2).

  python3 pron.py lista.json              lista = [{"wav":"f1.wav","t":"texto exato"}]; mostra cada medida e, no fim, so' o que esta' ruim
  python3 pron.py lista.json --ruins      so' o resumo
  python3 pron.py --testar                sem modelo e sem audio

 FIM = vogal final fraca (e, o, a) que sumiu ("rede" -> "red")      ruim: nota abaixo de 0,2
 CHI = te/de/ti/di sem o chiado do Brasil (tchi, dji)               ruim: pico abaixo de 3 dB ou menos de 30 ms
 R   = R do comeco (rede, rosto) enrolado: so' mostra, nao tem piso
Controle (31/12/2026): duas vozes brasileiras deram 1 erro de CHI em 40 e 3 de FIM em 194. Vogal final que some antes de outra vogal ("olha essa") e' natural.
NAO mede se a fala soa bem: isso e' do ouvido. Pede numpy, scipy, soundfile, torch e transformers (NT = numero de nucleos, padrao 2)."""
import sys,os,json,re,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
SR=16000
def letras(x,sr,texto):
    L,V=A.logp(x,sr); bl=V.get('<pad>',0); T=len(L); dt=len(x)/sr/T; ws=texto.split(); tk=[]; ow=[]
    for k,w in enumerate(ws):
        s=[c for c in re.sub(r"[^\wáàâãéêíóôõúüç-]",'',w.lower()) if c in V]
        if k: tk.append(V['|']); ow.append((-1,'|'))
        for c in s: tk.append(V[c]); ow.append((k,c))
    S=[bl]
    for t in tk: S+=[t,bl]
    n=len(S); C=np.full(n,-1e9); C[0]=L[0,bl]; C[1]=L[0,S[1]]; B=np.zeros((T,n),np.int8); ok=np.array([i>=2 and S[i]!=bl and S[i]!=S[i-2] for i in range(n)])
    for t in range(1,T):
        p1=np.r_[-1e9,C[:-1]]; p2=np.where(ok,np.r_[-1e9,-1e9,C[:-2]],-1e9); c=np.stack([C,p1,p2]); b=c.argmax(0); C=c.max(0)+L[t,S]; B[t]=b
    i=n-1 if C[n-1]>C[n-2] else n-2; P=[i]
    for t in range(T-1,0,-1): i-=int(B[t,i]); P.append(i)
    P=P[::-1]; R=[]
    for q,(k,c) in enumerate(ow):
        f=[t for t,i in enumerate(P) if i==2*q+1]; 
        # nota da letra contra a melhor alternativa naquele ponto
        R.append([k,c,f[0]*dt,(f[-1]+1)*dt,float(np.exp(np.mean([L[t,S[2*q+1]] for t in f])))])
    return R,ws
def sil(w): return re.findall(r'[aeiouáàâãéêíóôõúü]',w.lower())
def bandas(s):
    if len(s)<160: s=np.pad(s,(0,160-len(s)))
    F=np.abs(np.fft.rfft(s*np.hanning(len(s)),1024))**2; f=np.fft.rfftfreq(1024,1/SR); return F[(f>100)&(f<1000)].sum(),F[(f>=2500)&(f<8000)].sum()
def analisa(wav,texto):
    global A; import soundfile as sf,torch,alinha as A; torch.set_num_threads(int(os.environ.get('NT','2')))
    x,sr=sf.read(wav,dtype='float32'); x=x if x.ndim==1 else x.mean(1); x=A.a16(x,sr); x=np.asarray(x,'float32'); R,ws=letras(x,SR,texto); O=[]
    db=lambda a,b:float(10*np.log10(np.mean(x[int(a*SR):max(int(a*SR)+80,int(b*SR))]**2)+1e-9))
    ini=lambda q:R[q][2]
    for k,w in enumerate(ws):
        q=[i for i,r in enumerate(R) if r[0]==k]
        if not q: continue
        l=''.join(R[i][1] for i in q); prox=R[q[-1]+2][2] if q[-1]+2<len(R) else min(len(x)/SR,R[q[-1]][3]+.12)
        vog=[i for i in q if R[i][1] in 'aeiouáàâãéêíóôõúü']
        if not vog: continue                                                   # palavra sem vogal (RV, TV): nada a medir; o texto devia dizer 'erre ve'
        ton=max(vog[:-1] or vog,key=lambda i:db(R[i][2],R[i][3]+.02))
        if len(vog)>1 and l[-1] in 'eoa':
            i=q[-1]; a=R[i][2]; b=min(prox,a+.14); O.append(dict(w=w,t=round(a,2),tipo='FIM',nota=round(R[i][4],2),ms=round((prox-R[q[-2]][2])*1000),db=round(db(a,b)-db(R[ton][2],R[ton][3]+.02),1)))
        for j,i in enumerate(q[:-1]):
            c,d=R[i][1],R[q[j+1]][1]; fim=(j+2==len(q))
            if c in 'td' and (d in 'ií' or (d=='e' and fim)):
                a=R[i][2]; m=[]
                for h in np.arange(a-.02,a+.14,.01):
                    g=x[int(h*SR):int((h+.02)*SR)]; lo,hi=bandas(g); m.append(10*np.log10((hi+1e-12)/(lo+1e-12)))
                m=np.array(m); O.append(dict(w=w,t=round(a,2),tipo='CHI',pico=round(float(m.max()),1),ms=int(10*(m>-3).sum())))
        if l[0]=='r':
            a=R[q[0]][2]; g=x[int((a-.03)*SR):int((a+.05)*SR)]; g=g-g.mean(); ac=np.correlate(g,g,'full')[len(g)-1:]; ac/=ac[0]+1e-9; O.append(dict(w=w,t=round(a,2),tipo='R',voz=round(float(ac[int(SR/350):int(SR/80)].max()),2),db=round(db(a-.02,a+.04)-db(R[ton][2],R[ton][3]+.02),1)))
    return O
def ruim(o):
    if o['tipo']=='FIM' and o['nota']<.2: return f"{o['w']} em {o['t']} s: a vogal do fim sumiu (nota {o['nota']})"
    if o['tipo']=='CHI' and (o['pico']<3 or o['ms']<30): return f"{o['w']} em {o['t']} s: sem tchi/dji ({o['pico']} dB, {o['ms']} ms)"
def resumo(T):
    """T = {arquivo: medidas}. Devolve as linhas ruins e a conta"""
    n=collections.Counter(); L=[]
    for f,O in T.items():
        r=[ruim(o) for o in O]; n.update(o['tipo'] for o in O); n.update(o['tipo']+' ruim' for o,x in zip(O,r) if x); r=[x for x in r if x]
        if r: L.append(f+'  '+' | '.join(r))
    return L,dict(n)
def testar():
    f=0
    def ok(c,m):
        nonlocal f; f+=not c; print('ok   ' if c else 'FALHA',m)
    ok(ruim(dict(tipo='FIM',w='rede',t=1,nota=.05)) and not ruim(dict(tipo='FIM',w='rede',t=1,nota=.6)),'vogal final')
    ok(ruim(dict(tipo='CHI',w='rede',t=1,pico=1.2,ms=60)) and ruim(dict(tipo='CHI',w='rede',t=1,pico=9,ms=10)) and not ruim(dict(tipo='CHI',w='rede',t=1,pico=9,ms=60)),'chiado')
    ok(not ruim(dict(tipo='R',w='rede',t=1,voz=.9,db=3)),'R nao reprova')
    L,n=resumo({'a':[dict(tipo='CHI',w='de',t=0,pico=0,ms=0)],'b':[dict(tipo='FIM',w='olho',t=0,nota=.9)]}); ok(len(L)==1 and n=={'CHI':1,'CHI ruim':1,'FIM':1},'resumo')
    r=np.random.RandomState(1); t=np.arange(3200)/SR; lo,hi=bandas(np.sin(2*np.pi*400*t[:320])); a,b=bandas(np.diff(r.randn(321))); ok(lo>hi and b>a,'grave e chiado separados')
    print(f,'falha(s)'); return f
if __name__=='__main__':
    if '--testar' in sys.argv: sys.exit(1 if testar() else 0)
    if len(sys.argv)<2: sys.exit(__doc__)
    T={}
    for j in json.load(open(sys.argv[1])):
        f=os.path.basename(j['wav']); T[f]=analisa(j['wav'],j['t'])
        if '--ruins' not in sys.argv:
            print('##',f)
            for o in T[f]: print('  ',o['tipo'].ljust(4),o['w'].ljust(12),{k:v for k,v in o.items() if k not in('w','tipo')},'  <-- RUIM' if ruim(o) else '',flush=True)
    L,n=resumo(T); print('\nRUINS:'); print('\n'.join(L) or 'nenhuma'); print(n)
