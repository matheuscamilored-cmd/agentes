import sys
from collections import Counter
def linhas(p): return open(p, encoding='utf-8').read().splitlines()
fontes, saidas = sys.argv[1].split(','), sys.argv[2].split(',')
ok = True
for f in fontes:
    fl = linhas(f); achou = False
    for s in saidas:
        sl = linhas(s)
        # bloco contiguo, mesma ordem
        n = len(fl)
        for i in range(len(sl)-n+1):
            if sl[i] == fl[0] and sl[i:i+n] == fl: achou = True; break
        if achou: print(f'OK  {f}: {n} linhas, bloco inteiro e na ordem em {s}'); break
    if not achou: ok = False; print('FALTA', f)
fc = Counter(l for f in fontes for l in linhas(f)); sc = Counter(l for s in saidas for l in linhas(s))
falta = fc - sc
print('linhas faltando (contagem):', sum(falta.values()))
sys.exit(0 if ok and not falta else 1)
