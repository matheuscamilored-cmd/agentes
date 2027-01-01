"""lingua.py: o que a partitura sabe do português falado: sílabas, sílaba forte e tipo de frase (ECO, seção 9.3). Só biblioteca padrão."""
import re,unicodedata
V='aeiouáàâãéêíóôõúü'; FORTE='áâãéêíóôõú'
pal=lambda t:re.findall(r"[\wáàâãéêíóôõúüç]+(?:-[\wáàâãéêíóôõúüç]+)*",t)
def nucleos(w):
    """indices das letras que sao vogal de silaba (ditongo conta uma vez)"""
    w=w.lower(); o=[]; i=0
    while i<len(w):
        c=w[i]
        if c in V and not (c=='u' and i and w[i-1] in 'qg' and i+1<len(w) and w[i+1] in (V if w[i-1]=='q' or w[i+1] in 'aoáâã' else 'eiéêí')):
            j=i+1
            if j<len(w) and w[j] in 'iu' and c not in 'iuíú' and not (j+1<len(w) and w[j+1] in 'nmrlz' and (j+2==len(w) or w[j+2] not in V)): o.append(i); i=j+1; continue   # ai, ei, ou...
            if c=='i' and w[j:]=='u': o.append(i); i=j+1; continue                # abriu, viu, caiu
            if c in 'ãõ' and j<len(w) and w[j] in 'oe': o.append(i); i=j+1; continue
            if c in 'iu' and j<len(w) and w[j] in 'aeo' and j>=len(w)-2 and i>0: o.append(i); i=j; continue
            o.append(i)
        i+=1
    return o
def silabas(t): return sum(max(1,len(nucleos(w))) for w in pal(t))
def tonica(w):
    """indice da vogal forte da palavra"""
    w=w.lower(); n=nucleos(w)
    if not n: return None
    for i in n:
        if w[i] in FORTE: return i
    if len(n)==1: return n[0]
    return n[-2] if re.search(r'(a|e|o|as|es|os|am|em|ens)$',w) and not re.search(r'[aeo][iu]$',w) else n[-1]
QU=r'^(e |mas |então |aí |sabe |ei |olha )*(por que|porque|por quê|o que|que|quem|qual|quais|quando|onde|aonde|como|cadê|quanto|quantos|quanta|quantas|pra quem|de quem|com quem|de onde|pra onde)\b'
def tipo(f):
    """contorno que o brasileiro usa nessa frase (fontes no LEIA-ME.md)"""
    s=f.strip().lower()
    if s.endswith('??'): return 'eco'          # repetiu espantado: termina no alto
    if s.endswith('?'):
        if re.search(r'\bou\b',s) and len(pal(s))>2: return 'escolha'      # primeira opcao sobe, ultima desce
        if re.search(r'\b(né|tá|viu|certo|sabe)\?$',s): return 'né'         # o rabinho sobe
        if re.search(QU,s): return 'qu'        # comeca alto na palavra de pergunta e desce
        return 'simnao'                        # sobe na ultima silaba forte e cai depois dela
    if s.endswith('!'): return 'exclama'
    if s.endswith(('…','...')): return 'suspende'
    if s.endswith((',',':',';')): return 'continua'
    return 'afirma'
COMO={'afirma':'desce no fim','continua':'fica no ar','suspende':'fica no ar e morre','exclama':'salta na palavra forte e cai','qu':'começa alto na palavra de pergunta e desce','simnao':'sobe na última sílaba forte e cai logo depois','escolha':'sobe na primeira opção e desce na última','né':'desce na frase e sobe só no "né"','eco':'termina lá em cima'}
