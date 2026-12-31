"""som_boca.py: da voz (WAV) + o texto falado para o tempo de cada som e as curvas da boca. Portugues do Brasil, sem placa de video, em menos de 1 s por fala.
1) fones(texto): letras -> sons do portugues daqui (m final nao fecha o labio, l final vira u, o/e final viram u/i, te/ti/de/di chiam).
2) alinha(wav, texto): encaixa esses sons na voz com o modelo lipsync-2d (6,5 MB, Apache-2.0). Como o texto e' conhecido, ele so' acha o TEMPO, nunca troca o som.
3) curvas(...): transforma em movimento com coarticulacao (cada som puxa os vizinhos), boca antes do som, fechada de verdade no p/b/m e no f/v.
Uso: python som_boca.py voz.wav "Achei voces."                       lista os sons com o tempo
     python som_boca.py voz.wav "Achei voces." boca.json --qps 30 --quadro 290 --duracao 14     escreve o boca.json do TRITAO (16.1 dele)
     python som_boca.py --flat falas.txt visemas.json --qps 24 --duracao 60     visemas.json do flat.js, o vídeo todo; uma fala por linha: segundo em que entra | voz.wav | texto
     python som_boca.py --testar                                     regras do portugues e da boca, sem audio"""
import sys,json,re,os,numpy as np
os.environ.setdefault('HF_HUB_DISABLE_XET','1')
_M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'modelo','lipsync_student_offline_fp16.onnx')   # copia guardada: nao precisa de internet
if os.path.exists(_M): os.environ.setdefault('LIPSYNC_2D_MODEL',_M)
C15=('sil','PP','FF','TH','DD','kk','CH','SS','nn','RR','aa','E','ih','oh','ou'); IX={k:i for i,k in enumerate(C15)}
VOG='aáàâãeéêiíoóôõuúü'; ACC='áàâéêíóôú'; TIL='ãõ'
# ------------------------------------------------ 1) letras -> sons
def _tonica(w):
    v=[i for i,c in enumerate(w) if c in VOG]
    if not v: return -1
    for i in v:
        if w[i] in ACC: return i
    for i in v:
        if w[i] in TIL: return i
    nuc=[v[0]]
    for a,b in zip(v,v[1:]):                                             # junta ditongo (vogal + i/u)
        if b==a+1 and w[b] in 'iu': continue
        nuc.append(b)
    fraco=re.search(r'(a|e|o|as|es|os|am|em|ens)$',w) is not None
    return nuc[-2] if fraco and len(nuc)>1 else nuc[-1]
def fones(texto):
    """-> [(som, classe, peso_da_tonica, indice_da_palavra)]"""
    out=[]
    for iw,p in enumerate(texto.split()):
        w=re.sub(r'[^a-zà-ü]','',p.lower()); ton=_tonica(w); n=len(w); i=0; mono=n<=2 and not any(c in ACC for c in w)
        def add(s,c,vog=False): out.append((s,c,(1. if vog and i_==ton and not mono else .72 if vog else 1.),iw))
        while i<n:
            c=w[i]; d=w[i:i+2]; nx=w[i+1] if i+1<n else ''; i_=i; fim=i==n-1; pv=w[i-1] if i else ''
            if d in('ch','lh','nh','rr','ss','sc','qu','gu'):
                if d=='ch': add('x','CH'); i+=2; continue
                if d in('lh','nh'): add(d,'nn'); i+=2; continue
                if d=='rr': add('rr','kk'); i+=2; continue
                if d=='ss' or (d=='sc' and i+2<n and w[i+2] in 'eiéêí'): add('s','SS'); i+=2; continue
                if d in('qu','gu') and i+2<n and w[i+2] in VOG:
                    add('k' if c=='q' else 'g','kk')
                    if w[i+2] not in 'eiéêí': add('w','ou')
                    i+=2; continue
            if c in VOG:
                nas=nx in('m','n') and nx and (i+2>=n or w[i+2] not in VOG+'h')
                if c in 'aáàâã': add('ã' if nas or c in 'ãâ' else 'a','aa',True)
                elif c in 'eéê':
                    add('i','ih',True) if fim and i!=ton and n>1 else add('é' if c=='é' else 'e','E',True)
                    if nas and i+2>=n: add('i','ih',False)               # vem = vẽi
                elif c in 'ií': add('i','ih',True)
                elif c in 'oóôõ': add('u','ou',True) if (fim or w[i:]=='os') and i!=ton and n>1 or w=='o' else add('ó' if c=='ó' else 'o','oh',True)
                else: add('u','ou',True)
                if nas:                                                  # nasal: o m/n nao fecha o labio (so' antes de p/b, que ja' fecham)
                    if i+2<n and w[i+2] not in 'pb': add('n','nn')
                    i+=2; continue
            elif c in 'pbm': add(c,'PP')
            elif c in 'fv': add(c,'FF')
            elif c in 'td': add(c,'CH' if nx in 'ií' and nx or (nx=='e' and i+2==n and i+1!=ton) else 'DD')
            elif c=='l': add('u','ou') if (not nx or nx not in VOG) else add('l','DD')
            elif c=='n': add('n','nn')
            elif c=='r': add('rr','kk') if i==0 or not nx or nx not in VOG else add('r','DD')
            elif c in 'sz' or c=='ç': add('s','SS')
            elif c=='c': add('s','SS') if nx and nx in 'eiéêí' else add('k','kk')
            elif c=='g': add('j','CH') if nx and nx in 'eiéêí' else add('g','kk')
            elif c=='j' or c=='x': add('j' if c=='j' else 'x','CH')
            elif c in 'kq': add('k','kk')
            elif c=='y': add('i','ih')
            elif c=='w': add('u','ou')
            i+=1
    return out
# ------------------------------------------------ 2) tempo de cada som
_R=None
def _post(wav):
    """probabilidade das 15 formas a cada 20 ms + volume"""
    global _R
    from lipsync_2d import cli,features
    if _R is None: _R=cli._load_model_runner(cli.resolve_model_path(None,'Lumonopolis/lipsync-2d'))
    cues,v15,_,_,dur,_=cli._analyze_wav(_R,wav,'auto',1.2,40.)
    x,_=cli.load_wav_mono_16k(wav); e=features.compute_frame_energy_db(features.normalize_speech_rms(x),frame_ms=20)[:len(v15)]
    return v15,e,dur,x
# o modelo nao foi treinado em portugues: cada som aceita tambem as formas vizinhas
PAR=dict(sil={},PP=dict(sil=.25,FF=.1),FF=dict(PP=.2,SS=.1),DD=dict(nn=.6,TH=.5,SS=.2,RR=.3,kk=.2,sil=.1),kk=dict(DD=.3,RR=.3,sil=.25,nn=.2),CH=dict(SS=.5,DD=.2),SS=dict(CH=.35,TH=.3,DD=.2),nn=dict(DD=.6,ih=.15,kk=.2),aa=dict(E=.4,oh=.3,ih=.1),AN=dict(E=.5,oh=.5,ou=.45,nn=.5,ih=.35,RR=.3),E=dict(ih=.5,aa=.4),ih=dict(E=.4,ou=.1),oh=dict(ou=.5,aa=.4),ou=dict(oh=.5,ih=.1))
def alinha(wav,texto):
    F=fones(texto); P,e,dur,x=_post(wav); T=len(P); L=[]
    q=np.clip((e-(e.max()-34))/10,0,1)                                   # 0 = silencio
    def emi(c,som=''):
        v=P[:,IX[c]].copy()
        for k,m in PAR['AN' if som=='ã' else c].items(): v=np.maximum(v,P[:,IX[k]]*m)
        v=.02+.98*v                                                      # (o 'a' nasal engana o modelo: aceita mais formas)
        return np.log(v)+(np.log(.03+.97*(1-q)) if c=='sil' else np.log(.15+.85*q) if c in('aa','E','ih','oh','ou') else 0)
    S=[('_','sil',0,-1)]
    for i,f in enumerate(F):
        if i and f[3]!=F[i-1][3]: S.append(('_','sil',0,-1))
        S.append(f)
    S.append(('_','sil',0,-1)); N=len(S); E=np.stack([emi(s[1],s[0]) for s in S],1); op=[s[0]=='_' for s in S]
    V=[c in('aa','E','ih','oh','ou') for _,c,_,_ in S]
    D=np.full((T,N),-1e9); B=np.zeros((T,N),int); D[0,0]=E[0,0]; D[0,1]=E[0,1]
    cs=[-.02 if o else -.10 if v else -.32 for o,v in zip(op,V)]          # custo de continuar: consoante e' curta
    for t in range(1,T):
        for j in range(N):
            c=[(D[t-1,j]+cs[j],j)]
            if j: c.append((D[t-1,j-1],j-1))
            if j>1 and op[j-1]: c.append((D[t-1,j-2],j-2))
            m=max(c); D[t,j]=m[0]+E[t,j]; B[t,j]=m[1]
    j=N-1 if D[-1,N-1]>D[-1,N-2] else N-2; cam=[j]
    for t in range(T-1,0,-1): j=B[t,j]; cam.append(j)
    cam=cam[::-1]; o=[]
    for t,j in enumerate(cam):
        if o and o[-1]['j']==j: o[-1]['b']=round((t+1)*.02,3)
        else: o.append(dict(j=j,som=S[j][0],cl=S[j][1],a=round(t*.02,3),b=round((t+1)*.02,3),ton=S[j][2],pal=S[j][3],p=0))
    for s in o: s['p']=round(float(np.mean(np.exp(E[int(s['a']*50+.5):int(s['b']*50+.5),s['j']]))),2); del s['j']
    return o,e,dur
def boca_json(S,voz,qps,quadro,duracao):
    """o mapa que o `tritao.py boca` le: cada som com o segundo dentro da voz; pausa curta no meio nao entra"""
    L=[k for k in S]
    while L and L[0]['som']=='_': L.pop(0)
    while L and L[-1]['som']=='_': L.pop()
    return dict(fala=voz,qps=qps,quadro=quadro,duracao=duracao,pontos=[dict(som='pausa' if k['som']=='_' else k['som'],na_fala=k['a'],**({} if k['pal']<0 else dict(palavra=k['pal']+1))) for k in L if k['som']!='_' or k['b']-k['a']>=.14],fim=dict(na_fala=L[-1]['b']))
def letra(k):
    """a forma do flat.js (as letras do voz.py) para um quadro das curvas"""
    if k['fala']<.35: return 'X'
    if k['fecha']>.6: return 'A'
    if k['dente']>.6: return 'G'
    if k['largo']<-.35 and k['cerra']<.6: return 'E' if k['abre']>.34 else 'F'
    if k['abre']>.58: return 'D'
    return 'B' if k['cerra']>.35 or k['abre']<.22 or k['largo']>.6 else 'C'
def flat(lista,sai,fps,dur):
    from curva_boca import boca_de
    v=['X']*int(np.ceil(dur*fps))
    for ln in open(lista,encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        t0,voz,txt=[x.strip() for x in ln.split('|',2)]; S,T,C=boca_de(os.path.join(os.path.dirname(os.path.abspath(lista)),voz),txt,fps)
        for i in range(len(T)):
            q=int(round(float(t0)*fps))+i; L=letra({c:float(x[i]) for c,x in C.items()})
            if 0<=q<len(v) and L!='X': v[q]=L
    json.dump(dict(fps=fps,v=v),open(sai,'w')); print('escrito',sai,'·',len(v),'quadros')
def testar():
    from curva_boca import curvas
    n=0
    def ok(c,m):
        nonlocal n; n+=not c; print('ok   ' if c else 'FALHA',m)
    cl=lambda t:[f[1] for f in fones(t)]; so=lambda t:[f[0] for f in fones(t)]
    ok(all('PP' not in cl(w) for w in('vem','com','tem','alguém')),'o m do fim nao fecha a boca')
    ok(cl('mamãe').count('PP')==2 and cl('campo').count('PP')==1,'o m do comeco e o p fecham')
    ok(so('gente')[-2:]==['t','i'] and cl('gente')[-2]=='CH' and so('gato')[-1]=='u','te vira tchi, o final vira u')
    ok(so('Brasil')[-1]=='u' and so('quero')[0]=='k' and so('água')[-2:]==['w','a'],'l final, qu e gu')
    S=[dict(som='_',cl='sil',a=0,b=.2,ton=0,pal=-1),dict(som='m',cl='PP',a=.2,b=.3,ton=1,pal=0),dict(som='a',cl='aa',a=.3,b=.6,ton=1,pal=0),dict(som='_',cl='sil',a=.6,b=.8,ton=0,pal=-1)]
    t,C=curvas(S,[-60]*10+[-20]*20+[-60]*10,.8,30)
    ok((C['fecha']>.9).sum()>=2,'o m fecha por 2 quadros'); ok(t[C['abre'].argmax()]<=.45 and C['abre'].max()>.6,'o a abre, antes do meio do som'); ok(C['fala'][0]<.05 and C['fala'][-1]<.05,'parado antes e depois')
    L=''.join(letra({c:float(x[i]) for c,x in C.items()}) for i in range(len(t))); ok('AA' in L and 'D' in L and L.index('A')<L.index('D') and L[0]=='X'==L[-1],'letras do flat.js: '+L)
    j=boca_json(S,'v.wav',30,10,3); ok([p['som'] for p in j['pontos']]==['m','a'] and j['fim']['na_fala']==.6,'boca.json do TRITAO')
    print(f'{n} falha(s)'); return n
if __name__=='__main__':
    A=sys.argv[1:]
    if A==['--testar']: sys.exit(1 if testar() else 0)
    if A[:1]==['--flat'] and len(A)>=3: op=dict(zip(A[3::2],A[4::2])); flat(A[1],A[2],float(op.get('--qps',24)),float(op.get('--duracao',60))); sys.exit()
    if len(A)<2: sys.exit(__doc__)
    s,e,d=alinha(A[0],A[1]); W=A[1].split(); op=dict(zip(A[3::2],A[4::2]))
    for k in s: print(f"{k['a']:.2f}-{k['b']:.2f} {k['som']:3s} {k['cl']:3s} {k['p']:.2f} {W[k['pal']] if k['pal']>=0 else ''}")
    if len(A)>2: json.dump(boca_json(s,os.path.relpath(A[0],os.path.dirname(os.path.abspath(A[2]))),float(op.get('--qps',30)),int(op.get('--quadro',0)),float(op.get('--duracao',d+1))),open(A[2],'w'),ensure_ascii=False,indent=1); print('escrito',A[2])
