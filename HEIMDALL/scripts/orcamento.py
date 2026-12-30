#!/usr/bin/env python3
"""HEIMDALL · orcamento.py (v1.0, 21/12/2026)

O orçamento de erro de um SLO, em número de gente: quanto o serviço pode falhar no período, quanto já gastou, em que
velocidade está queimando e o que a política da casa manda fazer. Também dá os limites dos alertas por velocidade de
queima (duas janelas), para pôr no Grafana. Biblioteca padrão, sem rede.

Ideia (não texto) do *The Site Reliability Workbook* (Google, 2018, cap. 2 e 5, CC BY-NC-ND 4.0, lido em
sre.google em 21/12/2026): orçamento = 1 - SLO; queima = taxa de erro / orçamento; alertar quando 2% do orçamento
de 30 dias some em 1 h (queima 14,4, janela curta 5 min), 5% em 6 h (queima 6, janela curta 30 min) e, como
tarefa sem pressa, 10% em 3 dias (queima 1, janela curta 6 h). Reescrito em português, do zero.

Política da casa (HEIMDALL, seção 10): VERDE gastou < 50% -> segue lançando; AMARELO 50% a 100% -> lança só com o
interruptor e a reversão prontos; VERMELHO estourou -> congela novidade naquele serviço e o Thomas conserta a causa.

uso:
  python3 orcamento.py --slo 99.5 [--dias 30] [--ruins N --total M | --fora-min X] [--dias-passados D]
  python3 orcamento.py --slo 99.5 --alertas
  python3 orcamento.py --testar
"""
import argparse, sys

JANELAS = [('chama agora', 2.0, '1 h', '5 min', 1.0), ('chama agora', 5.0, '6 h', '30 min', 6.0),
           ('tarefa, sem pressa', 10.0, '3 dias', '6 h', 72.0)]


def orcamento(slo, dias=30, ruins=None, total=None, fora_min=None, dias_passados=None):
    if not 0 < slo < 100:
        raise ValueError('SLO entre 0 e 100 (exclusivo): 100% não é meta, é promessa que ninguém cumpre.')
    frac = 1 - slo / 100
    r = {'slo': slo, 'dias': dias, 'orcamento_frac': frac, 'orcamento_min': frac * dias * 24 * 60}
    gasto = None
    if ruins is not None and total:
        r['taxa_erro'] = ruins / total
        gasto = r['taxa_erro'] / frac
        r['ruins_permitidos'] = frac * total
    elif fora_min is not None:
        gasto = fora_min / r['orcamento_min']
    if gasto is not None:
        r['gasto'] = gasto
        if dias_passados:
            r['queima'] = gasto / (dias_passados / dias)
        r['estado'] = 'VERDE' if gasto < 0.5 else ('AMARELO' if gasto <= 1 else 'VERMELHO')
        r['acao'] = {'VERDE': 'segue lançando normalmente',
                     'AMARELO': 'lança só com o interruptor e a reversão prontos; revisar o que mais gastou',
                     'VERMELHO': 'congela novidade neste serviço; o Thomas conserta a causa; pós-incidente sem culpa'}[r['estado']]
    return r


def alertas(slo, dias=30):
    frac = 1 - slo / 100
    saida = []
    for tipo, pct, longa, curta, horas in JANELAS:
        queima = (pct / 100) * (dias * 24) / horas
        saida.append({'tipo': tipo, 'orcamento_pct': pct, 'janela_longa': longa, 'janela_curta': curta,
                      'queima': round(queima, 1), 'taxa_erro_limite_pct': round(queima * frac * 100, 3)})
    return saida


def _min(m):
    return f'{m:.0f} min' if m < 120 else f'{m / 60:.1f} h'


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument('--slo', type=float)
    ap.add_argument('--dias', type=int, default=30)
    ap.add_argument('--ruins', type=float)
    ap.add_argument('--total', type=float)
    ap.add_argument('--fora-min', type=float)
    ap.add_argument('--dias-passados', type=float)
    ap.add_argument('--alertas', action='store_true')
    ap.add_argument('--testar', action='store_true')
    a = ap.parse_args(argv)
    if a.testar:
        return testar()
    if a.slo is None:
        print(__doc__); return 2
    r = orcamento(a.slo, a.dias, a.ruins, a.total, a.fora_min, a.dias_passados)
    print(f'# orçamento · SLO {a.slo:g}% em {a.dias} dias')
    print(f'Pode falhar {r["orcamento_frac"] * 100:.3g}% do tempo ou dos pedidos: {_min(r["orcamento_min"])} fora do ar no período.')
    if 'ruins_permitidos' in r:
        print(f'Com {a.total:,.0f} pedidos, cabem {r["ruins_permitidos"]:,.0f} ruins; houve {a.ruins:,.0f}.'.replace(',', '.'))
    if 'gasto' in r:
        print(f'Gasto: {r["gasto"] * 100:.0f}% do orçamento' + (f' · queima {r["queima"]:.1f}x' if 'queima' in r else ''))
        print(f'{r["estado"]}: {r["acao"]}.')
    if a.alertas:
        print('Alertas por queima (as duas janelas precisam estar acima do limite):')
        for x in alertas(a.slo, a.dias):
            print(f'  {x["tipo"]}: {x["orcamento_pct"]:g}% do orçamento · janela {x["janela_longa"]} e {x["janela_curta"]} · '
                  f'queima {x["queima"]:g} · taxa de erro acima de {x["taxa_erro_limite_pct"]:g}%')
    return 1 if r.get('estado') == 'VERMELHO' else 0


def testar():
    n = 0
    def ok(c, m):
        nonlocal n; n += 1
        if not c:
            raise SystemExit('teste falhou: ' + m)
    r = orcamento(99.9, 30)
    ok(abs(r['orcamento_min'] - 43.2) < 0.01, '99,9% em 30 dias = 43,2 min')
    r = orcamento(99.5, 30)
    ok(abs(r['orcamento_min'] - 216) < 0.01, '99,5% = 216 min')
    al = alertas(99.9)
    ok([x['queima'] for x in al] == [14.4, 6.0, 1.0], f'queimas do livro: {al}')
    ok(abs(al[0]['taxa_erro_limite_pct'] - 1.44) < 1e-9, '14,4 x 0,1% = 1,44%')
    r = orcamento(99.5, 30, fora_min=54)
    ok(r['estado'] == 'VERDE', '54 de 216 = 25%')
    r = orcamento(99.5, 30, fora_min=150)
    ok(r['estado'] == 'AMARELO', '150 de 216')
    r = orcamento(99.5, 30, fora_min=300)
    ok(r['estado'] == 'VERMELHO', 'estourou')
    r = orcamento(99, 30, ruins=30, total=1000, dias_passados=15)
    ok(abs(r['gasto'] - 3) < 1e-9 and abs(r['queima'] - 6) < 1e-9, f'3% de erro com SLO 99% = 300%, queima 6x: {r}')
    try:
        orcamento(100); ok(False, '100% aceito')
    except ValueError:
        ok(True, '')
    print(f'orcamento.py: {n} de {n} testes passaram.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
