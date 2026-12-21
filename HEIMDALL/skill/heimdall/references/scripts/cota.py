#!/usr/bin/env python3
"""HEIMDALL · cota.py (v1.0, 21/12/2026)

Diz se a vigia planejada cabe no Grafana Cloud Free ANTES de ligar, e quanto sobra. Lê um inventário em JSON
(modelo em ../modelos/inventario_modelo.json). Biblioteca padrão, sem rede.

Limites do plano grátis lidos em grafana.com/products/cloud/pricing em 21/12/2026 (base viva, parte A):
  10 mil séries ativas de métricas por mês; 50 GB de logs; 50 GB de traces; 3 usuários ativos por mês;
  100 mil execuções de teste de API e 10 mil de navegador (Synthetic Monitoring) por mês; 500 horas de usuário
  virtual do k6; retenção de 14 dias.

Estimativas marcadas [CONFERIR] (não publicadas pela Grafana nem pelo Supabase): séries por teste sintético e por
projeto do Supabase. Valem até a 1ª semana ligada; depois, troque pelo número da página Usage.

FALHA = passa de 100% de um limite. AVISO = passa de 80% (a margem da casa) ou usa número [CONFERIR].

uso:
  python3 cota.py inventario.json [--json]
  python3 cota.py --testar
"""
import json, sys

LIMITES = {'series': 10_000, 'api': 100_000, 'navegador': 10_000, 'usuarios': 3, 'logs_gb': 50, 'k6_vuh': 500}
NOMES = {'series': 'séries ativas de métricas', 'api': 'execuções de teste de API (sites e rotinas)',
         'navegador': 'execuções de teste de navegador', 'usuarios': 'usuários ativos', 'logs_gb': 'GB de logs por mês',
         'k6_vuh': 'horas de usuário virtual do k6'}
MIN_MES = 30 * 24 * 60
PADRAO = {'series_por_teste': 40, 'series_por_supabase': 1500, 'locais': 1}
MARGEM = 0.80


def calcular(inv):
    p = dict(PADRAO); p.update(inv.get('estimativas') or {})
    conferir = [k for k in ('series_por_teste', 'series_por_supabase') if k not in (inv.get('estimativas') or {})]
    uso = {k: 0.0 for k in LIMITES}
    linhas = []
    for t in inv.get('testes', []):
        a_cada = float(t.get('a_cada_min', 5))
        locais = int(t.get('locais', p['locais']))
        tipo = 'navegador' if t.get('tipo') == 'navegador' else 'api'
        n = MIN_MES / a_cada * locais
        uso[tipo] += n
        uso['series'] += p['series_por_teste'] * locais
        linhas.append(f'{t.get("nome", "?")}: {tipo}, a cada {a_cada:g} min em {locais} local(is) = ' + f'{n:,.0f}'.replace(',', '.') + ' por mês')
    sb = int(inv.get('supabase_projetos', 0))
    uso['series'] += sb * p['series_por_supabase']
    if sb:
        linhas.append(f'{sb} projeto(s) do Supabase x {p["series_por_supabase"]} séries')
    uso['series'] += float(inv.get('outras_series', 0))
    uso['usuarios'] = float(inv.get('usuarios', 1))
    uso['logs_gb'] = float(inv.get('logs_gb', 0))
    uso['k6_vuh'] = float(inv.get('k6_vuh', 0))
    falhas, avisos = [], []
    resumo = {}
    for k, lim in LIMITES.items():
        frac = uso[k] / lim
        resumo[k] = {'uso': round(uso[k]), 'limite': lim, 'porcento': round(frac * 100, 1)}
        txt = f'{NOMES[k]}: ' + f'{uso[k]:,.0f}'.replace(',', '.') + ' de ' + f'{lim:,}'.replace(',', '.') + f' ({frac * 100:.0f}%)'
        if frac > 1:
            falhas.append(txt + '. Passa do grátis: corte antes de ligar (menos testes, intervalo maior, menos métricas).')
        elif frac > MARGEM:
            avisos.append(txt + '. Acima da margem de 80%: qualquer crescimento passa do grátis.')
    for k in conferir:
        if (k == 'series_por_teste' and inv.get('testes')) or (k == 'series_por_supabase' and sb):
            avisos.append(f'[CONFERIR] {k} = {p[k]} é estimativa: troque pelo número da página Usage na 1ª semana.')
    return {'resumo': resumo, 'linhas': linhas, 'falhas': falhas, 'avisos': avisos}


def imprimir(nome, r):
    print(f'# cota · {nome}')
    for l in r['linhas']:
        print('  ' + l)
    for k, v in r['resumo'].items():
        if v['uso']:
            print(f'{NOMES[k]}: ' + f'{v["uso"]:,}'.replace(',', '.') + ' de ' + f'{v["limite"]:,}'.replace(',', '.') + f' ({v["porcento"]:g}%)'.replace('.', ','))
    for f in r['falhas']:
        print('FALHA ', f)
    for a in r['avisos']:
        print('AVISO ', a)
    print('Cabe no grátis.' if not r['falhas'] else 'NÃO cabe no grátis como está.')


def testar():
    n = 0
    def ok(c, m):
        nonlocal n; n += 1
        if not c:
            raise SystemExit('teste falhou: ' + m)
    r = calcular({'testes': [{'nome': 's', 'a_cada_min': 5}] * 8, 'estimativas': {'series_por_teste': 40}})
    ok(r['resumo']['api']['uso'] == 69120 and not r['falhas'], f'8 sites a cada 5 min: {r["resumo"]["api"]}')
    r = calcular({'testes': [{'nome': 's', 'a_cada_min': 1}] * 3, 'estimativas': {'series_por_teste': 40}})
    ok(any('API' in f for f in r['falhas']), '3 a cada 1 min passa')
    r = calcular({'testes': [{'nome': 's', 'a_cada_min': 5, 'locais': 2}] * 5, 'estimativas': {'series_por_teste': 1}})
    ok(any('80%' in a for a in r['avisos']), '86% dá aviso')
    r = calcular({'supabase_projetos': 7, 'estimativas': {'series_por_supabase': 1500}})
    ok(any('séries' in f for f in r['falhas']), '7 x 1500 passa de 10 mil')
    r = calcular({'supabase_projetos': 2})
    ok(any('[CONFERIR] series_por_supabase' in a for a in r['avisos']), 'estimativa marcada')
    r = calcular({'testes': [{'nome': 'b', 'tipo': 'navegador', 'a_cada_min': 60}]})
    ok(r['resumo']['navegador']['uso'] == 720, 'navegador por hora')
    r = calcular({'usuarios': 4})
    ok(any('usuários' in f for f in r['falhas']), '4 usuários passa')
    print(f'cota.py: {n} de {n} testes passaram.')


def main(argv):
    if '--testar' in argv:
        testar(); return 0
    if not argv or argv[0].startswith('-'):
        print(__doc__); return 2
    with open(argv[0], encoding='utf-8') as f:
        inv = json.load(f)
    r = calcular(inv)
    if '--json' in argv:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(argv[0], r)
    return 1 if r['falhas'] else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
