"""partitura.py: lê o roteiro com as marcas de voz, avisa o que um diretor de locução avisaria e vira pedido de gravação (ECO, seção 9.3).

  python3 partitura.py confere roteiro.txt                  avisos, tempo de fala e o desenho de cada frase, ANTES de gravar
  python3 partitura.py plano   roteiro.txt plano.json       as tomadas: emoção, palavra forte, pausas, contorno
  python3 partitura.py lista   plano.json lista.json 5,5M,12     uma gravação por tomada e semente (5M = palavra forte em MAIÚSCULA)
  python3 partitura.py limpo   roteiro.txt                  o roteiro sem as marcas (legenda, eco.py, conferir.py); as linhas de # ficam
  python3 partitura.py --testar
  --vozes vozes.json    a gravação-guia de cada emoção de cada voz (molde: vozes_modelo.json)

MARCAS  [suspense: o que a fala quer]  *palavra forte*  / respiro  // pausa  [pausa 1.2] silêncio  (devagar) (rápido)  (sobe) (desce) (no ar)
        {palavra=som}  # virada: onde a história vira
Só biblioteca padrão. Não grava: quem grava é o grava.py; quem ouve por número é o escolhe.py; quem junta é o monta.py."""
import sys,re,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lingua import *
A=os.path.dirname(os.path.abspath(__file__)); _d=os.path.join(A,'..','..','receitas','pronuncia.json')
DIC={k:v for k,v in json.load(open(_d,encoding='utf-8')).items() if k[0]!='_'} if os.path.exists(_d) else {}     # o dicionário da casa, o mesmo do eco.py
ARQ=sys.argv[sys.argv.index('--vozes')+1] if '--vozes' in sys.argv else A+'/vozes_modelo.json'
EMO={k:v for k,v in json.load(open(ARQ,encoding='utf-8')).items() if k[0]!='_'}
RESP,PAUSA=.25,.6; PV=.28; PP=.42                                    # respiro, pausa, virgula, ponto
EVITA=r'\b(morreu|morto|morta|matou|matar|suic[ií]dio)\b'
LIDO=[(r'\best(á|ou|ão|ava)\b',{'está':'tá','estou':'tô','estão':'tão','estava':'tava'}),(r'\bpara\b',{'para':'pra'}),(r'\bnós\b',{'nós':'a gente'})]
INGLES=r'\b\w*(w|sh|ck|oo|ee|th|ing\b|tt)\w*\b'
def le(arq):
    H={'vozes':{}}; L=[]; sil=0
    for n,l in enumerate(open(arq,encoding='utf-8'),1):
        l=l.strip()
        if not l: continue
        if l[0]=='#':
            if not re.match(r'#\s*virada\s*:',l): L.append(dict(nota=l,n=n))
            m=re.match(r'#\s*([\wáâãéêíóôõúç_ ]+):\s*(.*)',l)
            if m:
                k,v=m[1].strip().lower(),m[2].strip()
                if k=='vozes': H['vozes']={p.split('=')[0].strip().lower():p.split('=')[1].strip() for p in v.split(',') if '=' in p}
                elif k=='virada': L.append(dict(virada=v,nota=l,n=n))
                else: H[k]=v
            continue
        m=re.fullmatch(r'\[pausa ([\d.,]+)\]',l)
        if m:
            s=float(m[1].replace(',','.')); alvo=next((x for x in reversed(L) if 'frases' in x),None)
            if alvo: alvo['frases'][-1]['pausa']=s
            continue
        m=re.match(r'^([A-ZÁÉÍÓÚ][\wáâãéêíóôõúç]*(?: [\wáâãéêíóôõúç]+){0,2})\s*(\[[^\]]*\])?\s*:\s+(.+)$',l); quem='narrador'
        if m and (m[1].lower() in H['vozes'] or m[2]): quem=m[1].lower(); l=(m[2] or '')+' '+m[3]
        emo=int_=''; m=re.match(r'^\s*\[([^\]:]+?)(?::\s*([^\]]+))?\]\s*(.*)$',l)
        if m and not m[1].startswith('pausa'): emo,int_,l=m[1].strip().lower(),m[2] or '',m[3]
        L.append(dict(n=n,quem=quem,emo=emo,intencao=int_,frases=frases(l)))
    return H,L
def frases(l):
    """corta a linha em frases; cada uma guarda palavra forte, pausa depois, ritmo e contorno"""
    l=re.sub(r'\[pausa ([\d.,]+)\]',r'⟦\1⟧',l); P=re.findall(r'.+?(?:[.!?…]+(?=\s|$|\()(?!(?<=\.\.\.)\s+\*?[a-záéíóúâêôãõç])(?!(?<=…)\s+\*?[a-záéíóúâêôãõç])|$)(?:\s*\((?:sobe|desce|no ar)\))?(?:\s*(?://|⟦[\d.,]+⟧))?',l); O=[]
    for p in P:
        p=p.strip()
        if not pal(re.sub(r'\(.*?\)|⟦.*?⟧','',p)): continue
        f=dict(pausa=None,ritmo=1.,forca=None); m=re.search(r'⟦([\d.,]+)⟧$',p)
        if m: f['pausa']=float(m[1].replace(',','.'))
        if p.endswith('//'): f['pausa']=PAUSA
        p=re.sub(r'\s*(//|⟦[\d.,]+⟧)$','',p)
        for k,v in(('devagar',.88),('rápido',1.12),('rapido',1.12)):
            if f'({k})' in p: f['ritmo']=v; p=p.replace(f'({k})','')
        for k in('sobe','desce','no ar'):
            if f'({k})' in p: f['contorno']=k; p=p.replace(f'({k})','')
        sons={}
        for w,s in re.findall(r'\{([^=}]+)=([^}]+)\}',p): sons[w]=s
        p=re.sub(r'\{([^=}]+)=[^}]+\}',r'\1',p); p=re.sub(r'\s+',' ',p).strip(); bruto=p
        f['sons']=list(sons); f['fortes']=[x.strip() for x in re.findall(r'\*([^*]+)\*',p)]; p=p.replace('*','')
        # pausas de dentro: guarda depois de qual palavra
        D=[];q='';k=0
        for t in re.split(r'(\s*//\s*|\s+/\s+|⟦[\d.,]+⟧)',p):
            if t.strip()=='//': D.append([k-1,PAUSA]); q=q.rstrip(' ,')+('...' if q.rstrip()[-1:] not in '.!?,:' else '')+' '
            elif t.strip()=='/': D.append([k-1,RESP]); q=q.rstrip()+(',' if q.rstrip()[-1:] not in '.!?,:…' else '')+' '
            elif t[:1]=='⟦': D.append([k-1,float(t[1:-1].replace(',','.'))]); q=q.rstrip(' ,')+'... '
            else: q+=t; k+=len(t.split())
        limpo=re.sub(r'\s+',' ',re.sub(r'\s*//\s*|\s+/\s+',' ',re.sub(r'⟦[\d.,]+⟧','',p))).strip(); fala=re.sub(r'\s+',' ',q).strip()
        for w,s in {**DIC,**sons}.items(): fala=re.sub(r'(?<!\w)'+re.escape(w)+r'(?!\w)',s,fala)
        f.update(texto=limpo,fala=fala,dentro=D,tipo=tipo(limpo),sil=silabas(limpo),marcado=bruto); O.append(f)
    return O
def voz(H,q): return H['vozes'].get(q,'narrador-terror' if q=='narrador' else q)
def confere(H,L):
    av=[]; F=[(l,f) for l in L if 'frases' in l for f in l['frases']]; diz=lambda n,t:av.append(f'linha {n}: {t}')
    for i,(l,f) in enumerate(F):
        n=l['n']; w=pal(f['texto']); tot=f['sil']; maior=0; ult=-1; W=f['texto'].split()
        cortes=sorted({k for k,x in enumerate(W) if x[-1] in ',:;—'}|{d[0] for d in f['dentro']}|{len(W)-1})
        for c in cortes: maior=max(maior,silabas(' '.join(W[ult+1:c+1]))); ult=c
        if maior>20: diz(n,f'"{f["texto"][:60]}": {maior} sílabas sem respirar. Corte a frase ou ponha / onde a pessoa respiraria.')
        if len(f['fortes'])>1: diz(n,f'"{f["texto"][:50]}": {len(f["fortes"])} palavras fortes. Escolha uma só: se tudo é forte, nada é.')
        if re.search(r'\d',f['texto']): diz(n,f'número em algarismo: escreva por extenso ("{f["texto"][:40]}").')
        if '[' in f['texto']: diz(n,f'colchete no meio da fala ("{f["texto"][:40]}"): a voz leria. A emoção vai no começo da linha.')
        if re.search(EVITA,f['texto'],re.I): diz(n,'palavra que derruba o alcance: '+re.search(EVITA,f['texto'],re.I)[0])
        for r,tr in LIDO:
            for m in re.finditer(r,f['texto'],re.I):
                if m[0].lower() in tr: diz(n,f'"{m[0]}" soa lido; falando é "{tr[m[0].lower()]}".')
        for m in re.finditer(INGLES,f['texto'],re.I):
            if m[0] not in DIC and m[0] not in f['sons']: diz(n,f'"{m[0]}" parece estrangeira: diga o som com {{{m[0]}=...}}.')
        if f['tipo'] in('qu','simnao','escolha') and i+1<len(F) and F[i+1][0] is l and f['pausa'] is None: diz(n,f'pergunta colada na resposta ("{f["texto"]}"): ponha // depois do ponto de interrogação.')
        if l['emo'] and l['emo'] not in EMO.get(voz(H,l['quem']),{l['emo']:1}): diz(n,f'a voz {voz(H,l["quem"])} não tem a emoção "{l["emo"]}". Tem: '+', '.join(k for k in EMO[voz(H,l["quem"])] if k not in('padrao','_leia')))
    for i in range(len(F)-3):
        q=[F[i+k][1]['sil'] for k in range(4)]
        if max(q)-min(q)<=1 and len({F[i+k][0]['quem'] for k in range(4)})==1: diz(F[i][0]['n'],f'quatro frases seguidas do mesmo tamanho ({q} sílabas): é isso que dá cara de robô. Junte duas ou encurte uma.')
    nar=[l for l in L if 'frases' in l]; sem=[l for l in nar if not any(f['fortes'] for f in l['frases'])]
    if nar and len(sem)>len(nar)*.6: av.append(f'{len(sem)} de {len(nar)} falas não têm palavra forte marcada. Marque a palavra que a pessoa não pode perder.')
    if nar and sum(1 for l in nar if not l['emo'])>len(nar)*.5: av.append('mais da metade das falas está sem emoção escrita. Escreva [emoção: o que a fala quer].')
    for i,l in enumerate(L):
        if 'virada' in l:
            a=next((x for x in reversed(L[:i]) if 'frases' in x),None)
            if a and (a['frases'][-1]['pausa'] or 0)<.8: av.append(f'virada na linha {l["n"]} sem silêncio antes: ponha [pausa 0.8] ou mais.')
    vir={id(next((x for x in reversed(L[:i]) if 'frases' in x),None)) for i,l in enumerate(L) if 'virada' in l}
    lg=[f['pausa'] for l,f in F if (f['pausa'] or 0)>=.8 and not(id(l) in vir and f is l['frases'][-1])]      # silencio antes da virada nao conta
    if len(lg)>max(2,len(F)/6): av.append(f'{len(lg)} silêncios longos: viram costume e param de assustar. Guarde para as viradas.')
    s=sum(f['sil'] for _,f in F); p=sum(f['pausa'] if f['pausa'] is not None else PP for _,f in F)+sum(d[1] for _,f in F for d in f['dentro']); return av,round(s/5.3+p,1),s
def plano(H,L):
    """junta frases da mesma pessoa e emocao numa tomada so (ate ~34 silabas): frase curtinha sozinha sai ruim"""
    T=[]
    for l in L:
        if 'frases' not in l: continue
        v=voz(H,l['quem']); E=EMO.get(v,{}); e=l['emo'] or E.get('padrao','')
        for f in l['frases']:
            ef='pergunta' if f['tipo'] in('simnao','escolha','né') and 'pergunta' in E and e!='sussurro' else e; ref=ef if ef in E else E.get('padrao','')
            g=T[-1] if T else None
            if g and g['quem']==l['quem'] and g['ref']==ref and g['n']==l['n'] and g['sil']+f['sil']<=34: g['frases'].append(f); g['sil']+=f['sil']
            else: T.append(dict(id=f"{len(T):02d}",n=l['n'],quem=l['quem'],voz=v,emo=ef,ref=ref,intencao=l['intencao'],sil=f['sil'],frases=[f]))
    return T
def forca(f):
    t=f['fala']
    for q in f['fortes']: t=re.sub(r'(?<!\w)'+re.escape(q)+r'(?!\w)',q.upper(),t,count=1)
    return t
def ref(v,r):
    """caminho e texto exato da gravação-guia"""
    x=EMO.get(v,{}).get(r)
    if not isinstance(x,list): raise SystemExit(f'falta em {ARQ}: a voz "{v}" com a gravação-guia "{r or "padrao"}" e o texto dela')
    return os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(ARQ)),x[0])),x[1]
def limpo(L):
    o=[]
    for l in L:
        if 'nota' in l: o.append(l['nota'])
        else: o.append((l['quem'].capitalize()+': ' if l['quem']!='narrador' else '')+' '.join(f['texto'] for f in l['frases']))
    return '\n'.join(o)
TESTE="""# atuacao: o narrador, perto de você | fazer você olhar | sabe mais do que diz
# vozes: narrador=narrador-terror
[suspense: contar o pior bem baixinho] Ele não veio *instalar*. // (devagar) Ele veio... *buscar*.
[pausa 0.8]
# virada: o homem está na foto
[suspense: reconhecer] Você *abriu*? // Na estante, / a {Roblox=Roblóks} *apagou*."""
def testar():
    import tempfile; n=0
    def ok(c,m):
        nonlocal n; n+=not c; print('ok   ' if c else 'FALHA',m)
    def L_(t):
        with tempfile.NamedTemporaryFile('w',suffix='.txt',delete=False,encoding='utf-8') as a: a.write(t)
        r=le(a.name); os.remove(a.name); return r
    H,L=L_(TESTE); F=[f for l in L if 'frases' in l for f in l['frases']]; av,seg,sil=confere(H,L)
    ok([f['texto'] for f in F]==['Ele não veio instalar.','Ele veio... buscar.','Você abriu?','Na estante, a Roblox apagou.'],'as marcas saem do texto')
    ok([f['fortes'] for f in F]==[['instalar'],['buscar'],['abriu'],['apagou']],'palavra forte'); ok([f['pausa'] for f in F]==[.6,.8,.6,None] and F[1]['ritmo']==.88,'pausa e ritmo')
    ok(F[3]['dentro']==[[1,.25]] and 'Roblóks' in F[3]['fala'],'respiro no meio e som da palavra'); ok([f['tipo'] for f in F]==['afirma','afirma','simnao','afirma'],'desenho do fim'); ok(av==[],'roteiro bom não tem aviso '+str(av))
    x=limpo(L); ok('*' not in x and '//' not in x and '# atuacao' in x and '# virada' in x and '[' not in x,'limpo guarda as linhas de # e tira as marcas')
    junto=lambda t:' '.join(confere(*L_(t))[0])
    ok('colada na resposta' in junto('[suspense: x] Quem *abriu*? Foi *ela*.'),'pergunta colada'); ok('palavras fortes' in junto('[suspense: x] A *porta* abriu *sozinha*.'),'duas fortes'); ok('sem silêncio antes' in junto('[suspense: x] Ela *saiu*.\n# virada: y\n[suspense: x] Era *ela*.'),'virada sem silêncio')
    ok('sem respirar' in junto('[suspense: x] O homem que mora no apartamento do lado colocou uma câmera *escondida* na sua sala.'),'frase comprida'); ok('mesmo tamanho' in junto('[suspense: x] A porta *abriu*. A luz *piscou*. A mesa *tremeu*. O gato *correu*.'),'quatro iguais'); ok('soa lido' in junto('[suspense: x] Ela *está* aqui.'),'texto lido')
    T=plano(H,L); ok(len(T)==2 and T[0]['emo']=='suspense' and T[1]['frases'][0]['tipo']=='simnao' or len(T)==3,'tomadas'); ok(forca(F[1])=='Ele veio... BUSCAR.','maiúscula')
    for w,c in(('rede','e'),('também','é'),('você','ê'),('coração','ã'),('elevador','o'),('técnico','é')): ok(w[tonica(w)]==c,'sílaba forte de '+w)
    for f,q in(('Quem empurra?','qu'),('Ele ainda tá aí?','simnao'),('Corre ou fica?','escolha'),('O quê??','eco'),('Ela chega às dez, né?','né')): ok(tipo(f)==q,f)
    print(n,'falha(s)'); return n
if __name__=='__main__':
    if '--testar' in sys.argv: sys.exit(1 if testar() else 0)
    if len(sys.argv)<3: sys.exit(__doc__)
    AR=[x for i,x in enumerate(sys.argv) if x!='--vozes' and sys.argv[i-1]!='--vozes']; c,a=AR[1],AR[2]
    if c=='lista':
        T=json.load(open(a,encoding='utf-8')); S=(AR[4] if len(AR)>4 else '5,5M,12').split(','); O=[]
        for s in S:
            for t in T['tomadas']:                           # semente com M (5M): a palavra forte vai em MAIÚSCULA
                w,tx=ref(t['voz'],t['ref']); O.append(dict(nome=f"{T['nome']}{t['id']}_{s}",ref=w,ref_texto=tx,semente=int(s.strip('M')),texto=' '.join(forca(f) if s[-1]=='M' else f['fala'] for f in t['frases'])))
        json.dump(O,open(AR[3],'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(T['tomadas']),'tomadas x',len(S),'sementes'); sys.exit()
    H,L=le(a)
    if c=='limpo': print(limpo(L)); sys.exit()
    av,seg,sil=confere(H,L)
    if c=='confere':
        for l in L:
            if 'frases' not in l:
                if 'virada' in l: print('   --- virada:',l['virada'])
                continue
            print(f"{l['n']:>3} {l['quem']} [{l['emo'] or 'sem emoção'}{': '+l['intencao'] if l['intencao'] else ''}]")
            for f in l['frases']: print(f"      {f['marcado']}   <{COMO[f['tipo']] if 'contorno' not in f else f['contorno']}; pausa {f['pausa'] if f['pausa'] is not None else PP}>")
        print(f'\n{sil} sílabas, cerca de {seg} s'); print(f'{len(av)} avisos'); print('\n'.join(' - '+x for x in av))
    else:
        T=plano(H,L); json.dump(dict(nome=re.sub(r'\W','',os.path.basename(a).split('.')[0])[:8]+'_',tomadas=T),open(AR[3],'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(T),'tomadas,',len(av),'avisos')
