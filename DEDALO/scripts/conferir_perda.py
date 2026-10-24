"""Conferência de perda entre duas versões (DÉDALO v1.15, seção 15.2).

Toda linha não vazia do arquivo antigo precisa estar inteira no novo. As que não estão são listadas:
cada uma tem de estar na ficha como reescrita de propósito, com o motivo. Nada some sem estar listado.
Uso:  python3 DEDALO/scripts/conferir_perda.py ANTIGO.md NOVO.md [ANTIGO2.md NOVO2.md ...]
Sai com código 1 se alguma linha faltar (para rodar em lote e ver o total).
"""
import sys

def perdidas(antigo, novo):
    nl = set(open(novo, encoding='utf-8').read().split('\n'))
    return [l for l in open(antigo, encoding='utf-8').read().split('\n') if l.strip() and l not in nl]

def main(args):
    if len(args) < 2 or len(args) % 2:
        print(__doc__); return 2
    total = 0
    for a, b in zip(args[::2], args[1::2]):
        p = perdidas(a, b); total += len(p)
        print(f'{a} -> {b}: {len(p)} linha(s) fora')
        for l in p: print('   - ' + (l if len(l) <= 160 else l[:157] + '...'))
    return 1 if total else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
