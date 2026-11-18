#!/usr/bin/env python3
"""Contas do ATLAS (ATLAS v1.0, seções 9 a 12 e 24): quanto estocar de cada produto, pelo giro.

Para cada produto (uma linha por SKU; variação de cor ou tamanho que tem estoque próprio é uma linha):
  1. limpa a venda por dia (tira os dias sem estoque e os dias de promoção, que enganam a média);
  2. calcula a venda por dia usada na projeção, a variação (desvio) e a tendência dos últimos 7 dias;
  3. classifica na curva ABC (pelo dinheiro que gira a custo) e na XYZ (pela regularidade da venda);
  4. decide: estocar, sob demanda (imprimir quando vender) ou não estocar, com o motivo;
  5. calcula o estoque de segurança, o ponto de repor e, para cada cenário de dias (padrão 7, 15 e 30):
     quanto ter, quanto produzir ou comprar, em quantos dias isso vende, o dinheiro (investimento a custo),
     as horas de impressora e o filamento;
  6. soma tudo por cenário e confere se a capacidade das impressoras aguenta.

É conta de bolso para decidir, com os números à mostra. O dinheiro é da MONETA (se o caixa comporta e o que vem
primeiro); a regra do Full de cada canal é do TALES (Mercado Livre) e do ARGOS (Shopee); o tempo de impressão e as
peças por mesa vêm do 3D MAKER ou da tela Preço e lucro da Central de Lojas.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 ATLAS/scripts/calcular_estoque.py ATLAS/exemplos/lojas_exemplo.json
  python3 ATLAS/scripts/calcular_estoque.py ATLAS/exemplos/lojas_exemplo.json --cenarios 5,10,20
  python3 ATLAS/scripts/calcular_estoque.py ATLAS/exemplos/lojas_exemplo.json --json
  python3 ATLAS/scripts/calcular_estoque.py --testar
Erro de dado para com uma mensagem que diz o que corrigir (código de saída 2).

Formato do arquivo de entrada (JSON):
{
  "config": {                       # tudo opcional; os padrões estão em PADRAO
    "cenarios_dias": [7, 15, 30],
    "janela_dias": 30,              # quantos dias de venda olhar (os últimos N da lista)
    "nivel_servico": {"A": 95, "B": 90, "C": 80},   # % das vezes em que não falta, por classe
    "prazo_postagem_dias": 2,       # prazo do canal para postar (Shopee: 2 dias úteis, base B1)
    "impressoras": 40, "horas_por_dia": 20,         # capacidade para a conferência
    "arredondar_mesa": true          # produzir em mesas cheias quando o produto diz pecas_por_mesa
  },
  "produtos": [
    {"sku": "10001", "nome": "Puxador ...", "origem": "3d",     # "3d" ou "comprado"
     "vendas": [3, 0, 5, ...],      # unidades vendidas por dia, do mais antigo ao mais novo (kit já em unidades
                                    # do que se estoca: estoca-se o kit pronto? use kits; estoca-se a peça? use peças)
     "sem_estoque": [12, 13],       # posições (0 = primeiro dia da lista) em que faltou estoque: saem da média
     "promocao": [20],              # posições de dia de promoção ou campanha: saem da média (o pico entra à parte)
     "custo_unitario": 2.35,        # R$ por unidade estocada (Preço e lucro: filamento + impressora + falha +
                                    # mão de obra + extras; a embalagem só se a unidade fica embalada)
     "minutos": 38, "gramas": 22,   # por unidade (3d); "pecas_por_mesa": 12 e "minutos_mesa": 420 se houver
     "estoque_atual": 14, "em_producao": 0,
     "reposicao_dias": 2,           # dias entre decidir repor e ter pronto (3d: fila + impressão + acabamento;
                                    # comprado: prazo do fornecedor). Padrão: 2 (3d) ou 10 (comprado)
     "reposicao_desvio_dias": 0     # quanto esse prazo varia (comprado com fornecedor incerto)
    }
  ]
}
"""
import argparse
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP
from statistics import NormalDist, mean, pstdev

CENT = Decimal('0.01')

PADRAO = {
    'cenarios_dias': [7, 15, 30],
    'janela_dias': 30,
    'nivel_servico': {'A': 95, 'B': 90, 'C': 80},
    'prazo_postagem_dias': 2,
    'impressoras': None,
    'horas_por_dia': 20,
    'arredondar_mesa': True,
    'corte_abc': [80, 95],          # % acumulado do dinheiro que gira: até 80 = A, até 95 = B, resto = C
    'corte_xyz': [0.5, 1.0],        # coeficiente de variação (desvio ÷ média): até 0,5 = X, até 1,0 = Y, acima = Z
    'dias_minimos': 7,              # menos que isso de dias válidos = histórico curto
    'tendencia_pct': 30,            # últimos 7 dias X% acima da média = subindo (usa a média dos 7)
    'teto_cobertura': {'A': 45, 'B': 30, 'C': 15},  # mais dias que isso = aviso de dinheiro parado
}
REPOSICAO_PADRAO = {'3d': 2, 'comprado': 10}


class ErroDado(Exception):
    pass


def dinheiro(x):
    try:
        return Decimal(str(x)).quantize(CENT, rounding=ROUND_HALF_UP)
    except Exception:
        raise ErroDado(f'valor de dinheiro inválido: {x!r} (use número com ponto, ex.: 2.35)')


def brl(v):
    v = Decimal(v).quantize(CENT, rounding=ROUND_HALF_UP)
    s = f'{abs(v):,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return ('-' if v < 0 else '') + 'R$ ' + s


def num(v, casas=1):
    return f'{v:.{casas}f}'.replace('.', ',')


def z_de(pct):
    if not (50 <= pct < 100):
        raise ErroDado(f'nível de serviço {pct} fora de 50 a 99,9 (use, por exemplo, 95)')
    return NormalDist().inv_cdf(pct / 100)


def config_de(entrada):
    c = json.loads(json.dumps(PADRAO))
    for k, v in (entrada.get('config') or {}).items():
        if k not in c:
            raise ErroDado(f'config desconhecida: {k!r} (válidas: {", ".join(sorted(c))})')
        if isinstance(c[k], dict) and isinstance(v, dict):
            c[k].update(v)
        else:
            c[k] = v
    ds = c['cenarios_dias']
    if not isinstance(ds, list) or not ds or any((not isinstance(x, int)) or x < 1 or x > 365 for x in ds):
        raise ErroDado('cenarios_dias precisa ser uma lista de dias inteiros entre 1 e 365, ex.: [7, 15, 30]')
    if c['janela_dias'] < 7:
        raise ErroDado('janela_dias precisa ser 7 ou mais')
    return c


def limpar_vendas(p, janela):
    vendas = p.get('vendas')
    if not isinstance(vendas, list) or not vendas:
        raise ErroDado(f"{p.get('sku', '?')}: 'vendas' precisa ser a lista de unidades por dia")
    if any((not isinstance(x, (int, float))) or x < 0 for x in vendas):
        raise ErroDado(f"{p.get('sku', '?')}: venda negativa ou não numérica na lista")
    inicio = max(0, len(vendas) - janela)
    fora_estoque = set(p.get('sem_estoque') or [])
    fora_promo = set(p.get('promocao') or [])
    validos, pico = [], []
    for i in range(inicio, len(vendas)):
        if i in fora_estoque:
            continue
        if i in fora_promo:
            pico.append(vendas[i])
            continue
        validos.append(vendas[i])
    return validos, pico, len(vendas) - inicio, len([i for i in range(inicio, len(vendas)) if i in fora_estoque])


def analisar(p, c):
    sku = str(p.get('sku') or '').strip()
    if not sku:
        raise ErroDado('produto sem sku')
    origem = p.get('origem', '3d')
    if origem not in ('3d', 'comprado'):
        raise ErroDado(f'{sku}: origem precisa ser "3d" ou "comprado"')
    if p.get('custo_unitario') is None:
        raise ErroDado(f'{sku}: falta custo_unitario (Preço e lucro da Central). Sem custo não há investimento: '
                       'cadastre o custo antes')
    custo = dinheiro(p['custo_unitario'])
    validos, pico, dias_janela, dias_sem_estoque = limpar_vendas(p, c['janela_dias'])
    media = mean(validos) if validos else 0.0
    desvio = pstdev(validos) if len(validos) > 1 else 0.0
    ult7 = validos[-7:]
    media7 = mean(ult7) if ult7 else 0.0
    tendencia = 'estável'
    usada = media
    if media > 0 and len(validos) >= 14:
        if media7 >= media * (1 + c['tendencia_pct'] / 100):
            tendencia, usada = 'subindo', media7
        elif media7 <= media * (1 - c['tendencia_pct'] / 100):
            tendencia = 'caindo'
    dias_com_venda = sum(1 for x in validos if x > 0)
    freq = dias_com_venda / len(validos) if validos else 0.0
    cv = (desvio / media) if media > 0 else None
    rep = p.get('reposicao_dias', REPOSICAO_PADRAO[origem])
    rep_desvio = p.get('reposicao_desvio_dias', 0) or 0
    if rep is None or rep < 0:
        raise ErroDado(f'{sku}: reposicao_dias inválido')
    estoque = int(p.get('estoque_atual') or 0)
    producao = int(p.get('em_producao') or 0)
    if estoque < 0 or producao < 0:
        raise ErroDado(f'{sku}: estoque_atual e em_producao não podem ser negativos (conte de novo)')
    return {
        'sku': sku, 'nome': p.get('nome', ''), 'origem': origem, 'custo': custo,
        'minutos': p.get('minutos'), 'gramas': p.get('gramas'),
        'pecas_por_mesa': p.get('pecas_por_mesa'), 'minutos_mesa': p.get('minutos_mesa'),
        'dias_janela': dias_janela, 'dias_validos': len(validos), 'dias_sem_estoque': dias_sem_estoque,
        'dias_promocao': len(pico), 'pico_medio': (mean(pico) if pico else None),
        'media': media, 'media7': media7, 'usada': usada, 'tendencia': tendencia,
        'desvio': desvio, 'cv': cv, 'freq': freq,
        'reposicao': rep, 'reposicao_desvio': rep_desvio,
        'estoque': estoque, 'producao': producao,
        'valor_giro_dia': Decimal(str(usada)) * custo,
    }


def classificar(itens, c):
    total = sum((i['valor_giro_dia'] for i in itens), Decimal(0))
    acum = Decimal(0)
    a_lim, b_lim = c['corte_abc']
    for i in sorted(itens, key=lambda x: x['valor_giro_dia'], reverse=True):
        if total <= 0 or i['valor_giro_dia'] <= 0:
            i['abc'] = 'C'
            continue
        antes = acum / total * 100
        acum += i['valor_giro_dia']
        # quem começa antes do corte entra na classe (o item que cruza os 80% ainda é A)
        i['abc'] = 'A' if antes < a_lim else ('B' if antes < b_lim else 'C')
    x_lim, y_lim = c['corte_xyz']
    for i in itens:
        if i['cv'] is None:
            i['xyz'] = 'Z'
        else:
            i['xyz'] = 'X' if i['cv'] <= x_lim else ('Y' if i['cv'] <= y_lim else 'Z')


def decidir(i, c):
    """Estocar, sob demanda ou não estocar, com o motivo (seção 10 do prompt)."""
    cabe_no_prazo = i['origem'] == '3d' and i['reposicao'] <= c['prazo_postagem_dias']
    if i['dias_validos'] == 0:
        return 'revisar', 'sem dia válido na janela (faltou estoque o tempo todo?): conte e reveja o anúncio antes'
    if i['media'] == 0:
        return 'não estocar', 'não vendeu na janela: só sob encomenda, e o anúncio vai para revisão (ARGOS ou TALES)'
    if i['dias_validos'] < c['dias_minimos']:
        return 'estocar pouco', f"histórico curto ({i['dias_validos']} dias válidos): estoque de prova, uma mesa ou o mínimo"
    if i['abc'] == 'C' and (i['xyz'] == 'Z' or i['freq'] < 0.2) and cabe_no_prazo:
        return 'sob demanda', 'vende pouco e de vez em quando, e a impressão cabe no prazo de postagem: imprimir quando vender'
    if i['xyz'] == 'Z' and i['freq'] < 0.2 and not cabe_no_prazo:
        return 'estocar pouco', 'venda rara, mas a reposição não cabe no prazo de postagem: só o estoque de segurança'
    return 'estocar', 'vende com regularidade: estoque para os dias do cenário mais a segurança'


def calcular(entrada):
    c = config_de(entrada)
    produtos = entrada.get('produtos')
    if not isinstance(produtos, list) or not produtos:
        raise ErroDado("faltam 'produtos' (lista)")
    skus = [str(p.get('sku')) for p in produtos]
    repetidos = sorted({s for s in skus if skus.count(s) > 1})
    if repetidos:
        raise ErroDado(f'SKU repetido: {", ".join(repetidos)} (some as linhas do mesmo SKU antes)')
    itens = [analisar(p, c) for p in produtos]
    classificar(itens, c)
    for i in itens:
        i['decisao'], i['motivo'] = decidir(i, c)
        z = z_de(c['nivel_servico'][i['abc']])
        i['z'] = z
        L = i['reposicao']
        # estoque de segurança: variação da venda no prazo de repor + variação do próprio prazo
        ss = z * math.sqrt(L * i['desvio'] ** 2 + (i['usada'] ** 2) * (i['reposicao_desvio'] ** 2))
        if i['decisao'] in ('não estocar', 'revisar', 'sob demanda'):
            ss = 0
        i['seguranca'] = math.ceil(ss - 1e-9) if ss > 0 else 0
        i['ponto_repor'] = math.ceil(i['usada'] * L + i['seguranca'] - 1e-9) if i['decisao'] not in ('não estocar', 'revisar', 'sob demanda') else 0
        i['dias_ate_acabar'] = (i['estoque'] + i['producao']) / i['usada'] if i['usada'] > 0 else None
        i['risco_falta'] = bool(i['decisao'] in ('estocar', 'estocar pouco') and i['usada'] > 0
                                and (i['estoque'] + i['producao']) < i['ponto_repor'])
        i['cenarios'] = []
        for dias in c['cenarios_dias']:
            i['cenarios'].append(cenario(i, dias, c))
    totais = []
    for k, dias in enumerate(c['cenarios_dias']):
        t = {'dias': dias, 'produzir': 0, 'investimento': Decimal(0), 'valor_parado': Decimal(0),
             'horas': 0.0, 'kg': 0.0, 'sem_tempo': [], 'sem_gramas': []}
        for i in itens:
            s = i['cenarios'][k]
            t['produzir'] += s['produzir']
            t['investimento'] += s['investimento']
            t['valor_parado'] += s['valor_parado']
            if s['horas'] is None and s['produzir'] > 0 and i['origem'] == '3d':
                t['sem_tempo'].append(i['sku'])
            t['horas'] += s['horas'] or 0
            if s['kg'] is None and s['produzir'] > 0 and i['origem'] == '3d':
                t['sem_gramas'].append(i['sku'])
            t['kg'] += s['kg'] or 0
        if c['impressoras']:
            cap = c['impressoras'] * c['horas_por_dia']
            t['dias_impressoras'] = t['horas'] / cap if cap else None
        else:
            t['dias_impressoras'] = None
        totais.append(t)
    ordem = {'estocar': 0, 'estocar pouco': 1, 'sob demanda': 2, 'revisar': 3, 'não estocar': 4}
    itens.sort(key=lambda i: (not i['risco_falta'], ordem[i['decisao']], 'ABC'.index(i['abc']), -float(i['valor_giro_dia'])))
    return {'config': c, 'itens': itens, 'totais': totais}


def cenario(i, dias, c):
    d = i['usada']
    if i['decisao'] in ('não estocar', 'revisar'):
        alvo = 0
    elif i['decisao'] == 'sob demanda':
        alvo = 0  # imprimir quando vender; nada parado
    elif i['decisao'] == 'estocar pouco' and i['dias_validos'] >= c['dias_minimos']:
        alvo = i['ponto_repor']  # venda rara com reposição lenta: só o que cobre o prazo de repor
    else:
        # ter o bastante para vender durante o prazo de repor E os dias do cenário, mais a segurança
        alvo = math.ceil(d * (i['reposicao'] + dias) + i['seguranca'] - 1e-9)
    if i['decisao'] == 'estocar pouco' and i['dias_validos'] < c['dias_minimos']:
        alvo = max(alvo, math.ceil(d * (i['reposicao'] + dias) - 1e-9), 1)
    tem = i['estoque'] + i['producao']
    produzir = max(0, alvo - tem)
    mesas = None
    if produzir > 0 and i['origem'] == '3d' and c['arredondar_mesa'] and i.get('pecas_por_mesa'):
        ppm = int(i['pecas_por_mesa'])
        if ppm <= 0:
            raise ErroDado(f"{i['sku']}: pecas_por_mesa precisa ser maior que zero")
        mesas = math.ceil(produzir / ppm)
        produzir = mesas * ppm
    total = tem + produzir
    vende_em = (total / d) if (d > 0 and total > 0) else None
    investimento = i['custo'] * produzir
    valor_parado = i['custo'] * total
    horas = None
    if i['origem'] == '3d':
        if mesas is not None and i.get('minutos_mesa'):
            horas = mesas * float(i['minutos_mesa']) / 60
        elif i.get('minutos') is not None:
            horas = produzir * float(i['minutos']) / 60
        elif produzir == 0:
            horas = 0.0
    kg = None
    if i['origem'] == '3d':
        if i.get('gramas') is not None:
            kg = produzir * float(i['gramas']) / 1000
        elif produzir == 0:
            kg = 0.0
    avisos = []
    teto = c['teto_cobertura'][i['abc']]
    if dias > teto and produzir > 0:
        avisos.append(f'cenário acima de {teto} dias para a classe {i["abc"]}: dinheiro parado; prefira um cenário menor')
    if i['decisao'] == 'estocar' and i['tendencia'] == 'caindo':
        avisos.append('venda caindo nos últimos 7 dias: prefira o cenário menor')
    return {'dias': dias, 'alvo': alvo, 'produzir': produzir, 'mesas': mesas, 'total': total,
            'vende_em': vende_em, 'investimento': investimento, 'valor_parado': valor_parado,
            'horas': horas, 'kg': kg, 'avisos': avisos}


def imprimir(r):
    c = r['config']
    print(f"ATLAS · quanto estocar · janela de {c['janela_dias']} dias · cenários: "
          + ', '.join(f'{d} dias' for d in c['cenarios_dias']))
    print('Conta de bolso pelo giro. O dinheiro é decisão da MONETA; o Full, do TALES e do ARGOS.\n')
    for i in r['itens']:
        cab = f"{i['sku']} {i['nome']}".strip()
        print(f"■ {cab}  [{i['abc']}{i['xyz']}]  {i['decisao'].upper()}{'  ⚑ RISCO DE FALTAR' if i['risco_falta'] else ''}")
        print(f"  {i['motivo']}")
        print(f"  venda por dia usada {num(i['usada'], 2)} (média {num(i['media'], 2)} em {i['dias_validos']} dias válidos de "
              f"{i['dias_janela']}; últimos 7: {num(i['media7'], 2)}; {i['tendencia']}); dias com venda {round(i['freq'] * 100)}%")
        if i['dias_sem_estoque'] or i['dias_promocao']:
            extra = []
            if i['dias_sem_estoque']:
                extra.append(f"{i['dias_sem_estoque']} dia(s) sem estoque fora da média")
            if i['dias_promocao']:
                extra.append(f"{i['dias_promocao']} dia(s) de promoção fora da média (pico médio {num(i['pico_medio'], 1)}/dia)")
            print('  ' + '; '.join(extra))
        dae = 'sem venda' if i['dias_ate_acabar'] is None else f"{num(i['dias_ate_acabar'], 1)} dias"
        print(f"  tem {i['estoque']} pronto(s) + {i['producao']} em produção (acaba em {dae}); repor em {i['reposicao']} dia(s); "
              f"segurança {i['seguranca']} (nível {c['nivel_servico'][i['abc']]}%); repor quando chegar a {i['ponto_repor']}")
        print(f"  custo por unidade {brl(i['custo'])}")
        for s in i['cenarios']:
            ve = '—' if s['vende_em'] is None else f"{num(s['vende_em'], 1)} dias"
            if i['origem'] == 'comprado':
                h = 'comprado pronto'
            else:
                h = '[CONFERIR tempo]' if s['horas'] is None else f"{num(s['horas'], 1)} h"
            kg = '' if s['kg'] is None else f", {num(s['kg'], 2)} kg"
            mes = f" ({s['mesas']} mesa(s))" if s['mesas'] else ''
            print(f"    {s['dias']:>3} dias: ter {s['total']:>4}  produzir {s['produzir']:>4}{mes}  vende em {ve:>10}  "
                  f"investimento {brl(s['investimento']):>12}  parado {brl(s['valor_parado'])}  impressora {h}{kg}")
            for a in s['avisos']:
                print(f'           aviso: {a}')
        print()
    print('TOTAIS POR CENÁRIO')
    for t in r['totais']:
        cap = ''
        if t['dias_impressoras'] is not None:
            cap = f"  = {num(t['dias_impressoras'], 1)} dia(s) das {c['impressoras']} impressoras a {c['horas_por_dia']} h/dia"
        print(f"  {t['dias']:>3} dias: produzir {t['produzir']} un · investimento {brl(t['investimento'])} · "
              f"parado no fim {brl(t['valor_parado'])} · {num(t['horas'], 1)} h de impressora{cap} · {num(t['kg'], 2)} kg")
        if t['sem_tempo']:
            print(f"        sem tempo de impressão cadastrado (horas por baixo): {', '.join(t['sem_tempo'])}")
        if t['sem_gramas']:
            print(f"        sem gramas cadastradas (filamento por baixo): {', '.join(t['sem_gramas'])}")


def para_json(r):
    def conv(o):
        if isinstance(o, Decimal):
            return float(o)
        raise TypeError
    return json.dumps(r, default=conv, ensure_ascii=False, indent=1)


# ------------------------------------------------------------------------------------------------ testes
def testar():
    falhas = []

    def ok(cond, nome):
        if not cond:
            falhas.append(nome)

    base = {'config': {'cenarios_dias': [7, 15, 30], 'impressoras': 10, 'horas_por_dia': 20}, 'produtos': [
        {'sku': 'A1', 'vendas': [10] * 30, 'custo_unitario': 2, 'minutos': 30, 'gramas': 20, 'estoque_atual': 0},
        {'sku': 'B1', 'vendas': [2, 0, 3, 1, 2, 2, 0, 3, 2, 1] * 3, 'custo_unitario': 3, 'minutos': 60, 'gramas': 40,
         'estoque_atual': 5},
        {'sku': 'C1', 'vendas': [0] * 27 + [1, 0, 0], 'custo_unitario': 5, 'minutos': 90, 'gramas': 50},
        {'sku': 'D1', 'vendas': [0] * 30, 'custo_unitario': 4},
    ]}
    r = calcular(base)
    it = {i['sku']: i for i in r['itens']}
    # 1. venda constante: desvio 0, segurança 0, alvo = 10 × dias, investimento = alvo × custo
    a = it['A1']
    ok(a['desvio'] == 0 and a['seguranca'] == 0, '1 desvio zero dá segurança zero')
    # alvo = 10/dia × (2 dias de repor + dias do cenário)
    ok([s['produzir'] for s in a['cenarios']] == [90, 170, 320], '1 produzir 90/170/320')
    ok(a['cenarios'][0]['investimento'] == Decimal('180.00'), '1 investimento 90 × R$ 2 = R$ 180,00')
    ok(abs(a['cenarios'][0]['horas'] - 45.0) < 1e-9, '1 horas 90 × 30 min = 45 h')
    ok(abs(a['cenarios'][0]['kg'] - 1.8) < 1e-9, '1 filamento 90 × 20 g = 1,8 kg')
    ok(a['abc'] == 'A' and a['xyz'] == 'X', '1 classe AX')
    ok(a['risco_falta'], '1 sem estoque e vendendo: risco de faltar')
    # 2. classe C rara, impressão cabe no prazo: sob demanda, nada a produzir
    ok(it['C1']['decisao'] == 'sob demanda' and all(s['produzir'] == 0 for s in it['C1']['cenarios']), '2 C rara = sob demanda')
    ok(not it['C1']['risco_falta'], '2 sob demanda não acende risco de faltar')
    # 3. não vendeu: não estocar
    ok(it['D1']['decisao'] == 'não estocar' and it['D1']['ponto_repor'] == 0, '3 sem venda = não estocar')
    # 4. B: média 1,6/dia, desvio pela fórmula, segurança = ceil(z(90%) × desvio × √2)
    b = it['B1']
    ok(abs(b['media'] - 1.6) < 1e-9, '4 média 1,6')
    esperado_ss = math.ceil(NormalDist().inv_cdf(0.90 if b['abc'] == 'B' else 0.95) * pstdev([2, 0, 3, 1, 2, 2, 0, 3, 2, 1]) * math.sqrt(2) - 1e-9)
    ok(b['seguranca'] == esperado_ss, f'4 segurança {b["seguranca"]} = {esperado_ss}')
    ok(b['cenarios'][0]['produzir'] == max(0, math.ceil(1.6 * (2 + 7) + esperado_ss - 1e-9) - 5), '4 desconta o estoque atual')
    # 5. dias sem estoque saem da média (senão a média cai e o estoque fica curto de novo)
    r5 = calcular({'produtos': [{'sku': 'S', 'vendas': [4] * 20 + [0] * 10, 'sem_estoque': list(range(20, 30)),
                                 'custo_unitario': 1}]})
    ok(abs(r5['itens'][0]['media'] - 4) < 1e-9, '5 dias sem estoque fora da média (4, não 2,67)')
    # 6. promoção sai da média e aparece como pico
    r6 = calcular({'produtos': [{'sku': 'P', 'vendas': [2] * 29 + [20], 'promocao': [29], 'custo_unitario': 1}]})
    ok(abs(r6['itens'][0]['media'] - 2) < 1e-9 and r6['itens'][0]['pico_medio'] == 20, '6 promoção fora da média')
    # 7. tendência subindo usa a média dos 7 (protege contra faltar)
    r7 = calcular({'produtos': [{'sku': 'T', 'vendas': [2] * 23 + [6] * 7, 'custo_unitario': 1}]})
    ok(r7['itens'][0]['tendencia'] == 'subindo' and abs(r7['itens'][0]['usada'] - 6) < 1e-9, '7 subindo usa 6/dia')
    # 8. arredonda para mesa cheia
    r8 = calcular({'produtos': [{'sku': 'M', 'vendas': [5] * 30, 'custo_unitario': 1, 'pecas_por_mesa': 12,
                                 'minutos_mesa': 300}], 'config': {'cenarios_dias': [7]}})
    s8 = r8['itens'][0]['cenarios'][0]
    ok(s8['produzir'] == 48 and s8['mesas'] == 4 and abs(s8['horas'] - 20) < 1e-9, '8 45 viram 4 mesas de 12 = 48, 20 h')
    # 9. comprado com prazo incerto: a variação do prazo entra na segurança
    r9 = calcular({'produtos': [{'sku': 'K', 'origem': 'comprado', 'vendas': [3] * 30, 'custo_unitario': 10,
                                 'reposicao_dias': 10, 'reposicao_desvio_dias': 3}]})
    ok(r9['itens'][0]['seguranca'] == math.ceil(1.6448536269514722 * 3 * 3 - 1e-9), '9 segurança pelo prazo incerto')
    # 10. erros de dado param com mensagem
    for ruim, nome in [({'produtos': [{'sku': 'X', 'vendas': [1]}]}, '10a sem custo'),
                       ({'produtos': [{'sku': 'X', 'vendas': [-1], 'custo_unitario': 1}]}, '10b venda negativa'),
                       ({'produtos': [{'sku': 'X', 'vendas': [1], 'custo_unitario': 1}] * 2}, '10c SKU repetido'),
                       ({'config': {'cenarios_dias': [0]}, 'produtos': [{'sku': 'X', 'vendas': [1], 'custo_unitario': 1}]}, '10d cenário 0'),
                       ({'produtos': [{'sku': 'X', 'vendas': [1], 'custo_unitario': 1, 'estoque_atual': -2}]}, '10e estoque negativo')]:
        try:
            calcular(ruim)
            falhas.append(nome)
        except ErroDado:
            pass
    # 11. capacidade: 70+150... horas ÷ (10 × 20)
    t7 = r['totais'][0]
    ok(t7['dias_impressoras'] is not None and abs(t7['dias_impressoras'] - t7['horas'] / 200) < 1e-9, '11 dias de impressora')
    # 12. histórico curto: estoque de prova, nunca zero
    r12 = calcular({'produtos': [{'sku': 'N', 'vendas': [1, 0, 2], 'custo_unitario': 1}]})
    ok(r12['itens'][0]['decisao'] == 'estocar pouco' and r12['itens'][0]['cenarios'][0]['produzir'] >= 1, '12 histórico curto')
    # 13. o que tem risco de faltar vem primeiro
    ok(r['itens'][0]['sku'] == 'A1', '13 risco de faltar no topo')
    # 14. o exemplo do repositório roda
    try:
        import os
        ex = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'exemplos', 'lojas_exemplo.json')
        calcular(json.load(open(ex, encoding='utf-8')))
    except Exception as e:  # noqa
        falhas.append(f'14 exemplo: {e}')
    total = 14
    if falhas:
        print(f'FALHOU {len(falhas)}: ' + '; '.join(falhas))
        return 1
    print(f'{total} de {total} conferências passaram')
    return 0


def main():
    ap = argparse.ArgumentParser(description='ATLAS: quanto estocar de cada produto, pelo giro')
    ap.add_argument('arquivo', nargs='?')
    ap.add_argument('--cenarios', help='dias dos cenários, ex.: 7,15,30')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--testar', action='store_true')
    a = ap.parse_args()
    if a.testar:
        sys.exit(testar())
    if not a.arquivo:
        ap.error('informe o arquivo JSON ou --testar')
    try:
        entrada = json.load(open(a.arquivo, encoding='utf-8'))
        if a.cenarios:
            entrada.setdefault('config', {})['cenarios_dias'] = [int(x) for x in a.cenarios.split(',')]
        r = calcular(entrada)
    except ErroDado as e:
        print(f'Erro de dado: {e}', file=sys.stderr)
        sys.exit(2)
    except (ValueError, json.JSONDecodeError) as e:
        print(f'Erro de dado: arquivo ou número inválido ({e})', file=sys.stderr)
        sys.exit(2)
    if a.json:
        print(para_json(r))
    else:
        imprimir(r)


if __name__ == '__main__':
    main()
